---
title: Shared Requirements
description: |
  What every Building Block has in common is stated once.
realises: [requirement-verifiability]
conformance: EXTENSION
extension: cross-functional-requirements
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
    level: REQUIRED
    observability: AUDITABLE
    mutability: EXTENSIBLE
    statement: "The specification states only requirements that every Building Block inherits."
    documentation: "Evidence: the review of the Architecture Working Group. A requirement of one Building Block belongs in the specification of that Building Block."
    test:
---

This extension says how the publication Cross-Functional Requirements is written. The cross-functional requirements themselves, which bind software, are in that publication (`govstack:spec:cfr`).
