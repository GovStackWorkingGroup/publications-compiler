"""Diagnostics and the report that collects them (index#req-15)."""

import re
from dataclasses import dataclass, field

from .checks import CHECKS
from .ruleset import ERROR, Ruleset


@dataclass(frozen=True)
class Diagnostic:
    severity: str
    rule: str  # the requirement of the Specification Framework that is not met
    level: str  # REQUIRED or RECOMMENDED
    requirement: str  # the check that found it
    message: str
    file: str | None = None
    line: int | None = None


@dataclass(frozen=True)
class Skipped:
    """A stage or a check that did not run. It is never reported as passed (index#req-6)."""

    check: str
    reason: str


def one_line(text: object) -> str:
    """Text from a publication can hold anything. On one line, without control characters, it
    cannot start a line of output and so cannot be read as a GitHub workflow command."""
    return re.sub(r"[\x00-\x1f\x7f-\x9f\u2028\u2029\s]+", " ", str(text)).strip()


@dataclass
class Report:
    ruleset: Ruleset = field(default_factory=Ruleset)
    diagnostics: list[Diagnostic] = field(default_factory=list)
    skipped: list[Skipped] = field(default_factory=list)

    def add(
        self, check: str, message: str, file: str | None = None, line: int | None = None
    ) -> None:
        if check not in CHECKS:
            raise ValueError(f"{check} is not in CHECKS")
        rule = self.ruleset.rule_of(check)
        if rule is None:
            return  # a rule for another type of publication
        diagnostic = Diagnostic(
            self.ruleset.severity(rule),
            rule.name,
            rule.level,
            check.partition("/")[0],
            one_line(message),
            one_line(file) if file else None,
            line,
        )
        # Text included by several pages would report the same failure once per page.
        if diagnostic not in self.diagnostics:
            self.diagnostics.append(diagnostic)

    def skip(self, check: str, reason: str) -> None:
        skipped = Skipped(check, one_line(reason))
        if skipped not in self.skipped:
            self.skipped.append(skipped)

    def count(self, severity: str) -> int:
        return sum(d.severity == severity for d in self.diagnostics)

    @property
    def pending(self) -> int:
        """The warnings that become errors when their rules are published."""
        return sum(d.severity != ERROR and d.level == "REQUIRED" for d in self.diagnostics)

    @property
    def failed(self) -> bool:
        return self.count(ERROR) > 0
