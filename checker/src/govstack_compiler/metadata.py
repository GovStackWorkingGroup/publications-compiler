"""Stage: metadata.yml and the version being compiled (metadata_parser.md, profiles.md)."""

import re
from datetime import date
from urllib.parse import urlsplit

from .context import Context
from .namespaces import namespace_of, publication_path, replacement_of, type_of
from .yamlio import YamlError, YList, YMap, empty

FILE = "metadata.yml"
REQUIRED = ("name", "abstract", "repository", "urn", "owner_group", "versions")
VERSION_KEYS = {"version", "release_date", "short_description", "latest"}
VERSION = re.compile(r"\d+\.\d+(\.\d+)?(-[0-9A-Za-z][0-9A-Za-z.-]*)?")
URN = re.compile(r"govstack:[a-z0-9-]+(:[a-z0-9-]+){0,2}")
OWNER = re.compile(r"govstack:(wg|team):[a-z0-9-]+")


def is_https(value: object) -> bool:
    if not isinstance(value, str) or re.search(r"\s", value):
        return False
    try:
        parts = urlsplit(value)
    except ValueError:
        return False
    return parts.scheme == "https" and bool(parts.hostname)


def read(ctx: Context) -> None:
    """Load the file and choose the rules. The layout stage, which reports first, needs both."""
    if FILE not in ctx.repo.files:
        return  # repository_layout#req-1 reports it
    try:
        data = ctx.load_yaml(FILE, "metadata_parser#req-1")
    except YamlError:
        return
    if not isinstance(data, YMap):
        ctx.report.add("metadata_parser#req-1", f"`{FILE}` is not a map", FILE, 1)
        return
    ctx.metadata = data
    urn = data.get("urn")
    if isinstance(urn, str) and URN.fullmatch(urn) and not replacement_of(urn):
        ctx.urn = urn
        ctx.choose(*type_of(urn))


def run(ctx: Context) -> None:
    data = ctx.metadata
    if data is None:
        ctx.report.skip("metadata", f"`{FILE}` could not be read")
        return
    _fields(ctx, data)
    _urn(ctx, data)
    _url(ctx, data)
    versions = _versions(ctx, data)
    _publication(ctx, data, versions)


def _fields(ctx: Context, data: YMap) -> None:
    add = ctx.report.add
    for key in REQUIRED:
        if empty(data.get(key)):
            add("metadata_parser#req-2", f"`{key}` is missing or empty", FILE, data.line_of(key))
    for key in data:
        if key in REQUIRED or key == "url":
            continue
        line = data.line_of(key)
        if key == "capabilities":
            if not ctx.may_be_spec:
                message = "`capabilities` belongs in a specification only"
                add("metadata_parser#req-31", message, FILE, line)
        elif key == "extensions" and ctx.may_be_spec:
            continue  # reported by modules_parser#req-16, in milestone 2
        else:
            add("metadata_parser#req-3", f"unknown key `{key}`", FILE, line)

    owner = data.get("owner_group")
    if not empty(owner) and not (isinstance(owner, str) and OWNER.fullmatch(owner)):
        message = f"`owner_group` is `{owner}`, not `govstack:wg:<id>` or `govstack:team:<id>`"
        add("metadata_parser#req-10", message, FILE, data.line_of("owner_group"))

    repository = data.get("repository")
    if empty(repository):
        return
    line = data.line_of("repository")
    if not is_https(repository):
        message = f"`repository` is `{repository}`, not an absolute https URL"
        add("metadata_parser#req-5", message, FILE, line)
    elif ctx.repository_name:
        expected = f"https://github.com/{ctx.repository_name}"
        if repository.rstrip("/").removesuffix(".git").lower() != expected.lower():
            message = f"`repository` is `{repository}`, but this repository is `{expected}`"
            add("metadata_parser#req-6", message, FILE, line)


def _urn(ctx: Context, data: YMap) -> None:
    urn, line, add = data.get("urn"), data.line_of("urn"), ctx.report.add
    if empty(urn):
        return
    if not isinstance(urn, str) or not urn.startswith("govstack:"):
        add("metadata_parser#req-7", f"`urn` is `{urn}`, not `govstack:<class>…`", FILE, line)
        return
    replacement = replacement_of(urn)
    if replacement:
        message = f"`{urn}` is in a retired namespace, replaced by {replacement}"
        add("metadata_parser#req-8", message, FILE, line)
    elif not URN.fullmatch(urn):
        message = (
            f"`urn` is `{urn}`, not `govstack:<class>[:<node>]:<name>` or `govstack:<class>`, "
            "in lowercase letters, digits and hyphens"
        )
        if "<" in urn:
            message += "; replace the placeholder of the template"
        add("metadata_parser#req-7", message, FILE, line)
    elif ctx.extension is None:
        add(
            "profiles#req-2",
            f"the Specification Framework has no extension for `{urn}`",
            FILE,
            line,
        )
    elif publication_path(urn) is None:
        # A shared terminology has a namespace, but *GovStack Namespaces* gives it no path yet.
        check = "metadata_parser#req-33"
        message = f"`{urn}` has no publication path in *GovStack Namespaces*"
        if not urn.startswith("govstack:terminology:"):
            check = "metadata_parser#req-9"
            message = f"`{urn}` is not in a publication namespace of *GovStack Namespaces*"
        add(check, message, FILE, line)

    namespace, name = namespace_of(urn), data.get("name")
    if namespace and isinstance(name, str):
        for type_name in namespace.type_names:
            if name.strip().lower().endswith(type_name.lower()):
                message = (
                    f"`name` ends with the publication type, `{type_name}`; "
                    "the compiler adds it to the title"
                )
                add("metadata_parser#req-4", message, FILE, data.line_of("name"))
                break


def _url(ctx: Context, data: YMap) -> None:
    url = data.get("url")
    if empty(url):
        return
    line = data.line_of("url")
    if not is_https(url):
        message = f"`url` is `{url}`, not an absolute https URL"
        ctx.report.add("metadata_parser#req-5/url", message, FILE, line)
        return
    path = publication_path(ctx.urn) if ctx.urn else None
    if path and urlsplit(url).path.rstrip("/") != path.rstrip("/"):
        message = (
            f"the path of `url` is `{urlsplit(url).path}`, but `{ctx.urn}` is served at `{path}`"
        )
        ctx.report.add("metadata_parser#req-35", message, FILE, line)


def _valid_date(value: object) -> bool:
    if not isinstance(value, str) or not re.fullmatch(r"\d{4}-\d{2}(-\d{2})?", value):
        return False
    try:
        date.fromisoformat(value if len(value) == 10 else value + "-01")
    except ValueError:
        return False
    return True


def _versions(ctx: Context, data: YMap) -> list[YMap]:
    versions, add = data.get("versions"), ctx.report.add
    if "versions" not in data or versions is None:
        return []  # reported by req-2
    top = data.line_of("versions")
    if not isinstance(versions, YList) or not versions:
        message = "`versions` is not a list with at least one entry"
        add("metadata_parser#req-11", message, FILE, top)
        return []
    entries: list[YMap] = []
    seen: set[str] = set()
    for entry, line in zip(versions, versions.lines, strict=True):
        if not isinstance(entry, YMap):
            add("metadata_parser#req-11", "a version entry is not a map", FILE, line)
            continue
        entries.append(entry)
        version = entry.get("version")
        if empty(version):
            add("metadata_parser#req-12", "a version entry has no `version`", FILE, line)
        else:
            version = str(version)
            at = entry.line_of("version")
            if version in seen:
                message = f"two entries have the version `{version}`"
                add("metadata_parser#req-12", message, FILE, at)
            seen.add(version)
            if not VERSION.fullmatch(version):
                message = f"`{version}` is not `MAJOR.MINOR[.PATCH][-SUFFIX]`"
                add("metadata_parser#req-16", message, FILE, at)
        for key in ("release_date", "short_description"):
            if key not in entry:
                message = f"version `{version}` has no `{key}` key; it may be empty"
                add("metadata_parser#req-13", message, FILE, line)
        released = entry.get("release_date")
        if not empty(released) and not _valid_date(released):
            message = f"`release_date` is `{released}`, not `YYYY-MM` or `YYYY-MM-DD`"
            add("metadata_parser#req-14", message, FILE, entry.line_of("release_date"))
        if entry.get("latest") is False:
            message = "leave `latest` out instead of setting it to `false`"
            add("metadata_parser#req-15/false", message, FILE, entry.line_of("latest"))
        for key in entry:
            if key == "url_suffix":
                message = (
                    "`url_suffix` is ignored: the version URL is derived from `urn` and "
                    "`version`. Delete the key"
                )
                add("metadata_parser#req-18", message, FILE, entry.line_of(key))
            elif key not in VERSION_KEYS:
                message = f"unknown key `{key}` in version `{version}`"
                add("metadata_parser#req-19", message, FILE, entry.line_of(key))
    latest = sum(entry.get("latest") is True for entry in entries)
    if entries and latest != 1:
        message = f"{latest} versions have `latest: true`; exactly one must"
        add("metadata_parser#req-15", message, FILE, top)
    return entries


def _publication(ctx: Context, data: YMap, versions: list[YMap]) -> None:
    """What later stages and the report need (metadata_parser#req-20 to req-22)."""
    if ctx.event == "release":
        wanted = (ctx.tag or "").removeprefix("v")
        compiled = next((v for v in versions if v.get("version") == wanted), None)
        if versions and compiled is None:
            message = f"no version matches the release tag `{ctx.tag}`"
            ctx.report.add("metadata_parser#req-21", message, FILE, data.line_of("versions"))
    else:
        compiled = next((v for v in versions if v.get("latest") is True), None)
    version = str(compiled["version"]) if compiled and compiled.get("version") else None

    path = publication_path(ctx.urn) if ctx.urn else None
    url = f"https://{ctx.domain}{path}" if ctx.domain and path else None
    names = [str(v.get("version")) for v in versions]
    released = [name for name in names if VERSION.fullmatch(name) and "-" not in name]
    ctx.publication = {
        "name": data.get("name"),
        "urn": data.get("urn"),
        "extension": ctx.extension,
        "type": ctx.type,
        "version": version,
        "pre_release": "-" in version if version else None,
        "path": path,
        "url": url,
        "version_urls": {v: url + v for v in released} if url else {},
    }
