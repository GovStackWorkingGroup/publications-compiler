---
title: Functionalities
description: |
  Requirements are grouped by what they provide, and each group says which capability it realises.
realises: [requirement-verifiability, reader-orientation]
conformance: EXTENSION
extension: specification
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every functionality a `title` and a list of `requirements`."
    documentation:
    test:
      - requirements_parser#req-1
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every functionality a title of its own."
    documentation:
    test:
      - requirements_parser#req-4
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification describes every functionality in its `description`."
    documentation:
    test:
      - requirements_parser#req-22
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification links every functionality to at least one capability it declares."
    documentation:
    test:
      - requirements_parser#req-23
      - requirements_parser#req-24
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification realises every capability it declares in at least one functionality."
    documentation:
    test:
      - requirements_parser#req-25
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every functionality a `conformance` and an `extension` that agree with the folder of its file."
    documentation:
    test:
      - requirements_parser#req-67
      - requirements_parser#req-68
      - requirements_parser#req-69
      - modules_parser#req-14
      - modules_parser#req-15
---

Functionalities are described in `chapters/functionalities_and_extensions.md`, *Functionalities*.
