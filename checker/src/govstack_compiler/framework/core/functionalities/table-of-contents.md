---
title: Table of Contents
description: |
  `toc.yml` decides which pages of a publication are rendered, and in which order.
realises: [publication-compilation, reader-orientation]
conformance: CORE
extension:
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `toc.yml` with a `toc` key that holds a map of sections."
    documentation:
    test:
      - toc_parser#req-1
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists only the sections of its type, in their order."
    documentation:
    test:
      - toc_parser#req-2
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists at least one page under `introduction`."
    documentation:
    test:
      - toc_parser#req-17
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists at least one page in its body."
    documentation:
    test:
      - toc_parser#req-18
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists only files and folders that exist."
    documentation:
    test:
      - toc_parser#req-3
      - toc_parser#req-13
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists every page once."
    documentation:
    test:
      - toc_parser#req-20
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists only paths inside the folder of their section."
    documentation:
    test:
      - toc_parser#req-21
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists as pages only Markdown files, folders, and `terminology.yml` and `references.yml` under `introduction`."
    documentation:
    test:
      - toc_parser#req-15
      - toc_parser#req-16
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists every file of its `introduction/`, its body and `resources/`, one by one or by folder."
    documentation:
    test:
      - toc_parser#req-5
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication groups pages into subsections only in its body, one level deep."
    documentation:
    test:
      - toc_parser#req-7
      - toc_parser#req-8
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every subsection a title and at least one page."
    documentation:
    test:
      - toc_parser#req-9
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives no two subsections of `chapters` the same title."
    documentation:
    test:
      - toc_parser#req-10
---

The format is described in `chapters/compiling_publications.md`, *toc.yml*.
