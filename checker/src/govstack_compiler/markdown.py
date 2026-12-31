"""Markdown as the compiler reads it: CommonMark with tables (page_parser#req-5).

Task lists need no rule of their own: without one they are lists, with the same links.
"""

import re
from collections.abc import Iterator
from dataclasses import dataclass

from markdown_it import MarkdownIt
from markdown_it.token import Token

_parser = MarkdownIt("commonmark").enable("table")
_OPAQUE = {"fence", "code_block", "html_block"}
_HTML_LINK = re.compile(r"""<(a|img)\b[^>]*?\s(?:href|src)\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.I)
_COMMENT = re.compile(r"<!--.*?-->", re.S)


@dataclass(frozen=True)
class Line:
    """A line of a page, with the file and line it comes from (tag_parser#req-28)."""

    text: str
    file: str
    number: int


@dataclass(frozen=True)
class Link:
    target: str
    index: int  # of the line in the page
    image: bool


def parse(text: str) -> list[Token]:
    return _parser.parse(text)


def opaque_lines(text: str) -> set[int]:
    """The lines of code and HTML blocks, where tags are not read (tag_parser#req-2)."""
    return {
        index
        for token in parse(text)
        if token.type in _OPAQUE and token.map
        for index in range(*token.map)
    }


def inline(tokens: list[Token]) -> Iterator[tuple[Token, int]]:
    """Every inline token with the line it is on."""
    start = 0
    for token in tokens:
        if token.map:
            start = token.map[0]
        if token.type == "html_block":
            yield token, start
        line = start
        for child in token.children or ():
            yield child, line
            if child.type in ("softbreak", "hardbreak"):
                line += 1


def links(tokens: list[Token]) -> Iterator[Link]:
    for token, line in inline(tokens):
        if token.type == "link_open":
            yield Link(str(token.attrs.get("href", "")), line, False)
        elif token.type == "image":
            yield Link(str(token.attrs.get("src", "")), line, True)
        elif token.type in ("html_block", "html_inline"):
            html = _COMMENT.sub(lambda match: "\n" * match[0].count("\n"), token.content)
            for match in _HTML_LINK.finditer(html):
                target = match[2] if match[2] is not None else match[3]
                at = line + html.count("\n", 0, match.start())
                yield Link(target, at, match[1].lower() == "img")


def heading(tokens: list[Token]) -> str | None:
    """The text of the first level-1 heading."""
    for token, following in zip(tokens, tokens[1:], strict=False):
        if token.type == "heading_open" and token.tag == "h1" and following.content.strip():
            return following.content.strip()
    return None
