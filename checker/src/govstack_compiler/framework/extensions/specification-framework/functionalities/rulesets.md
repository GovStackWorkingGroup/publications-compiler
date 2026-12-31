---
title: Rulesets
description: |
  The rules every GovStack publication follows are requirements of this publication, which follows them itself.
realises: [publication-compilation, requirement-verifiability]
conformance: EXTENSION
extension: specification-framework
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The Specification Framework explains its requirements in `chapters/`, beside `modules/`."
    documentation:
    test:
      - repository_layout#req-4
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The Specification Framework has an extension for every type of publication in *GovStack Namespaces*."
    documentation:
    test:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The Specification Framework names in `test` the compiler checks of every requirement the compiler verifies."
    documentation: "The tests of the compiler fail when a requirement names a check that does not exist, and when a check is named by no requirement."
    test:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: AUDITABLE
    mutability: EXTENSIBLE
    statement: "The Specification Framework states a rule once, as a requirement, and only explains it in its chapters."
    documentation: "Evidence: the review of the Architecture Working Group."
    test:
---

How the requirements of this publication become the checks of the compiler is described in `chapters/compiling_publications.md`, *Rulesets*.
