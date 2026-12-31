---
title: Publication Versions
description: |
  Every version of a publication is listed once, and exactly one is the latest.
realises: [publication-compilation]
conformance: CORE
extension:
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists at least one version, each as a map of fields."
    documentation:
    test:
      - metadata_parser#req-11
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists each version number once."
    documentation:
    test:
      - metadata_parser#req-12
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every version a `version`, a `release_date` and a `short_description`."
    documentation: "`release_date` and `short_description` may be empty."
    test:
      - metadata_parser#req-13
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every `release_date` as an existing date in the form `YYYY-MM` or `YYYY-MM-DD`."
    documentation:
    test:
      - metadata_parser#req-14
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication marks exactly one version with `latest: true`."
    documentation:
    test:
      - metadata_parser#req-15
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication omits `latest` from every version that is not the latest."
    documentation:
    test:
      - metadata_parser#req-15/false
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication numbers its versions by semantic versioning."
    documentation: "The forms the compiler accepts, such as `1.0-draft`, are wider than semantic versioning until this is settled."
    test:
      - metadata_parser#req-16
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives no version a `url_suffix`."
    documentation: "The URL of a version is derived from `urn` and `version`."
    test:
      - metadata_parser#req-18
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication is released with a tag that names a version in `metadata.yml`."
    documentation:
    test:
      - metadata_parser#req-21
---

How to choose the number of a version is described in `chapters/versioning_and_change_documentation.md`.
