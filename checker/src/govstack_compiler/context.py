"""What the stages share: the inputs of the run, and what earlier stages read."""

from dataclasses import dataclass, field

from .diagnostics import Report
from .repository import Repository
from .ruleset import NORMATIVE, Ruleset
from .yamlio import YamlError, YList, YMap, load


@dataclass(frozen=True)
class Page:
    path: str  # from the root of the repository
    kind: str  # markdown, terminology, references, folder
    line: int  # in toc.yml


@dataclass
class Toc:
    pages: list[Page] = field(default_factory=list)

    @property
    def listed(self) -> set[str]:
        return {page.path for page in self.pages if page.kind != "folder"}

    @property
    def folders(self) -> set[str]:
        return {page.path for page in self.pages if page.kind == "folder"}


@dataclass
class Context:
    repo: Repository
    event: str = "pull_request"
    tag: str | None = None
    repository_name: str | None = None  # GITHUB_REPOSITORY
    domain: str | None = None  # PAGES_DOMAIN
    strict: bool = False  # treat every rule as published
    report: Report = field(default_factory=Report)

    # Written by metadata
    metadata: YMap | None = None
    urn: str | None = None
    extension: str | None = None  # the extension of the framework this publication follows
    type: str | None = None  # the option of that extension for this type of publication
    publication: dict = field(default_factory=dict)
    # Written by toc
    toc: Toc | None = None
    # Written by pages: Markdown files that a listed page includes (tag_parser#req-29)
    included: set[str] = field(default_factory=set)

    def __post_init__(self) -> None:
        self.choose(None)

    def choose(self, extension: str | None, type: str | None = None) -> None:
        """Apply the rules of a type of publication. Without one, only the core applies."""
        self.extension, self.type = extension, type
        self.report.ruleset = Ruleset(extension, type, self.strict)

    @property
    def is_spec(self) -> bool:
        return NORMATIVE in self.report.ruleset.modules

    @property
    def may_be_spec(self) -> bool:
        """Whether to read the files as those of a specification. When `urn` gives no type they are,
        so that one wrong `urn` is not reported again for every file of a specification."""
        return self.is_spec or self.extension is None

    def load_yaml(self, name: str, check: str) -> object:
        """Read a YAML file, or report why it cannot be read under `check` and raise YamlError."""
        try:
            return load(self.repo.read(name))
        except UnicodeDecodeError as error:
            self.report.add(check, f"`{name}` is not valid UTF-8", name)
            raise YamlError("not valid UTF-8") from error
        except YamlError as error:
            self.report.add(check, f"`{name}` is not valid YAML: {error}", name, error.line)
            raise


__all__ = ["Context", "Page", "Toc", "YList", "YMap"]
