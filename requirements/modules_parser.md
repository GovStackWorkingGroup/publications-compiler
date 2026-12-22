# Modules parser

Reads the modules of a specification (spec profile): its core, which every conformant software solution meets, and its extensions, which a software solution may claim in addition to the core. Each module is a folder under `modules/`, with an `introduction.md` and a `functionalities/` folder that holds its functionality files.

The rules are set in the Specification Framework, *Functionalities and Extensions* (`chapters/functionalities_and_extensions.md`) and *Structure of Specifications*, *Modules*. They follow ARCH-ADR-7, which the Architecture Working Group adopted. This file replaces `conformance_profile_parser.md`, written for an earlier draft of ARCH-ADR-7.

```text
modules/
├── core/
│   ├── introduction.md            introduces the core
│   └── functionalities/
│       ├── secure-storage.md      conformance: CORE
│       └── portability.md
└── extensions/
    └── verifiable-credentials/    the folder carries the id of the extension
        ├── introduction.md        declares and introduces the extension
        └── functionalities/
            └── vc-acquisition.md  conformance: EXTENSION, extension: verifiable-credentials
```

The front matter of an extension's `introduction.md`:

```yaml
---
id: verifiable-credentials # kebab-case; the name of the folder
status: PUBLISHED # DRAFT, WITHDRAWN, CANDIDATE, ACCEPTED, PUBLISHED, DEPRECATED
title: Verifiable Credentials
description: <what a software solution that claims it can do that the core alone cannot>
role: Credential Holder, towards the Credential Issuer # optional
reference_architecture: govstack:ra:credentials # optional
requires: [] # ids of other extensions this one depends on
---
```

The core has no id and no status. An extension's `status` follows the lifecycle of a requirement (ARCH-ADR-5), applied to the extension as a whole: only a `PUBLISHED` extension can be claimed (*Functionalities and Extensions*, *Status of an extension*).

A functionality file states its module twice: by the folder it sits in, and by its `conformance` and `extension` fields (`requirements_parser#req-67` to `req-69`). The two must agree (req-14 and req-15).

## Folders

- modules_parser#req-1: in the spec profile, run after `toc_parser.md` and before `requirements_parser.md`, when `modules/` exists. A specification in the legacy layout (`repository_layout#req-19`) has one module, the core, with the `name` of `metadata.yml` as title, and every functionality file under `requirements/`; req-2 to req-15 are skipped for it. A legacy file whose `conformance` is `EXTENSION` is read as core: `requirements_parser#req-69` does not apply to it, and the compiler warns that the extension takes effect only when the file moves to `modules/extensions/<extension>/functionalities/`.
- modules_parser#req-2: fail if `modules/core/` is missing, and for every file or folder directly under `modules/` other than `core/` and `extensions/`.
- modules_parser#req-3: fail for every file directly under `modules/extensions/`. It holds only folders, one per extension. Accept a missing or empty `modules/extensions/`: a specification without extensions is all core.
- modules_parser#req-4: fail for every extension folder whose name is not `kebab-case` (`repository_layout.md`, *File and folder names*), or is `core`. The folder carries the `id` of the extension (req-19), which is cited in conformance declarations and in `requires` and the `extension` field of functionality files.
- modules_parser#req-5: fail for every module, the core or an extension, that has no `functionalities/` folder or no Markdown file in it. The core is never empty, and every extension has at least one functionality.
- modules_parser#req-6: warn for every module that has no `introduction.md`.
- modules_parser#req-7: fail for every Markdown file in a module folder other than `introduction.md` and the files directly in `functionalities/`, and for every folder inside `functionalities/`. A functionality file sits in the `functionalities/` folder of its module, and in no other place. Warn for every other file in a module folder.

## Declaration

- modules_parser#req-8: fail if the `introduction.md` of an extension has no front matter, or its `id`, `title` or `description` is missing or empty. Warn for every key other than `id`, `status`, `title`, `description`, `role`, `reference_architecture` and `requires`.
- modules_parser#req-9: warn for every key of the front matter of `modules/core/introduction.md` other than `title` and `description`. The core is not declared: it has no id, no status, no role and no dependencies.
- modules_parser#req-10: fail if two extensions have the same `title`.
- modules_parser#req-11: fail if `role` is set and is not a string.
- modules_parser#req-12: fail if `reference_architecture` is set and is not a `govstack:ra:<name>` identifier.
- modules_parser#req-19: fail if the `id` of an extension is not `kebab-case`, or is not the name of the extension's folder. The message names the folder and the `id`, and says to correct whichever is wrong; after the extension is accepted, only the folder may be wrong, since its id is permanent (`requirement_id_checker#req-32`).
- modules_parser#req-20: treat a missing or empty `status` as `DRAFT`. Fail if `status` is not one of `DRAFT`, `WITHDRAWN`, `CANDIDATE`, `ACCEPTED`, `PUBLISHED` and `DEPRECATED`. Compare without regard to case, and warn if the value is not in capitals.
- modules_parser#req-13: treat a missing `requires` as empty. Fail if `requires` is not a list, or if it names an id that is not the folder of an extension, names the extension itself, or forms a cycle between extensions. The core has no `requires`: it never depends on one particular extension, and asks for at least one through a variation point (ARCH-ADR-7, rule 5).

## Agreement between folders and fields

Run after `requirements_parser.md` has read the `conformance` and `extension` fields of every functionality file. Each failure names the file, the folder it sits in and the fields it carries, and says that the Working Group corrects whichever of the two is wrong: to move a functionality to another module, its fields change and its file moves in the same change.

- modules_parser#req-14: fail for every functionality file in `modules/core/functionalities/` whose `conformance` is `EXTENSION`.
- modules_parser#req-15: fail for every functionality file in `modules/extensions/<id>/functionalities/` whose `conformance` is not `EXTENSION`, including a missing `conformance`, which defaults to `CORE`, or whose `extension` is not `<id>`.

## Status

Run after `requirements_parser.md`, which reads the `status` of every requirement.

- modules_parser#req-21: fail for every requirement whose `status` is `PUBLISHED` in an extension whose `status` is neither `PUBLISHED` nor `DEPRECATED`, unless the requirement was `PUBLISHED` in the baseline (`requirement_id_checker.md`): a published requirement moved into an extension that is not yet published keeps its status (`requirement_id_checker#req-17`), and binds only once the extension is published. Without a baseline, or with `--offline`, warn instead of failing. The message says that an `ACCEPTED` extension and its `ACCEPTED` requirements become `PUBLISHED` together, in the release that contains them.
- modules_parser#req-22: fail for every `PUBLISHED` extension that `requires` an extension that is not `PUBLISHED`. It could never be claimed.
- modules_parser#req-23: warn for every `PUBLISHED` extension that has no `PUBLISHED` requirement. It can be claimed, but a claim guarantees nothing.
- modules_parser#req-24: warn for every `WITHDRAWN` extension that is listed in `toc.yml`. It is rendered as withdrawn (`renderer#req-48`); a Working Group may delete one withdrawn before acceptance.

## Fields that no longer apply

- modules_parser#req-16: warn if `metadata.yml` has an `extensions` block, and ignore it. The message says that each extension is declared in the front matter of `modules/extensions/<id>/introduction.md`.
- modules_parser#req-17: warn for every `type` key in the front matter of a module's `introduction.md`, and ignore it. The message says that whether a module is the core or an extension is given by its folder.

## Output

- modules_parser#req-18: pass to the later stages the list of modules, the core first and then the extensions in `toc.yml` order, each with whether it is the core or an extension, its `title`, `description`, the path of its introduction, and the paths of its functionality files. An extension also carries its `id`, `status` after its default, `requires`, `role` and `reference_architecture`. The core carries no id and no status.

## Open

- [ ] The core has no id for now. If one is introduced, for example to cite "the core of Wallet 2.0" in a conformance declaration, req-9 accepts it and req-18 passes it on. req-4 keeps `core` from being an extension id in the meantime.
- [x] Whether `requires` may name option keys as well as extension ids. Settled: not for now. ARCH-ADR-6 leaves it for later, and until then the extension states the need as a requirement of its own. req-13 accepts extension ids only.
- [x] Whether an extension's declaration names the option it meets. Settled: no. The option names the extension, in its `extension` field (ARCH-ADR-6, rule 4), and `requirements_parser#req-50` checks it.
- [ ] The Specification Framework does not set the structure of the body of a module's `introduction.md`. `bb-template` gives each a *Functionalities* table that links the files of the module. Checking that table against the folder, as `conformance_profile_parser#req-14` did, needs the framework to require it.
- [ ] The namespaces chapter of the GovStack Process defines how an extension is cited, for example the identifier of the specification plus the extension id. The compiler does not render a citation until it is defined.
