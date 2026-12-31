"""The report as text, JSON, GitHub annotations and a job summary (index#req-12, req-13)."""

import json

from . import __version__
from .context import Context
from .diagnostics import Diagnostic
from .ruleset import ERROR, WARNING


def _where(diagnostic: Diagnostic) -> str:
    if not diagnostic.file:
        return ""
    return diagnostic.file + (f":{diagnostic.line}" if diagnostic.line else "")


def _plural(count: int, noun: str) -> str:
    return f"{count} {noun}{'' if count == 1 else 's'}"


def _totals(ctx: Context) -> str:
    report = ctx.report
    errors, warnings = report.count(ERROR), report.count(WARNING)
    skipped = len(report.skipped)
    pending = f" ({report.pending} to become errors)" if report.pending else ""
    return (
        f"{_plural(errors, 'error')}, {_plural(warnings, 'warning')}{pending}, "
        f"{_plural(skipped, 'group')} of rules or checks not run"
    )


def as_text(ctx: Context) -> str:
    lines = [
        ": ".join(part for part in (_where(d), d.severity, d.message) if part)
        + f" [{d.rule}, {d.requirement}]"
        for d in ctx.report.diagnostics
    ]
    lines += [f"skipped: {s.check}: {s.reason}" for s in ctx.report.skipped]
    return "\n".join([*lines, _totals(ctx)])


def as_json(ctx: Context) -> str:
    report = ctx.report
    return json.dumps(
        {
            "compiler": __version__,
            "event": ctx.event,
            "publication": ctx.publication,
            "rules": ctx.report.ruleset.modules,
            "passed": not report.failed,
            "errors": report.count(ERROR),
            "warnings": report.count(WARNING),
            "warnings_to_become_errors": report.pending,
            "diagnostics": [vars(d) for d in report.diagnostics],
            "skipped": [vars(s) for s in report.skipped],
        },
        indent=2,
        ensure_ascii=False,
    )


def annotation(diagnostic: Diagnostic) -> str:
    def escape(text: str) -> str:
        return text.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")

    def value(text: object) -> str:
        return escape(str(text)).replace(":", "%3A").replace(",", "%2C")

    properties = [f"title={value(diagnostic.requirement)}"]
    if diagnostic.file:
        properties.append(f"file={value(diagnostic.file)}")
        if diagnostic.line:
            properties.append(f"line={diagnostic.line}")
    return f"::{diagnostic.severity} {','.join(properties)}::{escape(diagnostic.message)}"


def _cell(text: str) -> str:
    """Text for a Markdown table. The report holds text from the publication, so no markup."""
    for old, new in (("&", "&amp;"), ("<", "&lt;"), (">", "&gt;"), ("|", "&#124;"), ("@", "&#64;")):
        text = text.replace(old, new)
    return text.replace("[", "&#91;").replace("`", "")


def summary(ctx: Context) -> str:
    report = ctx.report
    result = "failed" if report.failed else "passed"
    lines = [f"## GovStack compiler: checks {result}", "", _totals(ctx) + ".", ""]
    if ctx.event == "release":
        lines += ["**This version only checks. Nothing was rendered, recorded or published.**", ""]
    if report.pending:
        lines += [
            f"{report.pending} of the warnings become errors when the rules they fail, which are "
            "still drafts, are published in the Specification Framework.",
            "",
        ]
    if report.diagnostics:
        lines += ["| | Where | Message | Rule | Check |", "|---|---|---|---|---|"]
        # Errors first. GitHub limits a summary to 1 MiB.
        ordered = sorted(
            report.diagnostics, key=lambda d: (d.severity != ERROR, d.level != "REQUIRED")
        )
        for d in ordered[:1000]:
            cells = (d.severity, _where(d), d.message, d.rule, d.requirement)
            lines.append("| " + " | ".join(_cell(cell)[:500] for cell in cells) + " |")
        if len(ordered) > 1000:
            lines += ["", f"{len(ordered) - 1000} more are in the log."]
        lines.append("")
    if report.skipped:
        lines += ["<details><summary>Rules that were not checked</summary>", ""]
        lines += [f"- {_cell(s.check)}: {_cell(s.reason)}" for s in report.skipped]
        lines += ["", "</details>", ""]
    return "\n".join(lines)
