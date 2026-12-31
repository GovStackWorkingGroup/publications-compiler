"""What the checks accept, where they point, and how the command reports them."""

import json
import subprocess

import pytest
from conftest import GUIDE, METADATA, SPEC

from govstack_compiler import output
from govstack_compiler.authors import person_id
from govstack_compiler.cli import main
from govstack_compiler.namespaces import publication_path, type_of
from govstack_compiler.yamlio import YamlError, load

OVERVIEW = "introduction/overview.md"


def overview(body):
    return SPEC | {OVERVIEW: "---\ntitle: Overview\n---\n" + body}


def places(ctx):
    return [(d.requirement, d.file, d.line) for d in ctx.report.diagnostics]


ACCEPTED_TAGS = """
{% hint style="warning" %}
See [the guide](../resources/guide.md).
{% endhint %}

{% tabs %}
{% tab title="A" %}
{% hint %}
One.
{% endhint %}
{% endtab %}

{% tab title="B \\"b\\"" %}
```yaml
{% not a tag %}
```
{% endtab %}
{% endtabs %}

{% stepper %}
{% step %}
Write `{% hint %}`.
{% endstep %}
{% endstepper %}

{% code title="a" lineNumbers="true" %}
```
a
```
{% endcode %}

{% content-ref url="/resources/guide.md" %}
[Guide](/resources/guide.md)
{% endcontent-ref %}

{% content-ref url="/resources/guide.md" %}

{% file src="/assets/flow.png" %}
{% file src="/assets/flow.png" %}
A caption.
{% endfile %}

{% embed url="https://example.org/video" %}
{% openapi operation="list" %}

{% raw %}
{% hint %} and {% anything %}
{% endhint %}
{% endraw %}

<!-- [old](gone.md) <img src="gone.png"> -->

Links: [a](#x), <https://example.org>, [b](mailto:a@example.org), [c](/resources/guide.md#part),
[d](/resources/api), [e](govstack:spec:bb:wallet#req-4), `[f](gone.md)`.
"""


def test_accepted_tags_and_links(compile):
    ctx = compile(overview(ACCEPTED_TAGS))
    assert places(ctx) == []
    skipped = {s.check for s in ctx.report.skipped}
    assert {"page_parser#req-12", "tag_parser#req-26"} <= skipped


def test_links_point_to_their_line(compile):
    ctx = compile(overview("\nText\n[a](one.md) and\n[b](two.md)\n\n| a |\n|---|\n| [c](3.md) |\n"))
    assert [line for _, _, line in places(ctx)] == [6, 7, 11]


def test_links_inside_a_tag_are_still_errors(compile):
    ctx = compile(overview("{% hint %}\n[a](gone.md)\n{% endhint %}\n"), strict=True)
    assert [(d.severity, d.requirement) for d in ctx.report.diagnostics] == [
        ("error", "page_parser#req-7")
    ]


def test_included_text_is_reported_in_its_own_file(compile):
    files = overview('One\n\n{% include "shared.md" %}\n\n[a](gone.md)\n')
    files["introduction/shared.md"] = "---\ntitle: S\n---\nShared\n\n[b](missing.md)\n"
    ctx = compile(files)
    assert places(ctx) == [
        ("page_parser#req-7", "introduction/shared.md", 6),
        ("page_parser#req-7", OVERVIEW, 8),
    ]


def test_versions_are_read_as_text(compile):
    ctx = compile(SPEC, domain="beta.example.org")
    assert ctx.publication["version"] == "1.10"
    assert ctx.publication["version_urls"] == {
        "1.10": "https://beta.example.org/bb/wallet/1.10",
        "1.1.0": "https://beta.example.org/bb/wallet/1.1.0",
    }


def test_a_release_compiles_the_version_of_its_tag(compile):
    ctx = compile(SPEC, event="release", tag="v1.1.0")
    assert ctx.publication["version"] == "1.1.0"
    assert any("nothing was rendered" in s.reason for s in ctx.report.skipped)


def test_a_stage_without_input_is_skipped_and_the_others_run(compile):
    ctx = compile(SPEC | {"toc.yml": "toc: [\n", "authors.yml": "authors: []\n"})
    assert {d.requirement for d in ctx.report.diagnostics} == {
        "toc_parser#req-1",
        "authors_compiler#req-1",
    }
    assert {"pages", "repository_layout#req-10"} <= {s.check for s in ctx.report.skipped}


def test_an_empty_folder_reports_what_is_missing(compile):
    assert {d.requirement for d in compile({}).report.diagnostics} == {
        *("repository_layout#req-1", "repository_layout#req-2"),
        *("repository_layout#req-6", "repository_layout#req-7"),
    }


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("María José García", "maria-jose-garcia"),
        ("Nico Lück", "nico-luck"),
        ("Søren O'Neil", "soren-oneil"),
        ("李雷", None),
    ],
)
def test_person_id(name, expected):
    assert person_id(name) == expected


@pytest.mark.parametrize(
    ("urn", "rules", "path"),
    [
        ("govstack:process", ("publication", "process"), "/process/"),
        (
            "govstack:ra:architecture",
            ("publication", "reference-architecture"),
            "/ra/architecture/",
        ),
        ("govstack:ra:a:b", (None, None), None),
        ("govstack:spec", ("normative", "specification-framework"), "/specification-framework/"),
        ("govstack:spec:cfr", ("normative", "cross-functional-requirements"), "/cfr/"),
        ("govstack:spec:bb:wallet", ("normative", "building-block"), "/bb/wallet/"),
        ("govstack:guide:x", ("publication", "guide"), "/guide/x/"),
        ("govstack:terminology", ("publication", "terminology"), "/terminologies/"),
        ("govstack:terminology:common", ("publication", "terminology"), None),
        ("govstack:other", (None, None), None),
    ],
)
def test_namespaces(urn, rules, path):
    assert (type_of(urn), publication_path(urn)) == (rules, path)


@pytest.mark.parametrize("text", ["a: &x [*x]", "? [a]\n: b", "a: *gone", "- [" * 3000, "\x00"])
def test_yaml_that_cannot_be_read(text):
    with pytest.raises(YamlError):
        load(text)


def test_only_files_tracked_by_git_are_checked(compile, tmp_path):
    compile(SPEC)
    git = ["git", "-C", str(tmp_path)]
    subprocess.run([*git, "init", "-q"], check=True)
    subprocess.run([*git, "add", "."], check=True)
    ctx = compile({"research/notes.md": "", "introduction/draft.md": "# D\n"})
    assert places(ctx) == []
    ctx = compile({OVERVIEW: "# O\n\n[d](draft.md)\n"})
    assert "not tracked by git" in ctx.report.diagnostics[0].message


def test_a_symbolic_link_out_of_the_repository_is_not_followed(compile, tmp_path_factory, tmp_path):
    secret = tmp_path_factory.mktemp("outside") / "secret.md"
    secret.write_text("# Secret\n")
    compile(SPEC)
    (tmp_path / "resources/guide.md").unlink()
    (tmp_path / "resources/guide.md").symlink_to(secret)
    assert {r for r, _, _ in places(compile({}))} == {"toc_parser#req-3"}


# The command


@pytest.fixture(autouse=True)
def outside_github(monkeypatch):
    for name in ("GITHUB_ACTIONS", "GITHUB_REPOSITORY", "GITHUB_STEP_SUMMARY", "PAGES_DOMAIN"):
        monkeypatch.delenv(name, raising=False)


def test_exit_status(compile, tmp_path, monkeypatch, capsys):
    compile(GUIDE)
    assert main([str(tmp_path)]) == 0
    compile({"authors.yml": "authors: []\n"})
    assert main([str(tmp_path)]) == 0
    assert main([str(tmp_path), "--strict"]) == 1
    monkeypatch.setattr("govstack_compiler.runner.run", lambda ctx: 1 / 0)
    assert main([str(tmp_path)]) == 2
    with pytest.raises(SystemExit) as error:
        main([str(tmp_path), "--event", "release"])
    assert error.value.code == 2


def test_json(compile, tmp_path, capsys):
    compile(SPEC | {"authors.yml": "authors: []\n"})
    main([str(tmp_path), "--format", "json", "--strict"])
    report = json.loads(capsys.readouterr().out)
    assert (report["passed"], report["errors"]) == (False, 1)
    assert report["diagnostics"][0]["requirement"] == "authors_compiler#req-1"
    assert report["diagnostics"][0]["rule"] == "core/metadata-and-authors"
    assert report["rules"] == ["core", "normative"]
    assert "core/metadata-and-authors" in [s["check"] for s in report["skipped"]]


def test_text_of_a_publication_cannot_issue_workflow_commands(
    compile, tmp_path, monkeypatch, capsys
):
    """The compiler runs on pull requests from anyone."""
    attack = '"x\\n::error::a\\r::add-mask::b"'
    compile(SPEC | {"metadata.yml": METADATA.replace("name: Wallet", f"name: Wallet\n{attack}: 1")})
    summary = tmp_path.parent / "summary.md"
    monkeypatch.setenv("GITHUB_ACTIONS", "true")
    monkeypatch.setenv("GITHUB_REPOSITORY", "govstackworkinggroup/bb-wallet")
    monkeypatch.setenv("GITHUB_STEP_SUMMARY", str(summary))
    assert main([str(tmp_path)]) == 0
    commands = [x for x in capsys.readouterr().out.splitlines() if x.lstrip().startswith("::")]
    assert len(commands) == 1
    assert commands[0].startswith(
        "::warning title=metadata_parser#req-3,file=metadata.yml,line=3::"
    )
    assert "checks passed" in summary.read_text()


def test_summary_has_no_markup_from_the_publication(compile):
    ctx = compile(SPEC | {"metadata.yml": METADATA + '"<img src=x>|@all [a](b)": 1\n'})
    row = next(x for x in output.summary(ctx).splitlines() if "unknown key" in x)
    assert "<img" not in row and "@all" not in row and "[a]" not in row
    assert row.count("|") == 6
