"""Runs every stage in order. A stage that cannot run is reported as skipped (index#req-6)."""

from . import authors, layout, metadata, pages, toc
from .checks import CHECKS
from .context import Context


def run(ctx: Context) -> None:
    metadata.read(ctx)  # the rules depend on the type of publication
    layout.run(ctx)
    metadata.run(ctx)
    authors.run(ctx)
    toc.run(ctx)
    layout.after_toc(ctx)
    pages.run(ctx)
    toc.unlisted(ctx)
    _not_checked(ctx)


def _not_checked(ctx: Context) -> None:
    """Report the rules that no check of this version verifies (profiles#req-21)."""
    unverified: dict[tuple[str, str], list[str]] = {}
    for rule in ctx.report.ruleset.rules:
        if rule.observability == "AUDITABLE":
            reason = "for reviewers to judge"
        elif not CHECKS.issuperset(rule.checks) or not rule.checks:
            reason = "no check in this version"
        else:
            continue
        unverified.setdefault((f"{rule.module}/{rule.functionality}", reason), []).append(
            rule.statement
        )
    for (functionality, reason), statements in unverified.items():
        ctx.report.skip(functionality, f"{reason}: {' '.join(statements)}")
    if ctx.event == "release":
        message = "this version only checks: nothing was rendered, recorded or published"
        ctx.report.skip("release", message)
