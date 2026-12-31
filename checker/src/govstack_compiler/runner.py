"""Runs every stage in order. A stage that cannot run is reported as skipped (index#req-6)."""

from . import authors, layout, metadata, pages, toc
from .context import Context


def run(ctx: Context) -> None:
    metadata.read(ctx)  # the layout depends on the profile
    layout.run(ctx)
    metadata.run(ctx)
    authors.run(ctx)
    toc.run(ctx)
    layout.after_toc(ctx)
    pages.run(ctx)
    toc.unlisted(ctx)
    _not_in_this_version(ctx)


def _not_in_this_version(ctx: Context) -> None:
    skip = ctx.report.skip
    reason = "this version does not read GovStack Records"
    skip("profiles#req-4", f"{reason}: the proposal of the `urn` is not checked")
    skip("profiles#req-5", f"{reason}: `owner_group` is not checked")
    skip("profiles#req-6", f"{reason}: obsoletion is not checked")
    if ctx.profile == "spec":
        reason = "not checked in this version"
        skip("modules_parser", f"declarations of extensions are {reason}")
        skip("requirements_parser", f"functionalities, requirements and capabilities are {reason}")
        skip("requirement_id_checker", f"requirement identifiers are {reason}")
    if ctx.event == "release":
        skip("release", "this version only checks: nothing was rendered, recorded or published")
