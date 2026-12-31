---
title: Extension Declarations
description: |
  Every extension is declared once, in its introduction, so that it can be cited and claimed.
realises: [requirement-verifiability]
conformance: EXTENSION
extension: specification
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every extension an `id`, a `title` and a `description`."
    documentation:
    test:
      - modules_parser#req-8
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every extension an `id` that is the name of its folder."
    documentation:
    test:
      - modules_parser#req-19
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every extension a title of its own."
    documentation:
    test:
      - modules_parser#req-10
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every extension a `status` from the lifecycle of an extension."
    documentation:
    test:
      - modules_parser#req-20
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names in `requires` only other extensions of its own, without cycles."
    documentation:
    test:
      - modules_parser#req-13
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification has no published extension that requires an extension that is not published."
    documentation:
    test:
      - modules_parser#req-22
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives the `role` of an extension, when it has one, as text, and its `reference_architecture` as a `govstack:ra:` identifier."
    documentation:
    test:
      - modules_parser#req-11
      - modules_parser#req-12
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification declares its core with a `title` and a `description` only."
    documentation:
    test:
      - modules_parser#req-9
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification declares extensions nowhere other than in their introductions."
    documentation:
    test:
      - modules_parser#req-16
      - modules_parser#req-17
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification has a published requirement in every published extension."
    documentation:
    test:
      - modules_parser#req-23
---

Extensions are described in `chapters/functionalities_and_extensions.md`, *Extensions*.
