"""The tests of the Specification Framework, run against the compiler.

`tests/framework/` is a copy of the framework's `resources/tests/`, whose README lists the steps.
`tools/update_framework.py` writes it.
"""

import shutil
from pathlib import Path

import pytest
from conftest import FEATURE
from pytest_bdd import given, parsers, scenarios, then, when

from govstack_compiler import runner
from govstack_compiler.checks import CHECKS, VERIFIES
from govstack_compiler.context import Context
from govstack_compiler.repository import Repository
from govstack_compiler.ruleset import TESTS, modules

FEATURES = Path(__file__).parent / "framework"
RULES = {
    rule.test.removeprefix(TESTS): rule
    for module in modules().values()
    for rule in module.rules
    if rule.test
}

scenarios(str(FEATURES))


def test_every_feature_is_the_test_of_one_rule():
    features = {str(path.relative_to(FEATURES)) for path in FEATURES.rglob("*.feature")}
    assert features == RULES.keys()
    assert {f"{name}.feature" for name in VERIFIES} <= features
    assert {check for checks in VERIFIES.values() for check in checks} <= CHECKS


def test_every_feature_has_the_statement_of_its_rule():
    for name, rule in RULES.items():
        title = (FEATURES / name).read_text("utf-8").partition("\n")[0]
        assert title == f"Feature: {rule.statement}"


@pytest.fixture
def rule(request):
    """The requirement whose test names the feature file of this scenario."""
    rule = RULES[str(request.node.stash[FEATURE].relative_to(FEATURES))]
    if not rule.checks:
        pytest.skip("the compiler does not check this requirement yet")
    return rule


@given(parsers.parse("a valid {type}"), target_fixture="publication")
def valid(rule, type, tmp_path):
    names = {"Building Block Specification": "building-block", "guide": "guide"}
    return Path(shutil.copytree(FEATURES / "publications" / names[type], tmp_path / "publication"))


@given(parsers.parse('the file "{path}" is added'))
def add(publication, path):
    (publication / path).parent.mkdir(parents=True, exist_ok=True)
    (publication / path).touch(exist_ok=False)


@given(parsers.parse('the file "{path}" is removed'))
def remove(publication, path):
    (publication / path).unlink()


@given(parsers.parse('the folder "{path}" is removed'))
def remove_folder(publication, path):
    shutil.rmtree(publication / path)


@given(parsers.parse('the file "{path}" is the only file in "{folder}"'))
def only_file(publication, path, folder):
    assert list((publication / folder).iterdir()) == [publication / path]


@given(parsers.parse('the file "{path}" contains:'))
def write(publication, path, docstring):
    assert (publication / path).exists()
    (publication / path).write_text(docstring + "\n", "utf-8")


@given(parsers.parse('"{new}" is listed after "{line}" in "toc.yml"'))
def list_after(publication, new, line):
    file = publication / "toc.yml"
    lines = file.read_text("utf-8").split("\n")
    (at,) = [i for i, text in enumerate(lines) if text.strip() == line]
    indent = len(lines[at]) - len(lines[at].lstrip()) + (2 if line.endswith(":") else 0)
    lines.insert(at + 1, " " * indent + new)
    file.write_text("\n".join(lines), "utf-8")


@given("the GovStack Index says that the publication is obsolete")
def obsolete():
    pytest.skip("the compiler does not read the GovStack Index yet")


@when("the publication is checked", target_fixture="failed")
def check(publication):
    return _failed(publication)


@when(parsers.parse('the publication is released with the tag "{tag}"'), target_fixture="failed")
def release(publication, tag):
    return _failed(publication, event="release", tag=tag)


def _failed(publication, **options) -> set[str]:
    ctx = Context(Repository(publication), **options)
    runner.run(ctx)
    return {diagnostic.requirement for diagnostic in ctx.report.diagnostics}


@then("the requirement is met")
def met(rule, failed):
    assert not failed & set(rule.checks)


@then("the requirement is not met")
def not_met(rule, failed):
    assert failed & set(rule.checks)


@pytest.mark.parametrize("type", ["building-block", "guide"])
def test_the_publications_the_tests_start_from_are_valid(type):
    assert _failed(FEATURES / "publications" / type) == set()
