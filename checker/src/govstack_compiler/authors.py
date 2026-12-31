"""Stage: authors.yml (authors_compiler.md, *Parsing*)."""

import re
import unicodedata

from .context import Context
from .metadata import is_https
from .yamlio import YamlError, YList, YMap, empty

FILE = "authors.yml"
ROLES = ("Author", "Editor", "Contributor", "Reviewer")
PERSON = re.compile(r"govstack:person:([a-z0-9]([a-z0-9-]*[a-z0-9])?)")
# Letters that Unicode does not decompose into a base letter and an accent.
LETTERS = str.maketrans(
    {"ß": "ss", "ø": "o", "ł": "l", "đ": "d", "ð": "d", "þ": "th", "æ": "ae", "œ": "oe", "ı": "i"}
)


def person_id(name: str) -> str | None:
    """The identifier of a name (*Person identifiers*), or None for a name not in Latin letters."""
    text = unicodedata.normalize("NFKD", name.lower().translate(LETTERS))
    text = "".join(c for c in text if not unicodedata.combining(c))
    if any(c.isalpha() and not c.isascii() for c in text):
        return None
    text = re.sub(r"['’`.]", "", text)
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-") or None


def run(ctx: Context) -> None:
    add = ctx.report.add
    if FILE not in ctx.repo.files:
        ctx.report.skip("authors", f"`{FILE}` is missing")
        return
    try:
        data = ctx.load_yaml(FILE, "authors_compiler#req-1")
    except YamlError:
        return
    authors = data.get("authors") if isinstance(data, YMap) else None
    if not isinstance(authors, YList) or not authors:
        message = "`authors` is missing, or is not a list with at least one entry"
        add("authors_compiler#req-1", message, FILE, 1)
        return
    seen: dict[str, object] = {}
    for entry, line in zip(authors, authors.lines, strict=True):
        if not isinstance(entry, YMap):
            add("authors_compiler#req-1", "an author is not a map", FILE, line)
            continue
        _author(ctx, entry, line, seen)


def _author(ctx: Context, entry: YMap, line: int, seen: dict[str, object]) -> None:
    add = ctx.report.add
    name, roles, urn, url = (entry.get(key) for key in ("name", "roles", "urn", "url"))
    who = f"`{name}`" if not empty(name) else "an author"
    for key in ("name", "roles", "urn"):
        if empty(entry.get(key)):
            add("authors_compiler#req-2", f"{who} has no `{key}`", FILE, entry.line_of(key))
    if not empty(roles):
        values = roles if isinstance(roles, YList) else []
        wrong = [str(role) for role in values if role not in ROLES]
        if not values or wrong:
            found = ", ".join(wrong) or roles
            message = f"{who} has the roles `{found}`; use a list of {', '.join(ROLES)}"
            add("authors_compiler#req-18", message, FILE, entry.line_of("roles"))
    if not empty(urn):
        at = entry.line_of("urn")
        match = PERSON.fullmatch(urn) if isinstance(urn, str) else None
        if not match:
            message = (
                f"the `urn` of {who} is `{urn}`, not `govstack:person:<id>` in lowercase "
                "letters, digits and hyphens"
            )
            add("authors_compiler#req-4", message, FILE, at)
        else:
            if urn in seen:
                message = f"`{seen[urn]}` and {who} have the same `urn`, `{urn}`"
                add("authors_compiler#req-5", message, FILE, at)
            seen.setdefault(urn, name)
            expected = person_id(name) if isinstance(name, str) else None
            if expected and not re.fullmatch(re.escape(expected) + r"(-[2-9]\d*|-1\d+)?", match[1]):
                message = f"the `urn` of {who} is `{urn}`; the name gives `{expected}`"
                add("authors_compiler#req-6", message, FILE, at)
    if not empty(url) and not is_https(url):
        message = f"the `url` of {who} is `{url}`, not an absolute https URL"
        add("authors_compiler#req-7", message, FILE, entry.line_of("url"))
    for key in entry:
        if key not in ("name", "roles", "urn", "url"):
            message = f"unknown key `{key}` for {who}"
            add("authors_compiler#req-8", message, FILE, entry.line_of(key))
