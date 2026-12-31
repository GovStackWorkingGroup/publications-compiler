"""Stage: toc.yml and the ordered list of pages (toc_parser.md)."""

import posixpath

from .context import Context, Page, Toc
from .yamlio import YamlError, YList, YMap, empty

FILE = "toc.yml"
BODIES = ("chapters", "modules", "requirements")
YAML_PAGES = {"terminology.yml": "terminology", "references.yml": "references"}


def run(ctx: Context) -> None:
    if FILE not in ctx.repo.files:
        ctx.report.skip("toc", f"`{FILE}` is missing")
        return
    try:
        data = ctx.load_yaml(FILE, "toc_parser#req-1")
    except YamlError:
        return
    if not isinstance(data, YMap) or "toc" not in data:
        ctx.report.add("toc_parser#req-1", f"`{FILE}` has no `toc` key", FILE, 1)
        return
    sections = data["toc"]
    if not isinstance(sections, YMap):
        message = "`toc` is not a map of sections"
        ctx.report.add("toc_parser#req-1", message, FILE, data.line_of("toc"))
        return
    _Reader(ctx, sections).read()


class _Reader:
    def __init__(self, ctx: Context, sections: YMap):
        self.ctx = ctx
        self.sections = sections
        self.toc = Toc()
        self.seen: set[str] = set()

    def add(self, requirement: int, message: str, line: int | None) -> None:
        self.ctx.report.add(f"toc_parser#req-{requirement}", message, FILE, line)

    def read(self) -> None:
        sections, ctx = self.sections, self.ctx
        # The framework explains its modules in chapters. Without a type, any body is accepted.
        both = ctx.extension == "specification-framework"
        if both:
            bodies = ("chapters", "modules")
        elif ctx.is_spec:
            bodies = ("modules", "requirements")
        else:
            bodies = BODIES if ctx.extension is None else ("chapters",)
        order = ["introduction", *bodies, "resources"]
        for key in sections:
            if key not in order:
                allowed = ", ".join(f"`{name}`" for name in order)
                self.add(2, f"the section `{key}` is not one of {allowed}", sections.line_of(key))
        known = [key for key in sections if key in order]
        present = [key for key in known if key in bodies]
        if len(present) > 1 and not both:
            message = f"more than one body section: {', '.join(present)}"
            self.add(2, message, sections.line_of(present[1]))
        if known != sorted(known, key=order.index):
            message = "the sections are not in the order `introduction`, body, `resources`"
            self.add(2, message, sections.line)

        if empty(sections.get("introduction")):
            message = "`introduction` is missing or empty"
            self.add(17, message, sections.line_of("introduction"))
        for choice in [(name,) for name in bodies] if both else [bodies]:
            if all(empty(sections.get(name)) for name in choice):
                wanted = " or ".join(f"`{name}`" for name in choice)
                line = sections.line_of(next((name for name in choice if name in sections), ""))
                self.add(18, f"the body section, {wanted}, is missing or empty", line)
        # The pages of a body section that is not accepted are read too, so that they are not also
        # reported as files that are not listed.
        for key in (name for name in sections if name in {*order, *BODIES}):
            self.section(key, sections[key], sections.line_of(key))
        if "modules" in known and isinstance(sections["modules"], YList):
            self.modules(sections["modules"])
        self.ctx.toc = self.toc

    def section(self, key: str, entries: object, line: int) -> None:
        if empty(entries):
            return
        if not isinstance(entries, YList):
            self.add(16, f"`{key}` is not a list of pages", line)
            return
        titles: set[str] = set()
        for entry, at in zip(entries, entries.lines, strict=True):
            if isinstance(entry, YMap):
                if key in ("chapters", "modules"):
                    self.subsection(key, entry, at, titles)
                else:
                    self.add(7, f"`{key}` cannot have subsections", at)
            elif key == "modules":
                self.add(28, f"`{entry}` is not a module; list it under one", at)
            else:
                self.page(key, key, entry, at)

    def subsection(self, key: str, entry: YMap, line: int, titles: set[str]) -> None:
        if len(entry) != 1:
            message = "a subsection has one key, its title; this one has " + str(len(entry))
            self.add(9, message, line)
            return
        ((title, pages),) = entry.items()
        if empty(title):
            self.add(9, "a subsection has an empty title", line)
        elif key == "chapters" and title in titles:
            self.add(10, f"two subsections have the title `{title}`", line)
        titles.add(title)
        if not isinstance(pages, YList) or not pages:
            self.add(9, f"the subsection `{title}` has no list of pages", line)
            return
        folder = key if key == "chapters" else f"modules/{title}"
        if key == "modules" and not self.is_module(title):
            message = f"`{title}` is not `core` or `extensions/<id>` for a folder in `modules/`"
            self.add(29, message, line)
            return
        for page, at in zip(pages, pages.lines, strict=True):
            if isinstance(page, YMap | YList):
                message = f"`{title}` holds another subsection; they are one level deep"
                self.add(8, message, at)
            else:
                self.page(key, folder, page, at)

    def is_module(self, title: object) -> bool:
        if title == "core":
            return True
        return (
            isinstance(title, str)
            and title.count("/") == 1
            and title.startswith("extensions/")
            and ".." not in title
            and f"modules/{title}" in self.ctx.repo.folders
        )

    def page(self, key: str, folder: str, entry: object, line: int) -> None:
        if not isinstance(entry, str) or not entry.strip():
            self.add(16, "an entry is not the path of a page", line)
            return
        if entry.startswith(("/", "~")) or "\\" in entry or ".." in entry.split("/"):
            self.add(21, f"`{entry}` is an absolute path or contains `..`", line)
            return
        repo = self.ctx.repo
        path = posixpath.normpath(f"{folder}/{entry}")
        if entry.endswith("/"):
            if key != "resources":
                self.add(13, f"the folder `{entry}` is listed outside `resources`", line)
                return
            if path not in repo.folders:
                self.add(13, f"the folder `{path}/` does not exist", line)
                return
            kind = "folder"
        elif entry.endswith((".yml", ".yaml")):
            kind = YAML_PAGES.get(entry) if key == "introduction" else None
            if kind is None:
                message = (
                    f"`{entry}` cannot be a page: only `terminology.yml` and `references.yml` "
                    "under `introduction` can"
                )
                self.add(15, message, line)
                return
        elif entry.endswith(".md"):
            kind = "markdown"
        else:
            self.add(16, f"`{entry}` does not end with `.md`, `.yml`, `.yaml` or `/`", line)
            return
        if path in self.seen:
            self.add(20, f"`{path}` is listed twice", line)
            return
        self.seen.add(path)
        if kind != "folder" and path not in repo.files:
            self.add(3, repo.missing(path), line)
            return
        self.toc.pages.append(Page(path, kind, line))

    def modules(self, entries: YList) -> None:
        repo = self.ctx.repo
        keys: list[tuple[object, int, object]] = [
            (*next(iter(entry.items()))[:1], line, next(iter(entry.values())))
            for entry, line in zip(entries, entries.lines, strict=True)
            if isinstance(entry, YMap) and len(entry) == 1
        ]
        names = [key for key, _, _ in keys]
        if keys and names[0] != "core":
            self.add(31, f"the first module is `{names[0]}`, not `core`", keys[0][1])
        listed: set[object] = set()
        for key, line, pages in keys:
            if key in listed:
                self.add(33, f"the module `{key}` is listed more than once", line)
            listed.add(key)
            introduction = f"modules/{key}/introduction.md"
            if self.is_module(key) and introduction in repo.files:
                entries_of = list(pages) if isinstance(pages, YList) else []
                if not entries_of or entries_of[0] != "introduction.md":
                    message = f"`introduction.md` is not the first page of the module `{key}`"
                    self.add(32, message, line)
        folders = {"core"} if "modules/core" in repo.folders else set()
        folders |= {
            f"extensions/{name.split('/')[2]}"
            for name in repo.folders
            if name.startswith("modules/extensions/")
        }
        for folder in sorted(folders - listed):
            message = f"the module `modules/{folder}/` is not listed"
            self.add(33, message, self.sections.line_of("modules"))


def unlisted(ctx: Context) -> None:
    """toc_parser#req-5, once the pages stage knows which files are included."""
    if ctx.toc is None:
        return
    listed, folders = ctx.toc.listed | ctx.included, ctx.toc.folders
    for section in ("introduction", *BODIES, "resources"):
        for name in ctx.repo.under(section):
            if name in listed or posixpath.basename(name) == ".keep":
                continue
            if not any(name.startswith(folder + "/") for folder in folders):
                message = f"`{name}` is not listed in `{FILE}`, so it is not rendered"
                ctx.report.add("toc_parser#req-5", message, name)
