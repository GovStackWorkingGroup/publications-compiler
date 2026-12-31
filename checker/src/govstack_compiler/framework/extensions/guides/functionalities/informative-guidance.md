---
title: Informative Guidance
description: |
  A guide helps a reader implement a GovStack offering, and states no requirements of its own.
realises: [publication-compilation]
conformance: EXTENSION
extension: guides
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication keeps its body in `chapters/`."
    documentation:
    test:
      - repository_layout#req-4
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication declares no capabilities in `metadata.yml`."
    documentation:
    test:
      - metadata_parser#req-31
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has no `requirements` in the front matter of a page."
    documentation:
    test:
      - profiles#req-9
---

The kinds of guide are described in the GovStack Process (`govstack:process`), chapter *GovStack Guides*.
