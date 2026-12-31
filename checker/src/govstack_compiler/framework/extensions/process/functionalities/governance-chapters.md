---
title: Governance Chapters
description: |
  The GovStack Process sets how GovStack bodies work, in chapters.
realises: [publication-compilation]
conformance: EXTENSION
extension: process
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
---

The rules of the GovStack Process bind people and groups through governance. Only the form of the publication is checked here.
