"""Stage: every page toc.yml lists (page_parser.md, tag_parser.md, profiles.md)."""

import posixpath
import re
from urllib.parse import unquote

from . import markdown, tags
from .context import Context, Page
from .layout import is_functionality
from .markdown import Line
from .yamlio import YamlError, YList, YMap, empty, load

COMMON_KEYS = {"title", "status", "authors", "references"}
# The keys requirements_parser.md reads, or warns about itself, in milestone 2.
FUNCTIONALITY_KEYS = COMMON_KEYS | {
    *("description", "realises", "conformance", "extension", "requirements"),
    *("cardinality", "option_of", "applies_when", "applies_when_all"),
}
EXTENSION_KEYS = COMMON_KEYS | {
    *("id", "description", "requires", "role", "reference_architecture"),
}
OBLIGATION = re.compile(r"\b(SHALL NOT|SHALL|MUST|REQUIRED)\b")
SCHEME = re.compile(r"[A-Za-z][A-Za-z0-9+.-]*:")


def run(ctx: Context) -> None:
    if ctx.toc is None:
        ctx.report.skip("pages", "`toc.yml` could not be read")
        return
    for page in ctx.toc.pages:
        if page.kind == "markdown":
            _MarkdownPage(ctx, page).check()
        elif page.kind == "references":
            _references(ctx, page)
        elif page.kind == "terminology":
            ctx.report.skip("terminology", "term entries are not checked in this version")


def split(text: str) -> tuple[str | None, str, int]:
    """Front matter, body, and the line the body starts at. Raises ValueError if the front matter
    is not closed."""
    lines = text.split("\n")
    if lines[0].rstrip() != "---":
        return None, text, 1
    for index, line in enumerate(lines[1:], 1):
        if line.rstrip() == "---":
            return "\n".join(lines[1:index]), "\n".join(lines[index + 1 :]), index + 2
    raise ValueError("the front matter is not closed with `---`")


def _references(ctx: Context, page: Page) -> None:
    check = "page_parser#req-15"
    try:
        data = ctx.load_yaml(page.path, check)
    except YamlError:
        return
    if data is None:
        return
    if not isinstance(data, YMap):
        message = f"`{page.path}` is not a map from group names to lists of references"
        ctx.report.add(check, message, page.path, 1)
        return
    for group, items in data.items():
        line = data.line_of(group)
        if empty(items):
            ctx.report.add(f"{check}/empty", f"the group `{group}` is empty", page.path, line)
        elif not isinstance(items, YList) or not all(isinstance(item, str) for item in items):
            message = f"the group `{group}` is not a list of texts"
            ctx.report.add(check, message, page.path, line)


class _MarkdownPage:
    def __init__(self, ctx: Context, page: Page):
        self.ctx = ctx
        self.path = page.path
        self.lines: list[Line] = []
        self.front_matter_read = True

    def add(self, check: str, message: str, index: int) -> None:
        line = self.lines[min(index, len(self.lines) - 1)]
        self.ctx.report.add(check, message, line.file, line.number)

    def check(self) -> None:
        ctx = self.ctx
        try:
            text = ctx.repo.read(self.path)
        except UnicodeDecodeError:
            ctx.report.add("page_parser#req-1", f"`{self.path}` is not valid UTF-8", self.path)
            return
        front, body, first = None, text, 1
        try:
            front, body, first = split(text)
        except ValueError as error:
            ctx.report.add("page_parser#req-2", str(error), self.path, 1)
            self.front_matter_read = False
        front_matter = self.front_matter(front)
        source = [Line(t, self.path, n) for n, t in enumerate(body.split("\n"), first)]
        self.lines = source
        self.lines = self.expand(source, (self.path,)) or source

        found = tags.find(self.lines)
        root = tags.tree(found, self.add)
        tags.check(root, self.lines, self.add)
        # A tag separates the blocks around it, and is not text itself.
        tag_lines = {tag.index for tag in found}
        text = "\n".join("" if i in tag_lines else x.text for i, x in enumerate(self.lines))
        tokens = markdown.parse(text)

        self.stray_tags(tokens, root)
        self.title(front_matter, tokens)
        for link in markdown.links(tokens):
            self.link(link.target, link.index, link.image)
        for tag in root.walk():
            self.tag_links(tag)
        if ctx.extension == "ra":
            self.obligations(tokens)

    # Front matter and title

    def front_matter(self, text: str | None) -> YMap:
        check, ctx = "page_parser#req-2", self.ctx
        try:
            data = load(text, 2) if text else None
        except YamlError as error:
            message = f"the front matter is not valid YAML: {error}"
            ctx.report.add(check, message, self.path, error.line)
            self.front_matter_read = False
            return YMap()
        if data is None:
            return YMap()
        if not isinstance(data, YMap):
            ctx.report.add(check, "the front matter is not a map", self.path, 2)
            return YMap()
        for key in data:
            line = data.line_of(key)
            if key == "requirements" and ctx.extension in ("guides", "ra"):
                check = "profiles#req-9" if ctx.extension == "guides" else "profiles#req-10"
                message = "the page has `requirements`; only a specification states them"
                ctx.report.add(check, message, self.path, line)
            elif key not in self.accepted_keys():
                message = f"unknown front matter key `{key}`"
                ctx.report.add("page_parser#req-4", message, self.path, line)
        return data

    def accepted_keys(self) -> set[str]:
        if self.ctx.may_be_spec:
            if is_functionality(self.path):
                return FUNCTIONALITY_KEYS
            if re.fullmatch(r"modules/extensions/[^/]+/introduction\.md", self.path):
                return EXTENSION_KEYS
            if self.path == "modules/core/introduction.md":
                return COMMON_KEYS | {"description"}
        return COMMON_KEYS

    def title(self, front_matter: YMap, tokens: list) -> None:
        if not self.front_matter_read:
            return  # the title may be in the part that could not be read
        if empty(front_matter.get("title")) and markdown.heading(tokens) is None:
            message = "the page has no `title` and no level-1 heading; its file name is used"
            self.ctx.report.add("page_parser#req-3", message, self.path, 1)

    def title_of(self, path: str) -> str | None:
        try:
            front, body, _ = split(self.ctx.repo.read(path))
            data = load(front) if front else None
        except (UnicodeDecodeError, ValueError, YamlError):
            return None
        title = data.get("title") if isinstance(data, YMap) else None
        return str(title) if not empty(title) else markdown.heading(markdown.parse(body))

    # Tags

    def expand(self, lines: list[Line], stack: tuple[str, ...]) -> list[Line]:
        """Replace every `include` with the text of its file (tag_parser#req-28, req-29)."""
        report, result, done = self.ctx.report, [], 0
        for tag in tags.find(lines):
            target = tag.get("src")
            if tag.name != "include" or not target:
                continue
            line = lines[tag.index]
            path = self.resolve(target, line)
            if path is None:
                continue
            problem = None
            if not path.endswith(".md"):
                problem = "tag_parser#req-28", f"`{path}` is not a Markdown file"
            elif path in stack:
                problem = "tag_parser#req-29", f"`{path}` includes itself"
            if problem:
                report.add(*problem, line.file, line.number)
                continue
            try:
                _, body, first = split(self.ctx.repo.read(path))
            except (UnicodeDecodeError, ValueError) as error:
                message = f"`{path}` cannot be read: {error}"
                report.add("tag_parser#req-28", message, line.file, line.number)
                continue
            self.ctx.included.add(path)
            if path in self.ctx.toc.listed:
                message = f"`{path}` is also listed in `toc.yml`, so its text appears twice"
                report.add("tag_parser#req-29/listed", message, line.file, line.number)
            included = [Line(t, path, n) for n, t in enumerate(body.split("\n"), first)]
            result += lines[done : tag.index] + self.expand(included, (*stack, path))
            done = tag.index + 1
        return result + lines[done:]

    def stray_tags(self, tokens: list, root: tags.Tag) -> None:
        raw = [
            range(tag.index, tag.end + 1)
            for tag in root.walk()
            if tag.name == "raw" and tag.end is not None
        ]
        for token, index in markdown.inline(tokens):
            if token.type == "text" and "{%" in token.content:
                if any(index in lines for lines in raw):
                    continue
                message = (
                    '`{%` is not a tag here: a tag is alone on its line, with `key="value"` '
                    "attributes. Use `raw` if the text is meant literally"
                )
                self.add("tag_parser#req-10", message, index)

    def tag_links(self, tag: tags.Tag) -> None:
        if tag.name == "content-ref" and (url := tag.get("url")):
            path = self.link(url, tag.index, image=False)
            title = self.title_of(path) if path and path.endswith(".md") else None
            if title is None and not self.link_text(tags.body(tag, self.lines)):
                message = f"the card for `{url}` has no title: put a link with a text in its body"
                self.add("tag_parser#req-23", message, tag.index)
        elif tag.name == "file" and (src := tag.get("src")):
            self.link(src, tag.index, image=True)
        elif tag.name == "embed" and (url := tag.get("url")):
            if not re.fullmatch(r"https://[^\s/]+\S*", url):
                message = f"`url` is `{url}`, not an absolute https URL"
                self.add("tag_parser#req-25", message, tag.index)
        elif tag.name == "openapi":
            reason = "operations of `openapi` tags are not checked in this version"
            self.ctx.report.skip("tag_parser#req-26", reason)

    @staticmethod
    def link_text(body: str) -> bool:
        inside = False
        for token, _ in markdown.inline(markdown.parse(body)):
            if token.type == "link_open":
                inside = True
            elif token.type == "link_close":
                inside = False
            elif inside and token.content.strip():
                return True
        return False

    # Links

    def resolve(self, target: str, line: Line) -> str | None:
        """The path of a local target from the root, or None after reporting why it has none."""
        report = self.ctx.report
        path = unquote(re.split(r"[?#]", target, maxsplit=1)[0])
        base = "" if path.startswith("/") else posixpath.dirname(self.path)
        path = posixpath.normpath(posixpath.join(base, path.lstrip("/") if not base else path))
        if path == ".." or path.startswith("../"):
            message = f"`{target}` points outside the repository"
            report.add("page_parser#req-11", message, line.file, line.number)
            return None
        repo = self.ctx.repo
        if path != "." and path not in repo.files and path not in repo.folders:
            message = f"`{target}` points to a missing file: {repo.missing(path)}"
            report.add("page_parser#req-7", message, line.file, line.number)
            return None
        return path

    def link(self, target: str, index: int, image: bool) -> str | None:
        """Check a link or an image, and return the path of the file it points to."""
        target = target.strip()
        if target.startswith("govstack:"):
            reason = "links to other publications need the GovStack Index"
            self.ctx.report.skip("page_parser#req-12", reason)
            return None
        if not target or target.startswith(("#", "?", "//")) or SCHEME.match(target):
            return None
        line = self.lines[min(index, len(self.lines) - 1)]
        gitbook = ".gitbook" in target.split("/")
        if gitbook:
            message = f"`{target}` is under `.gitbook/`; move the file to `assets/`"
            self.add("page_parser#req-20", message, index)
        path = self.resolve(target, line)
        if path is None or gitbook:
            return path
        if path.startswith("assets/"):
            if not target.startswith("/"):
                message = f"`{target}` is relative to the page; write `/{path}`"
                self.add("page_parser#req-17", message, index)
        elif image:
            self.add("page_parser#req-9", f"`{target}` is not under `assets/`", index)
        elif path.endswith(".md") and path != self.path and path not in self.ctx.toc.listed:
            message = f"`{target}` is not listed in `toc.yml`, so the link will break"
            self.add("page_parser#req-8", message, index)
        return path

    # Profiles

    def obligations(self, tokens: list) -> None:
        for token, index in markdown.inline(tokens):
            if token.type == "text" and (match := OBLIGATION.search(token.content)):
                message = f"`{match[1]}` states a requirement; a reference architecture has none"
                self.add("profiles#req-11", message, index)
