---
title: Pages
description: |
  Every page renders the same everywhere, and none of its links, images or tags is broken.
realises: [publication-compilation, reader-orientation]
conformance: CORE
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
    statement: "The publication closes every tag that has a body."
    documentation:
    test:
      - tag_parser#req-4
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every tag its required attributes."
    documentation:
    test:
      - tag_parser#req-6
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives a tag only the attributes and the values defined for it."
    documentation:
    test:
      - tag_parser#req-7
      - tag_parser#req-13
      - tag_parser#req-21/value
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication uses only accepted tags, each alone on its line."
    documentation:
    test:
      - tag_parser#req-8
      - tag_parser#req-9
      - tag_parser#req-10
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication puts no hint inside another hint."
    documentation:
    test:
      - tag_parser#req-14
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication puts every `tab` directly in `tabs`, and nothing else beside it."
    documentation:
    test:
      - tag_parser#req-15
      - tag_parser#req-16
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives the tabs of a group different titles."
    documentation:
    test:
      - tag_parser#req-17
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication puts every `step` directly in `stepper`, and nothing else beside it."
    documentation:
    test:
      - tag_parser#req-18
      - tag_parser#req-19
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication puts exactly one fenced code block in every `code` tag."
    documentation:
    test:
      - tag_parser#req-21
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives a title to every `content-ref` whose target has none."
    documentation:
    test:
      - tag_parser#req-23
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives the `url` of every `embed` as an absolute `https` URL."
    documentation:
    test:
      - tag_parser#req-25
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication includes only Markdown files, and none that includes itself."
    documentation:
    test:
      - tag_parser#req-28
      - tag_parser#req-29
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication includes no page that `toc.yml` also lists."
    documentation:
    test:
      - tag_parser#req-29/listed
---

What a page may contain is described in the GovStack Process (`govstack:process`), chapter *Writing Pages*.

## Tags

The tags are described in the GovStack Process (`govstack:process`), chapter *Writing Pages*. They are proposed in PROC-ADR-5: these requirements stay `DRAFT` until it is accepted.
