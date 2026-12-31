---
title: Term Collections
description: |
  A terminology defines terms that several publications share.
realises: [publication-compilation]
conformance: EXTENSION
extension: terminologies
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
    statement: "The publication writes every term entry in the machine-readable form set by Crafting GovStack Terminologies."
    documentation:
    test:
      - terminology_parser#req-1
      - terminology_parser#req-2
      - terminology_parser#req-3
      - terminology_parser#req-4
      - terminology_parser#req-5
      - terminology_parser#req-6
      - terminology_parser#req-7
      - terminology_parser#req-11
---

How a term is chosen and defined is set by Crafting GovStack Terminologies (`govstack:terminology`).
