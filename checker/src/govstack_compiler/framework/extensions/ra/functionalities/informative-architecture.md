---
title: Informative Architecture
description: |
  A reference architecture describes an environment, and is not an instrument to assess software with.
realises: [publication-compilation]
conformance: EXTENSION
extension: ra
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
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has no `requirements` in the front matter of a page."
    documentation:
    test:
      - profiles#req-10
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication uses no obligation word in capitals."
    documentation:
    test:
      - profiles#req-11
---

What a Domain Reference Architecture contains is set in the GovStack Process (`govstack:process`), chapter *Reference Architectures*.
