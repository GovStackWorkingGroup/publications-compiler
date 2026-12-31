---
title: Repository Layout
description: |
  Every publication repository has the same files and folders, so that people and tools find them in the same place.
realises: [publication-compilation]
conformance: CORE
extension:
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has `metadata.yml`, `authors.yml` and `toc.yml` at the root of its repository."
    documentation:
    test:
      - repository_layout#req-1
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has the folders `ADR/`, `assets/`, `introduction/` and `resources/`."
    documentation: "A folder that holds only a `.keep` file counts as present and empty."
    test:
      - repository_layout#req-2
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication names the Editorial Committee as the owner of `metadata.yml` in `.github/CODEOWNERS`."
    documentation:
    test:
      - repository_layout#req-6
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication calls the GovStack compiler from `.github/workflows/compile.yml` on every pull request and on every published release."
    documentation:
    test:
      - repository_layout#req-7
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication keeps no file at the root of its repository that is not in the repository layout."
    documentation:
    test:
      - repository_layout#req-8
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication keeps no folder at the root of its repository that is not in the repository layout."
    documentation: "Folders whose name starts with a full stop are not checked."
    test:
      - repository_layout#req-13
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication names every file listed in `toc.yml` in `snake_case`, except functionality files."
    documentation: "Files that `toc.yml` does not list, such as those under `resources/` and `assets/`, can have any name."
    test:
      - repository_layout#req-10
---

The layout is described in `chapters/compiling_publications.md`, *Repository layout*. Which folder holds the body of a publication depends on its type, and is set by the extension of that type.
