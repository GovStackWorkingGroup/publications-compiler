"""The namespaces of *GovStack Namespaces*, with their rules and publication paths.

This is the one place that lists them (profiles#req-18, metadata_parser#req-33). A new namespace is
one entry.
"""

from dataclasses import dataclass

from .ruleset import NORMATIVE, PUBLICATION


@dataclass(frozen=True)
class Namespace:
    prefix: str  # ends in ":" when it matches exactly one more segment
    path: str
    type_names: tuple[str, ...] = ()  # what a `name` must not end with (metadata_parser#req-4)


NAMESPACES = (
    Namespace("govstack:process", "/process/"),
    Namespace("govstack:ra:", "/ra/<name>/", ("Reference Architecture",)),
    Namespace("govstack:spec", "/specification-framework/"),
    Namespace("govstack:spec:cfr", "/cfr/"),
    Namespace(
        "govstack:spec:bb:", "/bb/<name>/", ("Building Block Specification", "Building Block")
    ),
    Namespace("govstack:guide:", "/guide/<name>/", ("Guide",)),
    Namespace("govstack:terminology", "/terminologies/"),
)

# The extension of the Specification Framework for each `urn`, and the option for its type of
# publication, which is None when no option is made for it (profiles#req-18). The first match
# applies. A prefix that ends in ":" matches everything below it, and one that ends in "<name>" one
# name. A `urn` below `govstack:spec:` that is no known type follows what specifications share.
EXTENSIONS = {
    "govstack:process": (PUBLICATION, "process"),
    "govstack:ra:<name>": (PUBLICATION, "reference-architecture"),
    "govstack:spec": (NORMATIVE, "specification-framework"),
    "govstack:spec:cfr": (NORMATIVE, "cross-functional-requirements"),
    "govstack:spec:bb:<name>": (NORMATIVE, "building-block"),
    "govstack:spec:": (NORMATIVE, None),
    "govstack:guide:<name>": (PUBLICATION, "guide"),
    "govstack:terminology": (PUBLICATION, "terminology"),
    "govstack:terminology:": (PUBLICATION, "terminology"),
}

# Retired namespaces and their replacements (metadata_parser#req-8).
RETIRED = {
    "govstack:core:": "`govstack:spec`, `govstack:process` or `govstack:terminology`",
    "govstack:specs:": "`govstack:spec:`",
    "govstack:bb:": "`govstack:spec:bb:`",
    "govstack:meta": "`govstack:process`",
    "govstack:spec:process": "`govstack:process`",
    "govstack:arch:": "`govstack:ra:`",
}


def _matches(urn: str, prefix: str) -> bool:
    if prefix.endswith(":"):
        name = urn.removeprefix(prefix)
        return name != urn and name != "" and ":" not in name
    return urn == prefix


def namespace_of(urn: str) -> Namespace | None:
    return next((n for n in NAMESPACES if _matches(urn, n.prefix)), None)


def publication_path(urn: str) -> str | None:
    namespace = namespace_of(urn)
    return namespace.path.replace("<name>", urn.rsplit(":", 1)[-1]) if namespace else None


def type_of(urn: str) -> tuple[str | None, str | None]:
    """The extension a publication follows, and the option for its type."""
    for pattern, rules in EXTENSIONS.items():
        if pattern.endswith("<name>"):
            matched = _matches(urn, pattern.removesuffix("<name>"))
        elif pattern.endswith(":"):
            matched = urn.startswith(pattern) and urn != pattern
        else:
            matched = urn == pattern
        if matched:
            return rules
    return None, None


def replacement_of(urn: str) -> str | None:
    """The replacement of the retired namespace `urn` is in, or None if it is not in one."""
    for prefix, replacement in RETIRED.items():
        if urn == prefix or (prefix.endswith(":") and urn.startswith(prefix)):
            return replacement
    return None
