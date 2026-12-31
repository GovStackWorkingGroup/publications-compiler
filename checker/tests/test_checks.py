"""Every check, on a publication that fails it and nothing else."""

import pytest
from conftest import AUTHORS, FRAMEWORK, GUIDE, METADATA, SPEC, TOC, WORKFLOW

from govstack_compiler.checks import CHECKS

L, M, P, A, T, G, X = (
    "repository_layout#req-",
    "metadata_parser#req-",
    "profiles#req-",
    "authors_compiler#req-",
    "toc_parser#req-",
    "page_parser#req-",
    "tag_parser#req-",
)
CASES = []


def case(name, changes, *checks, base=SPEC, **options):
    CASES.append(pytest.param(base | changes, checks, options, id=name))


def meta(old, new, base=METADATA):
    assert old in base
    return {"metadata.yml": base.replace(old, new)}


def toc(old, new):
    assert old in TOC
    return {"toc.yml": TOC.replace(old, new)}


def author(old, new):
    assert old in AUTHORS
    return {"authors.yml": AUTHORS.replace(old, new)}


def page(body):
    return {"introduction/overview.md": "---\ntitle: Overview\n---\n" + body}


def guide_urn(old, new):
    return meta(old, new, GUIDE["metadata.yml"])


# Layout
case("no authors file", {"authors.yml": None}, L + "1")
case("no ADR", {"ADR/.keep": None}, L + "2")
case(
    "no chapters",
    {"chapters/first.md": None, "chapters/last.md": None},
    *(L + "4", T + "3", T + "3"),
    base=GUIDE,
)
case(
    "two bodies",
    {
        "toc.yml": TOC.replace("  modules:", "  chapters: [one.md]\n  modules:"),
        "chapters/one.md": "# 1",
    },
    *(L + "5", T + "2", T + "2"),
)
case("no codeowners", {".github/CODEOWNERS": None}, L + "6")
case(
    "later pattern wins",
    {".github/CODEOWNERS": SPEC[".github/CODEOWNERS"] + "* @someone\n"},
    L + "6",
)
case("no workflow", {".github/workflows/compile.yml": None}, L + "7")
case(
    "no release event",
    {".github/workflows/compile.yml": WORKFLOW.replace("[published]", "[created]")},
    L + "7",
)
case(
    "calls something else",
    {".github/workflows/compile.yml": WORKFLOW.replace("publications-compiler", "other")},
    L + "7",
)
case("root file", {"notes.txt": ""}, L + "8")
case(
    "page not snake_case",
    {"resources/My-Guide.md": "# G"} | toc("guide.md", "My-Guide.md"),
    L + "10",
    T + "5",
)
case("root folder", {"extra/file.md": ""}, L + "13")
case(
    "no modules",
    {n: None for n in SPEC if n.startswith("modules/")},
    L + "18",
    *[T + "3"] * 2,
    T + "29",
)
case(
    "legacy layout",
    {n: None for n in SPEC if n.startswith("modules/")}
    | {
        "requirements/secure-storage.md": "---\ntitle: S\nrequirements: []\n---\n",
        "toc.yml": TOC[: TOC.index("  modules:")]
        + "  requirements: [secure-storage.md]\n  resources: [api/, guide.md]\n",
    },
    L + "19",
)
case(
    "functionality not kebab-case",
    {
        "modules/core/functionalities/secure-storage.md": None,
        "modules/core/functionalities/secure_storage.md": "# S",
    }
    | toc("secure-storage", "secure_storage"),
    L + "20",
)

# Metadata
case("metadata does not parse", {"metadata.yml": "name: [\n"}, M + "1")
case("key written twice", {"metadata.yml": METADATA + "name: Again\n"}, M + "1")
case("no abstract", meta("abstract: What it is.", "abstract:"), M + "2")
case("unknown key", {"metadata.yml": METADATA + "maturity: 1\n"}, M + "3")
case("name with type", meta("name: Wallet", "name: Wallet Building Block Specification"), M + "4")
case("repository not https", meta("https://github", "http://github"), M + "5")
case("url not https", meta("https://specs", "http://specs"), M + "5/url")
case("other repository", {}, M + "6", repository_name="GovStackWorkingGroup/bb-other")
case("urn syntax", meta("spec:bb:wallet", "spec:bb:Wallet"), M + "7")
case("retired urn", meta("spec:bb:wallet", "bb:wallet"), M + "8")
case("unlisted namespace", meta("spec:bb:wallet", "spec:other"), M + "9")
case("owner", meta("govstack:wg:cfid", "cfid"), M + "10")
case(
    "versions not a list",
    {"metadata.yml": METADATA[: METADATA.index("versions:")] + "versions: 1.0\n"},
    M + "11",
)
case("same version twice", meta("1.1.0", "1.10"), M + "12")
case("no release_date key", meta("    release_date: 2026-06\n", ""), M + "13")
case("impossible date", meta("2025-11-20", "2025-02-30"), M + "14")
case("no latest", meta("    latest: true\n", ""), M + "15")
case("latest false", {"metadata.yml": METADATA + "    latest: false\n"}, M + "15/false")
case("version syntax", meta("1.1.0", "v1"), M + "16")
case("url_suffix", {"metadata.yml": METADATA + "    url_suffix: /x\n"}, M + "18")
case("unknown version key", {"metadata.yml": METADATA + "    color: red\n"}, M + "19")
case("tag without version", {}, M + "21", event="release", tag="v9.9.9")
case(
    "capabilities in a guide",
    {"metadata.yml": GUIDE["metadata.yml"] + "capabilities: []\n"},
    M + "31",
    base=GUIDE,
)
case("no path", guide_urn("guide:wallet", "terminology:wallet"), M + "33", base=GUIDE)
case("url path", meta("global/bb/wallet/", "global/bb-wallet/"), M + "35")
case("no profile", meta("spec:bb:wallet", "other:wallet"), P + "2")

# Profiles
stated = {"chapters/first.md": "---\ntitle: F\nrequirements: []\n---\n"}
RA = GUIDE | guide_urn("guide:wallet", "ra:wallet")
RA["metadata.yml"] = RA["metadata.yml"].replace("/guide/", "/ra/")
case("requirements in a guide", stated, P + "9", base=GUIDE)
case("requirements in a reference architecture", stated, P + "10", base=RA)
case(
    "obligation in a reference architecture",
    {"chapters/first.md": "# F\n\nIt MUST.\n\n`MUST`\n"},
    P + "11",
    base=RA,
)

# Authors
case("no authors", {"authors.yml": "authors: []\n"}, A + "1")
case("no person", author("urn: govstack:person:maria-jose-garcia", "urn:"), A + "2")
case("person syntax", author("maria-jose-garcia", "María"), A + "4")
case("same person twice", {"authors.yml": AUTHORS + AUTHORS[AUTHORS.index("  - name") :]}, A + "5")
case("other identifier", author("maria-jose-garcia", "mj"), A + "6")
case("person url", author("url:", "url: example.org"), A + "7")
case("unknown author key", author("url:", "email:"), A + "8")
case("unknown role", author("Reviewer", "Boss"), A + "18")

# Table of contents
case("no toc key", {"toc.yml": "pages: []\n"}, T + "1")
case("unknown section", {"toc.yml": TOC + "  annex: [a.md]\n"}, T + "2")
case("missing page", toc("    - overview.md", "    - overview.md\n    - gone.md"), T + "3")
case("unlisted file", {"resources/extra.txt": ""}, T + "5")
case("subsection in resources", toc("- guide.md", "- guide.md\n    - More: [x.md]"), T + "7")
nested = GUIDE["toc.yml"].replace("- first.md", "- first.md\n        - Deep: [x.md]")
case("nested subsection", {"toc.yml": nested}, T + "8", base=GUIDE)
hollow = GUIDE["toc.yml"].replace("- last.md", "- last.md\n    - Empty: []")
case("empty subsection", {"toc.yml": hollow}, T + "9", base=GUIDE)
twin = GUIDE["toc.yml"].replace("- last.md", "- First steps: [last.md]")
case("same subsection title", {"toc.yml": twin}, T + "10", base=GUIDE)
case("missing folder", toc("- guide.md", "- guide.md\n    - gone/"), T + "13")
case("yaml page", toc("- guide.md", "- guide.md\n    - data.yml"), T + "15")
case("other page", toc("- guide.md", "- guide.md\n    - data.csv"), T + "16")
case(
    "no introduction",
    toc(TOC[TOC.index("  intro") : TOC.index("  modules")], ""),
    T + "17",
    *[T + "5"] * 3,
)
case(
    "no body",
    {
        "toc.yml": GUIDE["toc.yml"].replace(
            GUIDE["toc.yml"][
                GUIDE["toc.yml"].index("  chapters") : GUIDE["toc.yml"].index("  resources")
            ],
            "",
        )
    },
    T + "18",
    *[T + "5"] * 2,
    base=GUIDE,
)
case("listed twice", toc("- guide.md", "- guide.md\n    - ./guide.md"), T + "20")
case("path outside", toc("- guide.md", "- guide.md\n    - ../README.md"), T + "21")
case("page beside modules", toc("    - core:", "    - loose.md\n    - core:"), T + "28")
case("unknown module", toc("  resources:", "    - other: [x.md]\n  resources:"), T + "29")
core = TOC[TOC.index("    - core:") : TOC.index("    - extensions")]
case(
    "core not first",
    toc(core, "")
    | {"toc.yml": TOC.replace(core, "").replace("  resources:", core + "  resources:")},
    T + "31",
)
case(
    "introduction not first",
    toc(
        core,
        "    - core:\n        - functionalities/secure-storage.md\n        - introduction.md\n",
    ),
    T + "32",
)
extension = TOC[TOC.index("    - extensions") : TOC.index("  resources")]
case("module not listed", toc(extension, ""), T + "33", *[T + "5"] * 2)

# Pages
case("not utf-8", {"resources/guide.md": b"# Gu\xefde\n"}, G + "1")
case("open front matter", {"resources/guide.md": "---\ntitle: G\n# Guide\n"}, G + "2")
case("front matter does not parse", {"resources/guide.md": "---\na: [\n---\nText.\n"}, G + "2")
case("no title", {"resources/guide.md": "Text.\n"}, G + "3")
case("unknown front matter", {"resources/guide.md": "---\ntitle: G\nnote: x\n---\n"}, G + "4")
case("broken link", page("[x](gone.md)"), G + "7")
case("broken HTML image", page('<img alt="" src="/assets/gone.png">'), G + "7")
case("link to unlisted page", page("[x](../README.md)"), G + "8")
case("image elsewhere", {"resources/api/a.png": ""} | page("![x](/resources/api/a.png)"), G + "9")
case("link outside", page("[x](../../other.md)"), G + "11")
case("references shape", {"introduction/references.yml": "- RFC 2119\n"}, G + "15")
case("empty references group", {"introduction/references.yml": "Standards:\n"}, G + "15/empty")
case("relative asset", page("![x](../assets/flow.png)"), G + "17")
case(
    "gitbook asset",
    {".gitbook/assets/a.png": ""} | page("![x](../.gitbook/assets/a.png)"),
    G + "20",
)

# Tags
hint = '{% hint style="info" %}\nNote.\n{% endhint %}\n'
tab = '{% tab title="A" %}\nA\n{% endtab %}\n'
case("not closed", page("{% hint %}\nNote.\n"), X + "4")
case("closes nothing", page("{% endhint %}\n"), X + "4")
case("no attribute", page("{% embed %}\n"), X + "6")
case("unknown attribute", page('{% raw color="red" %}\nx\n{% endraw %}\n'), X + "7")
case("unknown tag", page("{% abstract %}\nx\n{% endabstract %}\n"), X + "8")
case("unsupported tag", page("{% columns %}\nx\n{% endcolumns %}\n"), X + "9")
case("tag in a line", page("Use {% hint %} here.\n"), X + "10")
case("hint style", page(hint.replace("info", "loud")), X + "13")
case("hint in hint", page("{% hint %}\n" + hint + "{% endhint %}\n"), X + "14")
case("text in tabs", page("{% tabs %}\nLoose.\n" + tab + "{% endtabs %}\n"), X + "15")
case("tab alone", page(tab), X + "16")
case("same tab title", page("{% tabs %}\n" + tab * 2 + "{% endtabs %}\n"), X + "17")
step = "{% step %}\nOne\n{% endstep %}\n"
case("text in stepper", page("{% stepper %}\nLoose.\n" + step + "{% endstepper %}\n"), X + "18")
case("step alone", page(step), X + "19")
case("code without a block", page("{% code %}\nText.\n{% endcode %}\n"), X + "21")
case("code overflow", page('{% code overflow="x" %}\n```\na\n```\n{% endcode %}\n'), X + "21/value")
case("card without title", page('{% content-ref url="https://x.org" %}\n'), X + "23")
case("embed url", page('{% embed url="http://x.org" %}\n'), X + "25")
case("include not markdown", page('{% include "/toc.yml" %}\n'), X + "28")
case(
    "include cycle",
    {"introduction/a.md": '{% include "/introduction/a.md" %}\n'} | page('{% include "a.md" %}\n'),
    X + "29",
)
case("include listed page", page('{% include "/resources/guide.md" %}\n'), X + "29/listed")


@pytest.mark.parametrize(("files", "checks", "options"), CASES)
def test_check(compile, files, checks, options):
    # Strict, so that the level of each rule shows.
    ctx = compile(files, strict=True, **options)
    found = [(d.requirement, d.severity) for d in ctx.report.diagnostics]
    rules = [ctx.report.ruleset.rule_of(check) for check in checks]
    expected = [
        (check.partition("/")[0], "error" if rule.required else "warning")
        for check, rule in zip(checks, rules, strict=True)
    ]
    # A check may fail more than once for one mistake; which checks fail is what matters.
    assert set(found) == set(expected)


def test_every_check_has_a_case():
    assert {check for param in CASES for check in param.values[1]} == CHECKS


@pytest.mark.parametrize(
    "files", [SPEC, GUIDE, RA, FRAMEWORK], ids=["bb", "guide", "ra", "framework"]
)
def test_a_valid_publication_has_no_diagnostics(compile, files):
    assert compile(files, strict=True).report.diagnostics == []
