---
title: Building Block Requirements
description: |
  A software solution can be assessed against the requirements of a Building Block, and nothing else in the specification.
realises: [requirement-verifiability]
conformance: EXTENSION
extension: building-block
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification has `modules/` as its only body, and no `chapters/`."
    documentation:
    test:
      - repository_layout#req-5
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification states requirements whose subject is the Building Block software."
    documentation:
    test:
      - requirements_parser#req-40
  - id:
    status: DRAFT
    level: REQUIRED
    observability: AUDITABLE
    mutability: EXTENSIBLE
    statement: "The specification does not restate a requirement of the Cross-Functional Requirements."
    documentation: "Evidence: the review of the Working Group against `govstack:spec:cfr`."
    test:
---

Requirements every Building Block shares are inherited from the Cross-Functional Requirements (`govstack:spec:cfr`).
