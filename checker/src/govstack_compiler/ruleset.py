"""The rules a publication follows: requirements of the Specification Framework (profiles#req-17).

`framework/` is a copy of the modules of one version of the framework. `tools/update_framework.py`
writes it.
"""

from collections.abc import Iterator
from dataclasses import dataclass
from functools import cache
from pathlib import Path

from .checks import VERIFIES
from .yamlio import YList, YMap, load

FRAMEWORK = Path(__file__).parent / "framework"
CORE, PUBLICATION, NORMATIVE = "core", "publication", "normative"
TESTS = "resources/tests/"
ERROR, WARNING = "error", "warning"
RETIRED = ("WITHDRAWN", "DEPRECATED")


@dataclass(frozen=True)
class Rule:
    module: str  # core, or the id of an extension
    functionality: str  # the name of its file
    id: str | None
    status: str
    level: str
    observability: str
    statement: str
    checks: tuple[str, ...]
    option: str | None = None  # the type of publication it is for, if it is an option
    test: str | None = None  # the path of its feature file, in the framework

    @property
    def name(self) -> str:
        """How the rule is cited. It has no number until it is accepted (ARCH-ADR-5)."""
        return f"govstack:spec#req-{self.id}" if self.id else f"{self.module}/{self.functionality}"

    @property
    def required(self) -> bool:
        return self.level == "REQUIRED"


@dataclass(frozen=True)
class Module:
    name: str
    status: str
    requires: tuple[str, ...]
    rules: tuple[Rule, ...]


def _front_matter(path: Path) -> YMap:
    text = path.read_text(encoding="utf-8")
    data = load(text.split("---\n", 2)[1])
    if not isinstance(data, YMap):
        raise ValueError(f"{path} has no front matter")
    return data


def _checks(test: object) -> tuple[str, ...]:
    """The checks that verify a rule: those of its feature file, or a list of them in rules whose
    tests are not written yet."""
    if isinstance(test, str):
        return VERIFIES.get(test.removeprefix(TESTS).removesuffix(".feature"), ())
    return tuple(test) if isinstance(test, YList) else ()


def _rules(path: Path, module: str) -> Iterator[Rule]:
    def rule(item: YMap, level: str, option: str | None = None) -> Rule:
        test = item.get("test")
        return Rule(
            module,
            path.stem,
            item.get("id"),
            item["status"],
            level,
            item["observability"],
            item["statement"],
            _checks(test),
            option,
            test if isinstance(test, str) else None,
        )

    for item in _front_matter(path)["requirements"]:
        # A choice is met by meeting the option for the type of publication, at the level of the
        # choice.
        if "options" in item:
            yield from (rule(option, item["level"], option["key"]) for option in item["options"])
        else:
            yield rule(item, item["level"])


@cache
def modules() -> dict[str, Module]:
    """The core, and every extension by its id."""
    folders = [FRAMEWORK / CORE, *sorted((FRAMEWORK / "extensions").iterdir())]
    result = {}
    for folder in folders:
        data = _front_matter(folder / "introduction.md")
        core = folder.name == CORE
        files = sorted((folder / "functionalities").glob("*.md"))
        result[folder.name] = Module(
            folder.name,
            "PUBLISHED" if core else data["status"],
            tuple(data.get("requires") or ()),
            tuple(rule for file in files for rule in _rules(file, folder.name)),
        )
    return result


class Ruleset:
    """The core, the extension of a publication with the option for its type, and every extension
    that one requires."""

    def __init__(
        self, extension: str | None = None, option: str | None = None, strict: bool = False
    ):
        self.strict = strict
        self.modules = [CORE]
        waiting = [extension] if extension else []
        while waiting:
            name = waiting.pop()
            if name not in self.modules:
                self.modules.append(name)
                waiting += modules()[name].requires
        self.rules = [
            rule
            for name in self.modules
            for rule in modules()[name].rules
            if rule.status not in RETIRED
            and modules()[name].status not in RETIRED
            and rule.option in (None, option)
        ]
        self._by_check: dict[str, Rule] = {}
        for rule in self.rules:
            for check in rule.checks:
                other = self._by_check.get(check)
                if other is None or (rule.required and not other.required):
                    self._by_check[check] = rule

    def rule_of(self, check: str) -> Rule | None:
        """The rule a check verifies, or None if no rule of this publication asks for it."""
        return self._by_check.get(check)

    def binds(self, rule: Rule) -> bool:
        published = "PUBLISHED"
        return self.strict or (
            rule.status == published and modules()[rule.module].status == published
        )

    def severity(self, rule: Rule) -> str:
        return ERROR if rule.required and self.binds(rule) else WARNING
