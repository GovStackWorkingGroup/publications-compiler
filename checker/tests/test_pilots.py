"""The findings on snapshots of real publications.

They are listed in the roadmap, `projects/publications-compiler/pilot-bb-file-management.md`.
"""

from collections import Counter
from pathlib import Path

from govstack_compiler import runner
from govstack_compiler.context import Context
from govstack_compiler.repository import Repository

FIXTURES = Path(__file__).parent / "fixtures"


def findings(name, strict=True):
    ctx = Context(Repository(FIXTURES / name), strict=strict)
    runner.run(ctx)
    return ctx, Counter((d.severity, d.requirement) for d in ctx.report.diagnostics)


def test_document_management():
    """GovStackWorkingGroup/bb-document-management, branch 1.0-rc, commit 8eec14a."""
    ctx, found = findings("bb-document-management-1.0-rc")
    assert found == {
        ("error", "authors_compiler#req-2"): 22,
        ("warning", "metadata_parser#req-3"): 1,
        ("warning", "metadata_parser#req-18"): 3,
        ("warning", "metadata_parser#req-35"): 1,
    }
    ctx, found = findings("bb-document-management-1.0-rc", strict=False)
    assert not ctx.report.failed
    assert (sum(found.values()), ctx.report.pending) == (27, 22)
    assert ctx.publication["version"] == "1.0-rc"
    assert ctx.publication["path"] == "/bb/dms/"


def test_legacy_layout():
    """GovStackWorkingGroup/bb-file-management, branch v0.3-(new-spec-framework), c545df4."""
    _, found = findings("bb-file-management-0.3-legacy")
    assert found == {
        ("error", "repository_layout#req-2"): 2,
        ("error", "repository_layout#req-6"): 1,
        ("error", "repository_layout#req-7"): 1,
        ("error", "repository_layout#req-10"): 1,
        ("error", "authors_compiler#req-4"): 1,
        ("error", "toc_parser#req-3"): 1,
        ("error", "page_parser#req-15"): 1,
        ("warning", "repository_layout#req-19"): 1,
        ("warning", "metadata_parser#req-18"): 1,
        ("warning", "metadata_parser#req-35"): 1,
        ("warning", "toc_parser#req-5"): 1,
    }
