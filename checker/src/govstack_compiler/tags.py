"""The `{% … %}` tags of a page (tag_parser.md)."""

import re
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from textwrap import dedent

from . import markdown
from .markdown import Line

_TAG = re.compile(r"[ \t]*\{%[ \t]*([a-z0-9-]+)((?:[ \t]+[^\n]*?)?)[ \t]*%\}[ \t]*")
_ATTRIBUTE = re.compile(r'[ \t]+([A-Za-z][\w-]*)="((?:[^"\\]|\\["\\])*)"')
_PATH = re.compile(r'[ \t]+"((?:[^"\\]|\\["\\])*)"')

REQUIRED, OPTIONAL, NONE = "required", "optional", "none"


@dataclass(frozen=True)
class Kind:
    body: str
    required: tuple[str, ...] = ()
    optional: tuple[str, ...] = ()


KINDS = {
    "hint": Kind(REQUIRED, optional=("style",)),
    "tabs": Kind(REQUIRED),
    "tab": Kind(REQUIRED, ("title",)),
    "stepper": Kind(REQUIRED),
    "step": Kind(REQUIRED),
    "code": Kind(REQUIRED, optional=("title", "lineNumbers", "overflow")),
    "content-ref": Kind(OPTIONAL, ("url",)),
    "file": Kind(OPTIONAL, ("src",)),
    "embed": Kind(OPTIONAL, ("url",)),
    "openapi": Kind(OPTIONAL, optional=("src", "operation", "path", "method")),
    "include": Kind(NONE, ("src",)),
    "raw": Kind(REQUIRED),
}
_OPENAPI = "use `openapi` with `src` and `operation`"
UNSUPPORTED = {
    "openapi-operation": _OPENAPI,
    "swagger": _OPENAPI,
    "swagger-description": _OPENAPI,
    "swagger-parameter": _OPENAPI,
    "swagger-response": _OPENAPI,
    "columns": "its content is kept",
    "column": "its content is kept",
    "updates": "a changelog belongs in the release notes",
    "update": "a changelog belongs in the release notes",
}
STYLES = ("info", "success", "warning", "danger")

Add = Callable[[str, str, int], None]  # check, message, index of the line


@dataclass
class Tag:
    name: str
    attributes: list[tuple[str, str]]
    index: int
    end: int | None = None
    children: list["Tag"] = field(default_factory=list)
    parents: tuple["Tag", ...] = ()

    def get(self, key: str) -> str | None:
        return next((value for name, value in self.attributes if name == key), None)

    def walk(self) -> Iterator["Tag"]:
        for child in self.children:
            yield child
            yield from child.walk()


def _unescape(value: str) -> str:
    return re.sub(r'\\(["\\])', r"\1", value)


def _read(text: str, index: int) -> Tag | None:
    match = _TAG.fullmatch(text)
    if not match:
        return None
    name, rest = match[1], match[2]
    if name == "include" and (path := _PATH.fullmatch(rest)):
        return Tag(name, [("src", _unescape(path[1]))], index)
    attributes = [(m[1], _unescape(m[2])) for m in _ATTRIBUTE.finditer(rest)]
    if _ATTRIBUTE.sub("", rest).strip():
        return None
    return Tag(name, attributes, index)


def find(lines: list[Line]) -> list[Tag]:
    """Every tag line, in order. Between `raw` and `endraw`, nothing is a tag."""
    if not any("{%" in line.text for line in lines):
        return []
    opaque = markdown.opaque_lines("\n".join(line.text for line in lines))
    tags, raw = [], False
    for index, line in enumerate(lines):
        if index in opaque or "{%" not in line.text:
            continue
        tag = _read(line.text, index)
        if tag is None or (raw and tag.name != "endraw"):
            continue
        raw = tag.name == "raw"
        tags.append(tag)
    return tags


def _has_body(tags: list[Tag], position: int) -> bool:
    """Whether an optional body follows: its end tag comes before the block it is in ends, and
    before another tag of the same name (tag_parser#req-3)."""
    name, opened = tags[position].name, []
    for tag in tags[position + 1 :]:
        if tag.name == name:
            return False
        if tag.name == "end" + name:
            return True
        if tag.name.startswith("end"):
            if tag.name[3:] not in opened:
                return False
            opened.remove(tag.name[3:])
        elif tag.name in KINDS and KINDS[tag.name].body == REQUIRED:
            opened.append(tag.name)
    return False


def tree(tags: list[Tag], add: Add) -> Tag:
    """Pair the tags (tag_parser#req-3, req-4, req-8, req-9). The result is a root that holds
    them."""
    root = Tag("", [], -1)
    stack, unknown = [root], set()
    for position, tag in enumerate(tags):
        name = tag.name
        if name in UNSUPPORTED:
            message = f"the tag `{name}` is not supported: {UNSUPPORTED[name]}"
            add("tag_parser#req-9", message, tag.index)
        elif name in KINDS:
            tag.parents = tuple(stack[1:])
            stack[-1].children.append(tag)
            body = KINDS[name].body
            if body == REQUIRED or (body == OPTIONAL and _has_body(tags, position)):
                stack.append(tag)
        elif name.startswith("end") and (name[3:] in KINDS or name[3:] in unknown | {*UNSUPPORTED}):
            if name[3:] not in KINDS:
                continue
            open_names = [open_tag.name for open_tag in stack]
            if name[3:] not in open_names:
                add("tag_parser#req-4", f"`{name}` closes no open tag", tag.index)
                continue
            while (closed := stack.pop()).name != name[3:]:
                message = f"the tag `{closed.name}` is not closed before `{name}`"
                add("tag_parser#req-4", message, closed.index)
            closed.end = tag.index
        else:
            unknown.add(name)
            message = f"unknown tag `{name}`; it is shown as text"
            add("tag_parser#req-8", message, tag.index)
    for tag in stack[1:]:
        add("tag_parser#req-4", f"the tag `{tag.name}` is not closed", tag.index)
    return root


def check(root: Tag, lines: list[Line], add: Add) -> None:
    """The rules of each tag, except those on links and files, which the pages stage checks."""
    for tag in root.walk():
        _attributes(tag, add)
        parent = tag.parents[-1].name if tag.parents else ""
        if tag.name == "hint":
            style = tag.get("style")
            if style is not None and style not in STYLES:
                message = f"`style` is `{style}`, not one of {', '.join(STYLES)}; `info` is used"
                add("tag_parser#req-13", message, tag.index)
            if any(outer.name == "hint" for outer in tag.parents):
                add("tag_parser#req-14", "a hint is inside another hint", tag.index)
        elif tag.name == "tabs":
            _container(tag, "tab", lines, add, "tag_parser#req-15", "tag_parser#req-16")
            titles: set[str] = set()
            for tab in tag.children:
                title = tab.get("title")
                if title in titles:
                    message = f"two tabs have the title `{title}`"
                    add("tag_parser#req-17", message, tab.index)
                titles |= {title} if title else set()
        elif tag.name == "stepper":
            _container(tag, "step", lines, add, "tag_parser#req-18", "tag_parser#req-19")
        elif tag.name == "tab" and parent != "tabs":
            add("tag_parser#req-16", "a `tab` is outside `tabs`", tag.index)
        elif tag.name == "step" and parent != "stepper":
            add("tag_parser#req-19", "a `step` is outside `stepper`", tag.index)
        elif tag.name == "code":
            _code(tag, lines, add)


def _attributes(tag: Tag, add: Add) -> None:
    kind, seen = KINDS[tag.name], set()
    for name in kind.required:
        if not tag.get(name):
            add("tag_parser#req-6", f"the tag `{tag.name}` has no `{name}`", tag.index)
    for name, _ in tag.attributes:
        if name not in kind.required + kind.optional:
            message = f"the tag `{tag.name}` has no attribute `{name}`; it is ignored"
            add("tag_parser#req-7", message, tag.index)
        elif name in seen:
            message = f"the attribute `{name}` is written twice; the first is used"
            add("tag_parser#req-7", message, tag.index)
        seen.add(name)


def _container(
    tag: Tag, item: str, lines: list[Line], add: Add, only_items: str, no_items: str
) -> None:
    if tag.end is None:
        return
    items = [child for child in tag.children if child.name == item]
    if not items:
        add(no_items, f"`{tag.name}` has no `{item}`", tag.index)
        return
    covered = {
        index
        for child in items
        for index in range(child.index, (child.index if child.end is None else child.end) + 1)
    }
    for index in range(tag.index + 1, tag.end):
        if index not in covered and lines[index].text.strip():
            add(only_items, f"`{tag.name}` holds something other than a `{item}`", index)
            return


def body(tag: Tag, lines: list[Line]) -> str:
    if tag.end is None:
        return ""
    return dedent("\n".join(line.text for line in lines[tag.index + 1 : tag.end]))


def _code(tag: Tag, lines: list[Line], add: Add) -> None:
    for name, values in (("lineNumbers", ("true", "false")), ("overflow", ("wrap", "scroll"))):
        value = tag.get(name)
        if value is not None and value not in values:
            message = f"`{name}` is `{value}`, not `{values[0]}` or `{values[1]}`"
            add("tag_parser#req-21/value", message, tag.index)
    if tag.end is not None:
        tokens = markdown.parse(body(tag, lines))
        if [token.type for token in tokens] != ["fence"]:
            message = "`code` does not hold exactly one fenced code block"
            add("tag_parser#req-21", message, tag.index)
