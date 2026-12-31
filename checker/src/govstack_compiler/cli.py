"""The `govstack-compiler` command (index#req-5, req-9, req-11 to req-13)."""

import argparse
import os
import sys
import traceback
from pathlib import Path

from . import __version__, output, runner
from .context import Context
from .repository import Repository


def _arguments(arguments: list[str] | None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="govstack-compiler", description="Check a GovStack publication repository."
    )
    parser.add_argument("path", type=Path, help="a checked-out publication repository")
    parser.add_argument("--event", choices=("pull_request", "release"), default="pull_request")
    parser.add_argument("--tag", help="the release tag; required with --event release")
    parser.add_argument(
        "--offline", action="store_true", help="do not use the network; this version never does"
    )
    parser.add_argument(
        "--strict", action="store_true", help="treat draft rules as if they were published"
    )
    parser.add_argument("--format", choices=("text", "json"), default="text")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    options = parser.parse_args(arguments)
    if options.event == "release" and not options.tag:
        parser.error("--event release needs --tag")
    if not options.path.is_dir():
        parser.error(f"{options.path} is not a folder")
    return options


def main(arguments: list[str] | None = None) -> int:
    """Exit with 0 when no check failed, 1 when one did, and 2 when the compiler failed."""
    options = _arguments(arguments)
    on_github = os.environ.get("GITHUB_ACTIONS") == "true"
    try:
        ctx = Context(
            Repository(options.path),
            event=options.event,
            tag=options.tag,
            strict=options.strict,
            repository_name=os.environ.get("GITHUB_REPOSITORY") if on_github else None,
            domain=os.environ.get("PAGES_DOMAIN") or None,
        )
        runner.run(ctx)
        # File names can hold bytes that are not UTF-8.
        sys.stdout.reconfigure(errors="backslashreplace")
        print(output.as_json(ctx) if options.format == "json" else output.as_text(ctx))
        if on_github:
            # With JSON, on standard error, so that standard output stays valid.
            stream = sys.stderr if options.format == "json" else sys.stdout
            stream.reconfigure(errors="backslashreplace")
            for diagnostic in ctx.report.diagnostics:
                print(output.annotation(diagnostic), file=stream)
            if path := os.environ.get("GITHUB_STEP_SUMMARY"):
                with open(path, "a", encoding="utf-8", errors="backslashreplace") as file:
                    file.write(output.summary(ctx))
    except Exception:
        traceback.print_exc()
        print("govstack-compiler: the compiler itself failed", file=sys.stderr)
        return 2
    return 1 if ctx.report.failed else 0
