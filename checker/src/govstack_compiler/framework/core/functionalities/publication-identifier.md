---
title: Publication Identifier
description: |
  A publication has one identifier, which decides its type, the rules it follows and the URL it is served at.
realises: [publication-compilation]
conformance: CORE
extension:
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `urn` of the form `govstack:<class>`, `govstack:<class>:<name>` or `govstack:<class>:<node>:<name>`."
    documentation:
    test:
      - metadata_parser#req-7
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `urn` that is not in a retired namespace."
    documentation:
    test:
      - metadata_parser#req-8
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `urn` in a publication namespace of *GovStack Namespaces*."
    documentation:
    test:
      - metadata_parser#req-9
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `urn` whose type has an extension of the Specification Framework."
    documentation:
    test:
      - profiles#req-2
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `urn` for which *GovStack Namespaces* gives a publication path."
    documentation:
    test:
      - metadata_parser#req-33
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has an approved proposal record in the GovStack Index."
    documentation:
    test:
      - profiles#req-4
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication is not obsolete in the GovStack Index when a version is released."
    documentation:
    test:
      - profiles#req-6
---

Namespaces, publication paths and the extension of each namespace are listed in the GovStack Process (`govstack:process`), chapter *GovStack Namespaces*.
