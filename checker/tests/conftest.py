"""Small publications, valid until a test changes a file."""

from pathlib import Path

import pytest

from govstack_compiler import runner
from govstack_compiler.context import Context
from govstack_compiler.repository import Repository

METADATA = """\
---
name: Wallet
abstract: What it is.
url: https://specs.govstack.global/bb/wallet/
repository: https://github.com/GovStackWorkingGroup/bb-wallet
urn: govstack:spec:bb:wallet
owner_group: govstack:wg:cfid
capabilities:
  - id: custody
    title: Custody
    description: Keeps credentials.
versions:
  - version: 1.10
    release_date: 2026-06
    short_description: Second.
    latest: true
  - version: 1.1.0
    release_date: 2025-11-20
    short_description:
"""
AUTHORS = """\
---
authors:
  - name: María José García
    roles: [Author, Reviewer]
    urn: govstack:person:maria-jose-garcia
    url:
"""
TOC = """\
---
toc:
  introduction:
    - overview.md
    - terminology.yml
    - references.yml
  modules:
    - core:
        - introduction.md
        - functionalities/secure-storage.md
    - extensions/proximity:
        - introduction.md
        - functionalities/near-field.md
  resources:
    - api/
    - guide.md
"""
WORKFLOW = """\
name: Compile
on:
  pull_request:
  release:
    types: [published]
jobs:
  compile:
    uses: GovStackWorkingGroup/publications-compiler/.github/workflows/compile.yml@v1
"""
COMMON = {
    ".github/CODEOWNERS": "/metadata.yml @GovStackWorkingGroup/editorial-committee\n",
    ".github/workflows/compile.yml": WORKFLOW,
    "ADR/.keep": "",
    "assets/flow.png": "",
    "README.md": "# Read me\n",
    "metadata.yml": METADATA,
    "authors.yml": AUTHORS,
    "toc.yml": TOC,
    "introduction/overview.md": "---\ntitle: Overview\n---\n\nText.\n",
    "introduction/terminology.yml": "terms: []\n",
    "introduction/references.yml": "Standards:\n  - RFC 2119\n",
    "resources/api/Open-API.json": "{}",
    "resources/guide.md": "# Guide\n",
}
SPEC = COMMON | {
    "modules/core/introduction.md": "---\ntitle: Core\ndescription: The core.\n---\n",
    "modules/core/functionalities/secure-storage.md": (
        "---\ntitle: Secure storage\nrealises: [custody]\nrequirements: []\n---\n"
    ),
    "modules/extensions/proximity/introduction.md": (
        "---\nid: proximity\nstatus: DRAFT\ntitle: Proximity\nrequires: []\n---\n"
    ),
    "modules/extensions/proximity/functionalities/near-field.md": "---\ntitle: NFC\n---\n",
}
GUIDE = COMMON | {
    "metadata.yml": METADATA.replace("spec:bb:wallet", "guide:wallet")
    .replace("/bb/wallet/", "/guide/wallet/")
    .replace(METADATA[METADATA.index("capabilities:") : METADATA.index("versions:")], ""),
    "toc.yml": "toc:\n  introduction: [overview.md, terminology.yml, references.yml]\n"
    "  chapters:\n    - First steps:\n        - first.md\n    - last.md\n"
    "  resources: [api/, guide.md]\n",
    "chapters/first.md": "# First\n",
    "chapters/last.md": "# Last\n",
}

# The Specification Framework: a specification like any other, checked with its own extension.
FRAMEWORK = SPEC | {
    "metadata.yml": METADATA.replace("spec:bb:wallet", "spec").replace(
        "/bb/wallet/", "/specification-framework/"
    ),
}


@pytest.fixture
def compile(tmp_path):
    """Write a publication and check it. A file set to None is left out."""

    def run(files, **options) -> Context:
        for name, content in files.items():
            if content is None:
                continue
            path = tmp_path / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content if isinstance(content, bytes) else content.encode())
        ctx = Context(Repository(tmp_path), **options)
        runner.run(ctx)
        return ctx

    return run


FEATURE = pytest.StashKey[Path]()


def pytest_bdd_before_scenario(request, feature):
    """Keep the feature file of the scenario, which tells its requirement."""
    request.node.stash[FEATURE] = Path(feature.filename)
