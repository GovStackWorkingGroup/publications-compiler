---
title: Terms
description: |
  Terms a publication uses in a particular sense are defined, in a form tools can read.
realises: [reader-orientation]
conformance: CORE
extension:
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication writes every entry of `introduction/terminology.yml` in the machine-readable form set by Crafting GovStack Terminologies."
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

The form is set by Crafting GovStack Terminologies (`govstack:terminology`), *Structure of a Term entry*.
