---
title: Chapters
description: |
  A publication that states no requirements is written in chapters, and does not look like something to conform to.
realises: [publication-compilation, reader-orientation]
conformance: EXTENSION
extension: publication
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
      - profiles#req-9
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication uses an obligation word in capitals only to bind GovStack bodies or the authors of publications."
    documentation: "The compiler checks reference architectures, which bind neither."
    test:
      - profiles#req-11
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has the content of its type, which its `urn` gives."
    documentation:
    select:
      min: 1
    options:
      - id:
        key: reference-architecture
        status: DRAFT
        level: OPTION
        observability: AUDITABLE
        mutability: EXTENSIBLE
        statement: "The publication describes an environment and the roles in it."
        documentation: "Evidence: the review of the Working Group."
        test:
      - id:
        key: guide
        status: DRAFT
        level: OPTION
        observability: AUDITABLE
        mutability: EXTENSIBLE
        statement: "The publication helps a reader implement a GovStack offering."
        documentation: "Evidence: the review of the Working Group."
        test:
      - id:
        key: terminology
        status: DRAFT
        level: OPTION
        observability: AUDITABLE
        mutability: EXTENSIBLE
        statement: "The publication defines terms that several publications share, or sets how terms are defined."
        documentation: "Evidence: the review of the Working Group."
        test:
      - id:
        key: process
        status: DRAFT
        level: OPTION
        observability: AUDITABLE
        mutability: EXTENSIBLE
        statement: "The publication sets how GovStack bodies work."
        documentation: "Evidence: the review of the Technical Committee."
        test:
---

This page applies to reference architectures, guides, terminologies and the GovStack Process. They inform readers, or govern how GovStack works, and no software is assessed against them. They follow this publication in their form only.

Their body is in `chapters/`, and is written freely. How `toc.yml` lists the chapters, and groups them into subsections, is described in [Repository and Compilation, *Table of Contents*](../../../core/functionalities/repository-and-compilation.md#table-of-contents).

## What each type contains

What a publication says is set outside this publication:

| Type | `urn` | Its content is described in |
|---|---|---|
| Reference architecture | `govstack:ra:*` | GovStack Process, *Reference Architectures* |
| Guide | `govstack:guide:*` | GovStack Process, *GovStack Guides* |
| Terminology | `govstack:terminology`, `govstack:terminology:*` | Crafting GovStack Terminologies (`govstack:terminology`) |
| GovStack Process | `govstack:process` | The GovStack Process itself (`govstack:process`) |

The type is one of the options of the last requirement of this page. The `urn` of the publication gives it, so there is no field to declare it.

## Obligation words

Words such as `MUST` and `SHALL`, in capitals, tell a reader that something is binding. The GovStack Process uses them to bind GovStack bodies, and Crafting GovStack Terminologies to bind authors. A reference architecture or a guide binds nobody: an obligation of a software solution belongs in a specification.
