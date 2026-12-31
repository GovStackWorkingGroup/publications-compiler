"""Stage: the folders and files at the root of the repository (repository_layout.md)."""

import posixpath
import re

from .context import Context
from .yamlio import YamlError, YList, YMap

ROOT_FILES = {"metadata.yml", "authors.yml", "toc.yml"}
ACCEPTED_FILES = {"README.md", "LICENSE", "CHANGELOG.md", "RELEASE_NOTES.md"}
REQUIRED_FOLDERS = ("ADR", "assets", "introduction", "resources")
FOLDERS = {*REQUIRED_FOLDERS, "chapters", "modules"}
CODEOWNERS = ".github/CODEOWNERS"
EDITORS = "@govstackworkinggroup/editorial-committee"
WORKFLOW = ".github/workflows/compile.yml"
REUSABLE = "govstackworkinggroup/publications-compiler/.github/workflows/compile.yml@"

SNAKE = re.compile(r"[a-z][a-z0-9]*(_[a-z0-9]+)*")
KEBAB = re.compile(r"[a-z][a-z0-9]*(-[a-z0-9]+)*")


def run(ctx: Context) -> None:
    repo, add = ctx.repo, ctx.report.add
    for name in sorted(ROOT_FILES - repo.files):
        add("repository_layout#req-1", repo.missing(name), name)
    for folder in REQUIRED_FOLDERS:
        if folder not in repo.folders:
            message = f"the folder `{folder}/` is missing; an empty one holds a `.keep` file"
            add("repository_layout#req-2", message)
    _body(ctx)
    _root(ctx)
    _codeowners(ctx)
    _workflow(ctx)
    _functionality_names(ctx)


def _body(ctx: Context) -> None:
    folders, add = ctx.repo.folders, ctx.report.add
    if ctx.profile is None:
        reason = "the profile could not be read from `urn` in `metadata.yml`"
        for check in ("req-4", "req-18", "req-19"):
            ctx.report.skip(f"repository_layout#{check}", reason)
    elif ctx.profile != "spec":
        if "chapters" not in folders:
            add("repository_layout#req-4", "the folder `chapters/` is missing")
    else:
        modules, legacy = "modules" in folders, "requirements" in folders
        if modules and legacy:
            add("repository_layout#req-18", "`modules/` and `requirements/` both exist; keep one")
        elif legacy:
            message = (
                "`requirements/` is replaced by `modules/` (ARCH-ADR-7). Moving its files into "
                "`modules/core/functionalities/`, with a `modules/core/introduction.md`, changes "
                "no requirement and is a patch release"
            )
            add("repository_layout#req-19", message)
        elif not modules:
            add("repository_layout#req-18", "the folder `modules/` is missing")


def _root(ctx: Context) -> None:
    repo, add = ctx.repo, ctx.report.add
    for name in sorted(repo.files):
        hidden = name.startswith(".")
        if "/" not in name and not hidden and name not in ROOT_FILES | ACCEPTED_FILES:
            add("repository_layout#req-8", f"`{name}` is not in the repository layout", name)
    # The legacy folder is accepted in a specification, and when the profile is not known.
    accepted = FOLDERS | ({"requirements"} if ctx.may_be_spec else set())
    for folder in sorted(repo.folders):
        if "/" not in folder and not folder.startswith(".") and folder not in accepted:
            add("repository_layout#req-13", f"`{folder}/` is not in the repository layout")


def _codeowners(ctx: Context) -> None:
    check = "repository_layout#req-6"
    if CODEOWNERS not in ctx.repo.files:
        ctx.report.add(check, ctx.repo.missing(CODEOWNERS), CODEOWNERS)
        return
    # The last pattern that matches a file decides its owners.
    owners: list[str] = []
    line = None
    matching = {"/metadata.yml", "metadata.yml", "*", "/*", "*.yml", "/*.yml", "**", "/**"}
    try:
        text = ctx.repo.read(CODEOWNERS)
    except UnicodeDecodeError:
        ctx.report.add(check, f"`{CODEOWNERS}` is not valid UTF-8", CODEOWNERS)
        return
    for number, content in enumerate(text.split("\n"), 1):
        words = content.partition("#")[0].split()
        if words and words[0] in matching:
            owners, line = [word.lower() for word in words[1:]], number
    if EDITORS not in owners:
        message = "`@GovStackWorkingGroup/editorial-committee` does not own `/metadata.yml`"
        ctx.report.add(check, message, CODEOWNERS, line)


def _workflow(ctx: Context) -> None:
    check, add = "repository_layout#req-7", ctx.report.add
    if WORKFLOW not in ctx.repo.files:
        add(check, ctx.repo.missing(WORKFLOW), WORKFLOW)
        return
    try:
        data = ctx.load_yaml(WORKFLOW, check)
    except YamlError:
        return
    data = data if isinstance(data, YMap) else YMap()
    jobs = data.get("jobs")
    calls = [
        str(job.get("uses", "")).lower()
        for job in (jobs.values() if isinstance(jobs, YMap) else ())
        if isinstance(job, YMap)
    ]
    if not any(call.startswith(REUSABLE) for call in calls):
        message = (
            "no job calls "
            "`GovStackWorkingGroup/publications-compiler/.github/workflows/compile.yml`"
        )
        add(check, message, WORKFLOW)
    events = data.get("on")
    names = [events] if isinstance(events, str) else events if events is not None else []
    if not isinstance(names, list | YMap) or "pull_request" not in names:
        add(check, "the workflow does not run on `pull_request`", WORKFLOW)
    release = events.get("release") if isinstance(events, YMap) else None
    types = release.get("types") if isinstance(release, YMap) else None
    if "published" not in (types if isinstance(types, YList) else [types]):
        message = "the workflow does not run on `release` with `types: [published]`"
        add(check, message, WORKFLOW)


def is_functionality(name: str) -> bool:
    return name.endswith(".md") and bool(
        re.match(r"(modules/(core|extensions/[^/]+)/functionalities|requirements)/", name)
    )


def _stem(name: str) -> tuple[str, str]:
    stem, dot, extension = posixpath.basename(name).partition(".")
    return stem, dot + extension


def _suggest(name: str, separator: str) -> str:
    stem, extension = _stem(name)
    stem = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", separator, stem)
    stem = re.sub(r"[^a-z0-9]+", separator, stem.lower()).strip(separator)
    return stem + extension.lower()


def _check_name(ctx: Context, check: str, name: str, line: int | None = None) -> None:
    kebab = check.endswith("req-20")
    pattern, separator, style = (KEBAB, "-", "kebab-case") if kebab else (SNAKE, "_", "snake_case")
    stem, extension = _stem(name)
    if pattern.fullmatch(stem) and extension == extension.lower():
        return
    message = f"the name of `{name}` is not `{style}`; rename it to `{_suggest(name, separator)}`"
    ctx.report.add(check, message, "toc.yml" if line else name, line)


def _functionality_names(ctx: Context) -> None:
    if ctx.profile != "spec":
        return
    for name in sorted(ctx.repo.files):
        if is_functionality(name):
            _check_name(ctx, "repository_layout#req-20", name)


def after_toc(ctx: Context) -> None:
    """The checks that need the files toc.yml lists (repository_layout#req-5, req-10)."""
    if ctx.toc is None:
        for check in ("req-5", "req-10"):
            ctx.report.skip(f"repository_layout#{check}", "`toc.yml` could not be read")
        return
    listed_in = {page.path.split("/")[0] for page in ctx.toc.pages}
    for body in ("modules", "requirements"):
        if {"chapters", body} <= listed_in:
            message = f"`toc.yml` lists files of both `chapters/` and `{body}/`; keep one"
            ctx.report.add("repository_layout#req-5", message, "toc.yml")
    for page in ctx.toc.pages:
        if page.kind != "folder" and not (ctx.may_be_spec and is_functionality(page.path)):
            _check_name(ctx, "repository_layout#req-10", page.path, page.line)
