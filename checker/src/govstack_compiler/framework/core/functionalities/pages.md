---
title: Pages
description: |
  Every page renders the same everywhere, and none of its links or images is broken.
realises: [publication-compilation, reader-orientation]
conformance: CORE
extension:
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication encodes every page in UTF-8."
    documentation:
    test:
      - page_parser#req-1
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication writes the front matter of every page as a valid YAML map between two lines `---`."
    documentation:
    test:
      - page_parser#req-2
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every page a title."
    documentation:
    test:
      - page_parser#req-3
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication uses no key in the front matter of a page that is not defined for that page."
    documentation:
    test:
      - page_parser#req-4
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication links only to files that exist."
    documentation:
    test:
      - page_parser#req-7
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication links to no path outside its repository."
    documentation:
    test:
      - page_parser#req-11
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication links only to pages that `toc.yml` lists."
    documentation:
    test:
      - page_parser#req-8
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication keeps its images in `assets/`."
    documentation:
    test:
      - page_parser#req-9
      - page_parser#req-20
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication refers to a file in `assets/` with a path from the root of the repository."
    documentation:
    test:
      - page_parser#req-17
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication writes `references.yml` as a map from the names of groups to lists of references."
    documentation:
    test:
      - page_parser#req-15
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has no empty group in `references.yml`."
    documentation:
    test:
      - page_parser#req-15/empty
---

What a page may contain is described in the GovStack Process (`govstack:process`), chapter *Writing Pages*.
