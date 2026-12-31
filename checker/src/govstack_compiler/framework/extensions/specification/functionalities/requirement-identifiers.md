---
title: Requirement Identifiers
description: |
  A citation of a requirement still resolves years later, because its number never changes.
realises: [requirement-verifiability]
conformance: EXTENSION
extension: specification
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification numbers a requirement when it is accepted, and not before."
    documentation:
    test:
      - requirements_parser#req-34
      - requirements_parser#req-7
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every requirement an `id` of its own."
    documentation:
    test:
      - requirement_id_checker#req-7
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps every requirement of its last released version, whatever its status."
    documentation:
    test:
      - requirement_id_checker#req-8
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every new requirement a number higher than every earlier one."
    documentation:
    test:
      - requirement_id_checker#req-9
      - requirement_id_checker#req-14
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification returns no published requirement or extension to an unpublished status."
    documentation:
    test:
      - requirement_id_checker#req-17
      - requirement_id_checker#req-31
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification returns no withdrawn requirement that had a number to any other status."
    documentation:
    test:
      - requirement_id_checker#req-33
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps the `id` of every extension of its last released version."
    documentation:
    test:
      - requirement_id_checker#req-29
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps the statement of every `IMMUTABLE` requirement."
    documentation:
    test:
      - requirement_id_checker#req-10
---

The comparison with the last released version is described in `chapters/compiling_publications.md`, *Requirement identifier checks*.
