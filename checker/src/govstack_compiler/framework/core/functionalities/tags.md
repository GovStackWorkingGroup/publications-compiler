---
title: Tags
description: |
  Pages use a small set of tags for what Markdown cannot express, and every tag is well formed.
realises: [publication-compilation]
conformance: CORE
extension:
requirements:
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

The tags are described in the GovStack Process (`govstack:process`), chapter *Writing Pages*. They are proposed in PROC-ADR-5: these requirements stay `DRAFT` until it is accepted.
