---
title: Publication Metadata
description: |
  `metadata.yml` says what a publication is, who owns it and which versions it has.
realises: [publication-compilation, reader-orientation]
conformance: CORE
extension:
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `metadata.yml` that is a valid YAML map."
    documentation:
    test:
      - metadata_parser#req-1
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives its `name`, `abstract`, `repository`, `urn`, `owner_group` and `versions` in `metadata.yml`."
    documentation:
    test:
      - metadata_parser#req-2
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication uses no key in `metadata.yml` that the Specification Framework does not define."
    documentation:
    test:
      - metadata_parser#req-3
      - metadata_parser#req-19
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `name` that does not end with its publication type."
    documentation:
    test:
      - metadata_parser#req-4
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives its `repository` as an absolute `https` URL."
    documentation:
    test:
      - metadata_parser#req-5
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives as `repository` the repository it is compiled from."
    documentation:
    test:
      - metadata_parser#req-6
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives its `url`, when it has one, as an absolute `https` URL."
    documentation:
    test:
      - metadata_parser#req-5/url
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives a `url`, when it has one, whose path is the one derived from its `urn`."
    documentation:
    test:
      - metadata_parser#req-35
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives as `owner_group` the identifier of a Working Group or a team."
    documentation:
    test:
      - metadata_parser#req-10
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has an `owner_group` that is recorded in the GovStack Index."
    documentation:
    test:
      - profiles#req-5
---

The fields are described in `chapters/compiling_publications.md`, *metadata.yml*.
