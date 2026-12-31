# README

This repository is a compiler tool that takes a GovStack repository as input and checks and compiles it.

The compiler is in [`checker/`](checker/README.md), which says how to run it. It checks publications; it does not render them yet. Publications call it through [`.github/workflows/compile.yml`](.github/workflows/compile.yml).

How and in what order the compiler is built (decisions, architecture, milestones, work plan and pilots) is tracked in the roadmap repository, [GovStackWorkingGroup/govstack-roadmap](https://github.com/GovStackWorkingGroup/govstack-roadmap/tree/main/projects/publications-compiler), not here.

The rules the compiler applies are set in other publications, and first of all in the requirements of the [Specification Framework](https://github.com/GovStackWorkingGroup/specification-framework), which the compiler reads. This folder states what the compiler does to check them. Each requirement cites its source.

| Source | Sets |
|---|---|
| Specification Framework, `modules/` | The rules every publication follows, as requirements: which checks apply to which type of publication, and how severe a failure is |
| Specification Framework, chapter *Compiling Publications* | Repository layout, `metadata.yml`, `authors.yml`, `toc.yml`, rulesets, requirement identifier checks, release, outputs |
| GovStack Process, chapter *GovStack Namespaces* | Identifier syntax, publication namespaces, retired namespaces, person identifiers |
| GovStack Process, chapter *GovStack Index* | Records files, release and person records |
| Specification Framework, *Structure of Specifications*, *Requirements* and *Functionalities and Extensions* | Modules (the core and extensions), functionality files, classifiers, interaction types and verification, options, capabilities (spec profile) |
| Specification Framework, *Versioning and Change Documentation* | Release types of changes to requirements, options, functionalities and extensions (spec profile) |
| Specification Framework, ARCH-ADR-5, ARCH-ADR-6, ARCH-ADR-7, ARCH-ADR-8 and ARCH-TDR-1 (adopted), ARCH-ADR-9 (open, not adopted for now) | Requirement status and numbering, options, the core and extensions, verification by `observability` and the optional `interaction`, capabilities. Conditional requirements are not supported. The checks that follow them name them |
| Crafting GovStack Terminologies, *Structure of a Term entry* | Term entries (terminology profile) |

## Requirement files

| File | Covers |
|---|---|
| `README.md` (this file) | Requirement format, pipeline, inputs, diagnostics. Its requirements keep the prefix `index`, from when the file was `index.md` |
| `repository_layout.md` | Folders and files at the root of a publication |
| `metadata_parser.md` | `metadata.yml` and the version being compiled |
| `authors_compiler.md` | `authors.yml` and the person records written to the GovStack Index |
| `toc_parser.md` | `toc.yml` and the ordered list of pages |
| `page_parser.md` | Markdown pages, front matter, YAML pages, links and assets |
| `tag_parser.md` | `{% … %}` tags in Markdown pages: hints, tabs, steps, includes and others |
| `profiles.md` | Rulesets: reading the rules from the Specification Framework, and choosing those that apply from the `urn` |
| `modules_parser.md` | Modules of a specification, the core and its extensions: their folders, the declarations of extensions, and the agreement between folders and the `conformance` and `extension` fields (spec profile) |
| `conformance_profile_parser.md` | Deprecated, replaced by `modules_parser.md` |
| `requirements_parser.md` | Functionality files of a specification and their requirements and options (spec profile) |
| `requirement_id_checker.md` | Requirement identifier stability against the baseline (spec profile) |
| `terminology_parser.md` | `terminology.yml` term entries |
| `records_client.md` | Reading the GovStack Index |
| `renderer.md` | The book and the requirement index |
| `release.md` | Release gating and the records pull request |
| `workflow.md` | The GitHub Action that runs the compiler |

## Requirement format

- index#req-3: write every requirement of the compiler as `<file>#req-<n>: <statement>`, where `<file>` is the name of the requirement file without `.md`.
- index#req-4: never renumber or reuse a requirement number in this folder. A requirement that no longer applies is struck through and marked `DEPRECATED`.
- ~~index#req-1~~: `DEPRECATED`. Moved to `repository_layout.md`.
- ~~index#req-2~~: `DEPRECATED`. Moved to `metadata_parser.md`.

## Pipeline

The compiler runs these stages in order. A stage reads the output of the stages before it.

```text
repository ─► layout ─► metadata ─► authors ─► toc ─► pages ─► profile checks ─► render ─► records PR
                                                                    ▲                        (release only)
                                                    records ────────┘
```

- index#req-5: take as input the path to a checked-out publication repository, and the event that started the run: `pull_request` or `release`. On `release`, also take the release tag.
- index#req-6: run every check of every stage before stopping, so that one run reports every failure. A stage whose input could not be read is skipped, and the compiler reports that it was skipped and why.
- index#req-7: on `pull_request`, check only. Do not render and do not write to the GovStack Index.
- index#req-8: on `release`, render and write to the GovStack Index only if no check reported an error.
- index#req-9: run without network access when given the flag `--offline`. Checks that need the GovStack Index or the published baseline are skipped and reported as skipped, not as passed.

## Diagnostics

- ~~index#req-10~~: `DEPRECATED`. See req-15.
- index#req-11: exit with status 0 when no diagnostic is an error, 1 when at least one is, and 2 when the compiler itself failed.
- index#req-12: print diagnostics as text by default, and as JSON when given `--format json`.
- index#req-13: when run as a GitHub Action, also emit each diagnostic as a GitHub workflow annotation on its file and line, and write a summary of the run to the job summary.
- ~~index#req-14~~: `DEPRECATED`. The severity of a check follows from the rule that names it, in the Specification Framework (`profiles#req-20`).
- index#req-15: report each failed check as a diagnostic with a severity (`error` or `warning`), the rule of the Specification Framework that is not met, its level, the requirement of this folder that describes the check (for example `toc_parser#req-3`), a message, and the file and line it concerns when there is one. Cite a rule by its identifier (`govstack:spec#req-<n>`), or by its module and functionality (`core/authors`) until it has a number.
- index#req-16: say how many warnings become errors when the rules they fail are published.

## Milestones

The compiler is built in three milestones: publication rendering; specifications and terminologies; records and release. Which requirements each one implements is in the [work plan](https://github.com/GovStackWorkingGroup/govstack-roadmap/blob/main/projects/publications-compiler/work-plan.md), phases 2 to 4.

## Open

Settled or tracked in the roadmap:

- Implementation language: Python, compiler decision [D1](https://github.com/GovStackWorkingGroup/govstack-roadmap/blob/main/projects/publications-compiler/decisions.md#d1-the-checker-is-written-in-python).
- The rendering engine: Astro Starlight, [D2](https://github.com/GovStackWorkingGroup/govstack-roadmap/blob/main/projects/publications-compiler/decisions.md#d2-the-book-is-rendered-with-astro-starlight-and-served-on-github-pages).
- Where the rendered book is deployed: GitHub Pages first (D2). How earlier versions stay online, and which repository and domain serve the books, are open as D7 and D8 in the [decisions](https://github.com/GovStackWorkingGroup/govstack-roadmap/blob/main/projects/publications-compiler/decisions.md#open).
