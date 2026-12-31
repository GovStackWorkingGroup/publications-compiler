"""The rules come from the Specification Framework, and the compiler and the framework agree."""

import re
from dataclasses import replace
from pathlib import Path

import pytest
from conftest import FRAMEWORK, SPEC

from govstack_compiler import ruleset
from govstack_compiler.checks import CHECKS
from govstack_compiler.namespaces import EXTENSIONS
from govstack_compiler.ruleset import Ruleset, modules

REQUIREMENTS = Path(__file__).parents[2] / "requirements"
RULES = [rule for module in modules().values() for rule in module.rules]


def test_every_check_is_named_by_a_rule():
    assert {check for rule in RULES for check in rule.checks} >= CHECKS


def test_every_check_a_rule_names_is_described_and_not_deprecated():
    described = {
        match[1]
        for file in REQUIREMENTS.glob("*.md")
        for match in re.finditer(r"^- ([a-z_]+#req-\d+)", file.read_text("utf-8"), re.M)
    }
    assert {check.partition("/")[0] for rule in RULES for check in rule.checks} <= described


def test_every_type_of_publication_has_an_extension():
    assert set(EXTENSIONS.values()) == modules().keys() - {"core"}


def test_an_extension_brings_the_ones_it_requires():
    assert Ruleset("building-block").modules == ["core", "building-block", "specification"]
    assert Ruleset("ra").modules == ["core", "ra"]
    assert Ruleset().modules == ["core"]


def test_only_the_framework_has_both_chapters_and_modules(compile):
    both = {"toc.yml": FRAMEWORK["toc.yml"], "chapters/rules.md": "# Rules\n"}
    found = {d.requirement for d in compile(SPEC | both).report.diagnostics}
    assert found == {"toc_parser#req-2", "repository_layout#req-5"}


@pytest.mark.parametrize("section", ["chapters", "modules"])
def test_the_framework_needs_both(compile, section):
    toc = FRAMEWORK["toc.yml"]
    parts = {"chapters": "  chapters: [rules.md]\n"}
    parts["modules"] = toc[toc.index("  modules:") : toc.index("  resources:")]
    ctx = compile(FRAMEWORK | {"toc.yml": toc.replace(parts[section], "")})
    assert "toc_parser#req-18" in {d.requirement for d in ctx.report.diagnostics}


@pytest.mark.parametrize(
    ("status", "of_extension", "level", "severity"),
    [
        ("PUBLISHED", "PUBLISHED", "REQUIRED", "error"),
        ("PUBLISHED", "PUBLISHED", "RECOMMENDED", "warning"),
        ("ACCEPTED", "PUBLISHED", "REQUIRED", "warning"),
        ("PUBLISHED", "DRAFT", "REQUIRED", "warning"),
        ("DEPRECATED", "PUBLISHED", "REQUIRED", None),
        ("PUBLISHED", "WITHDRAWN", "REQUIRED", None),
    ],
)
def test_severity_follows_from_status_and_level(monkeypatch, status, of_extension, level, severity):
    module = modules()["ra"]
    rule = replace(module.rules[0], status=status, level=level, checks=("x",))
    changed = modules() | {"ra": replace(module, status=of_extension, rules=(rule,))}
    monkeypatch.setattr(ruleset, "modules", lambda: changed)
    rules = Ruleset("ra")
    found = rules.rule_of("x")
    assert (rules.severity(found) if found else None) == severity


def test_rules_without_a_check_are_reported(compile):
    skipped = {(s.check, s.reason.partition(":")[0]) for s in compile(SPEC).report.skipped}
    assert ("core/publication-identifier", "no check in this version") in skipped
    assert ("specification/requirements", "for reviewers to judge") in skipped
