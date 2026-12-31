---
title: Authors
description: |
  The people who made a version of a publication are credited, each under one permanent identifier.
realises: [publication-compilation, reader-orientation]
conformance: CORE
extension:
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists at least one person in `authors.yml`."
    documentation:
    test:
      - authors_compiler#req-1
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every person a `name`, `roles` and a `urn`."
    documentation:
    test:
      - authors_compiler#req-2
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication identifies every person as `govstack:person:<id>`."
    documentation:
    test:
      - authors_compiler#req-4
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists every person once."
    documentation:
    test:
      - authors_compiler#req-5
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every person the identifier derived from their name."
    documentation:
    test:
      - authors_compiler#req-6
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives the `url` of a person, when it has one, as an absolute `https` URL."
    documentation:
    test:
      - authors_compiler#req-7
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication uses no key in `authors.yml` that the Specification Framework does not define."
    documentation:
    test:
      - authors_compiler#req-8
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every person one or more of the roles `Author`, `Editor`, `Contributor` and `Reviewer`."
    documentation:
    test:
      - authors_compiler#req-18
---

The fields are described in `chapters/compiling_publications.md`, *authors.yml*.
