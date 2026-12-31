---
title: Modules
description: |
  The body of a specification is its core and its extensions, one folder each.
realises: [requirement-verifiability, publication-compilation]
conformance: EXTENSION
extension: specification
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps its requirements in `modules/`."
    documentation:
    test:
      - repository_layout#req-18
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification does not keep its requirements in the earlier folder `requirements/`."
    documentation:
    test:
      - repository_layout#req-19
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification has a core in `modules/core/`, and no other folder or file beside it than `extensions/`."
    documentation:
    test:
      - modules_parser#req-2
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps in `modules/extensions/` one folder per extension and nothing else."
    documentation:
    test:
      - modules_parser#req-3
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names every extension folder in `kebab-case`, and none of them `core`."
    documentation:
    test:
      - modules_parser#req-4
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification has at least one functionality in every module."
    documentation:
    test:
      - modules_parser#req-5
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification introduces every module in an `introduction.md`."
    documentation:
    test:
      - modules_parser#req-6
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps every functionality directly in the `functionalities/` folder of its module."
    documentation:
    test:
      - modules_parser#req-7
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names every functionality file in `kebab-case`."
    documentation:
    test:
      - repository_layout#req-20
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification lists every module in `toc.yml` once, by its folder."
    documentation:
    test:
      - toc_parser#req-28
      - toc_parser#req-29
      - toc_parser#req-33
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification lists the core first in `toc.yml`."
    documentation:
    test:
      - toc_parser#req-31
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification lists the introduction of a module as its first page."
    documentation:
    test:
      - toc_parser#req-32
---

Modules are described in `chapters/structure_of_specifications.md` and `chapters/functionalities_and_extensions.md`.
