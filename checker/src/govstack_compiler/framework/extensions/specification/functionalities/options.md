---
title: Options
description: |
  A choice between ways of meeting a requirement is written so that a tool can count what was chosen.
realises: [requirement-verifiability]
conformance: EXTENSION
extension: specification
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification writes every choice as a requirement with `select` and at least two `options`."
    documentation:
    test:
      - requirements_parser#req-42
      - requirements_parser#req-43
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification asks in `select` for at least one option and at most the number of options."
    documentation:
    test:
      - requirements_parser#req-72
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives a requirement with options no `interaction`, `api_operation_id` or `test`."
    documentation:
    test:
      - requirements_parser#req-45
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives the level `OPTION` to every option and to nothing else."
    documentation:
    test:
      - requirements_parser#req-46
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification nests no options in an option."
    documentation:
    test:
      - requirements_parser#req-47
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification numbers every option from its requirement."
    documentation:
    test:
      - requirements_parser#req-48
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every option a `key`, when it has one, that no other option or extension has."
    documentation:
    test:
      - requirements_parser#req-49
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names in the `extension` of an option only an extension it declares."
    documentation:
    test:
      - requirements_parser#req-50
---

Options are described in `chapters/requirements.md`, *Options*.
