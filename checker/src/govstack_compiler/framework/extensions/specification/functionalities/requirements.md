---
title: Requirements
description: |
  Every requirement can be read, classified and verified on its own.
realises: [requirement-verifiability]
conformance: EXTENSION
extension: specification
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every requirement a `statement` of one sentence."
    documentation:
    test:
      - requirements_parser#req-33
      - requirements_parser#req-17
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every classifier of a requirement one of the values defined for it."
    documentation:
    test:
      - requirements_parser#req-8
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification writes every classifier explicitly."
    documentation:
    test:
      - requirements_parser#req-9
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps every published requirement of an extension in an extension that is published or deprecated."
    documentation:
    test:
      - modules_parser#req-21
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names an operation in `api_operation_id` for every requirement whose `interaction` is `SERVICE_API`."
    documentation:
    test:
      - requirements_parser#req-37
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names in `api_operation_id` only operations of an OpenAPI file under `resources/`."
    documentation:
    test:
      - requirements_parser#req-13
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names in `test` only tests that exist."
    documentation:
    test:
      - requirements_parser#req-15
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification lists in `documentation` the evidence for every `AUDITABLE` requirement."
    documentation:
    test:
      - requirements_parser#req-76
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification uses no vague or unverifiable term in a statement."
    documentation:
    test:
      - requirements_parser#req-18
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification uses no obligation word in a statement that contradicts its `level`."
    documentation:
    test:
      - requirements_parser#req-19
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification writes a requirement that follows from a choice in an extension, not as a condition in a statement."
    documentation:
    test:
      - requirements_parser#req-79
  - id:
    status: DRAFT
    level: REQUIRED
    observability: AUDITABLE
    mutability: EXTENSIBLE
    statement: "The specification states only requirements that are necessary, unambiguous, feasible and verifiable."
    documentation: "Evidence: the review of the Working Group against the checklist in `chapters/requirements.md`, *Checklist*."
    test:
---

Requirements are described in `chapters/requirements.md`.
