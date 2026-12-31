---
title: Records Capture
description: |
  Documents that serve as evidence enter the records regime with a document type, a state and a
  fixed content once finalized, whether they start as an upload, a draft or a set of metadata
  fields.
realises: [capture, controlled-processing, preservation]
conformance: EXTENSION
extension: records-management
requirements:
  - id: '76'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS declares a Static File or a Working Document a Records Document, either in process or finalized."
    api_operation_id:
    test:
  - id: '77'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS creates a Records Document of a document type from metadata fields alone, with Files as optional attachments."
    documentation: |
      A document is a structured set of information; files are optional.
    api_operation_id:
    test:
  - id: '78'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS defines document types with typed metadata fields, mandatory fields and a default records process."
    api_operation_id:
    test:
  - id: '79'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS proposes a document type for an uploaded File and assigns it only after a person confirms the proposal."
    api_operation_id:
    test:
  - id: '80'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS returns the document type and the state, in process or finalized, of each Records Document."
    api_operation_id:
    test:
  - id: '81'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: IMMUTABLE
    statement: "The DMS rejects any change to the content of a finalized Version."
    api_operation_id:
    test:
  - id: '82'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: IMMUTABLE
    statement: "The DMS adds a new Version to a finalized Records Document only through a predefined amendment process, and keeps earlier Versions unchanged and retrievable."
    documentation: |
      Implements integrity in the sense of ISO 15489-1:2016: an authorised addition after creation is explicitly indicated and traceable.
    api_operation_id:
    test:
  - id: '83'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: IMMUTABLE
    statement: "The DMS stores signed Files and their detached signatures unchanged and keeps them linked."
    documentation: |
      Creating and validating signatures is the e-Signature Building Block's job. A signature applied during a process should be added before finalization, so that the checksum of req-85 covers it.
    api_operation_id:
    test:
  - id: '84'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS changes the metadata of a finalized Records Document only for a caller with records-management permission who supplies a reason, and records that reason."
    api_operation_id:
    test:
  - id: '85'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: REPLACEABLE
    statement: "The DMS stores a SHA-256 checksum for each finalized Version and reports on request whether the content still matches it."
    api_operation_id:
    test:
  - id: '86'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: REPLACEABLE
    contract: "ISO 19005 (PDF/A)"
    statement: "The DMS produces an archival rendition in PDF/A at finalization and keeps the original alongside it."
    api_operation_id:
    test:
  - id: '87'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: REPLACEABLE
    contract: "ETSI EN 319 162-1 (ASiC)"
    statement: "The DMS lists the Files and the signer information inside an ASiC signature container without altering the container."
    documentation: |
      Purpose: retrieving information from signed containers.
    api_operation_id:
    test:
---

## Introduction

A Records Document is a Document created, received or maintained as evidence of an activity, decision or transaction, in pursuit of legal obligations or in the transaction of business (adapted from ISO 15489-1:2016, 3.14). Purpose, not finality, makes a record: a construction permit decision is a record from its first draft.

Records Capture brings items into that regime. A Static File or a Working Document is declared a record (req-76), either in process, when it still needs editing along a records process, or directly finalized, as with citizen evidence received as submitted. A record may also consist of metadata fields alone (req-77). Each record has a document type with typed fields and a default records process (req-78).

Once finalized, a Version never changes (req-81). Later changes add new Versions through an amendment process (req-82), which is how ISO 15489's integrity principle allows controlled additions.

## Workflows

### How an item becomes a Records Document

This is a generic workflow, not tied to one service. It shows the states an item can pass through. An item starts as an uploaded Static File or a newly created Working Document. Declaring it a record either places it in process, when it still has to pass a records process, or finalizes it at once, as with citizen evidence kept as submitted. A finalized Records Document changes only through an amendment, which adds a Version, until an approved disposition ends its life.

```mermaid
stateDiagram-v2
  direction LR
  [*] --> StaticFile: upload (req-1)
  [*] --> WorkingDocument: create (req-62)
  StaticFile --> InProcess: declare (req-76)
  WorkingDocument --> InProcess: declare (req-76)
  StaticFile --> Finalized: declare as final (req-76)
  InProcess --> Finalized: last step completed (req-96)
  Finalized --> InProcess: amendment adds a Version (req-82)
  Finalized --> Disposed: approved disposition (req-113)
  Disposed --> [*]
```
