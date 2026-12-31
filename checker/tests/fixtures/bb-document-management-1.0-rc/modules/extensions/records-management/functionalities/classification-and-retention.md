---
title: Classification and Retention
description: |
  Each record belongs to a class of the organisation's classification scheme, which sets who may
  see it and how long it is kept, and records are destroyed or transferred only after an
  authorised decision.
realises: [retention, protection]
conformance: EXTENSION
extension: records-management
requirements:
  - id: '107'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS assigns each Records Document, in process or finalized, to one class of a hierarchical classification scheme."
    documentation: |
      The scheme follows local legal requirements and may have several levels, for example
      function, activity, record series and file.
    api_operation_id:
    test:
  - id: '108'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS applies the access rules defined on a class to every Records Document in that class."
    api_operation_id:
    test:
  - id: '109'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS applies to each Records Document the retention period, trigger event and disposition action of its class."
    api_operation_id:
    test:
  - id: '110'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS groups Records Documents into a records aggregation and rejects additions to the aggregation once it is closed."
    api_operation_id:
    test:
  - id: '111'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: IMMUTABLE
    statement: "The DMS rejects the deletion of a finalized Records Document other than through an approved disposition."
    api_operation_id:
    test:
  - id: '112'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS lists the Records Documents whose retention period has ended, for review."
    api_operation_id:
    test:
  - id: '113'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: IMMUTABLE
    statement: "The DMS performs a disposition action only after an authorised user approves it."
    api_operation_id:
    test:
  - id: '114'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS starts a retention period when it receives the trigger event through its API, such as the closure of a case."
    api_operation_id:
    test:
  - id: '115'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS places and lifts a legal hold on Records Documents and suspends their disposition while the hold applies."
    api_operation_id:
    test:
  - id: '116'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS keeps a disposition record with identifier, class, title, action, approver and date after destroying a Records Document."
    api_operation_id:
    test:
  - id: '117'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS destroys a Records Document only after two different authorised users approve the destruction."
    api_operation_id:
    test:
---

## Introduction

Classification ties each record to a class of the organisation's file plan (req-107). The class carries the access rules (req-108) and the retention schedule: the retention period, the event that starts it and the action at its end (req-109). A records aggregation, such as a case file, groups records whose retention starts together when the aggregation closes (req-110).

Nothing leaves the regime silently. A finalized record cannot be deleted outside an approved disposition (req-111); records due for disposition are listed for review (req-112); every disposition action needs an authorised approval (req-113). A legal hold suspends disposition (req-115), and a disposition record remains after destruction (req-116).

Transfer to an archive, which is one possible disposition action, is described in *Archival Preservation*.

## Workflows

### A closed construction permit case is kept, reviewed and destroyed

This workflow continues the construction permit example. When the permit office closes the case of an application, the permit portal tells the DMS through its API. The closure is the trigger event that starts the retention period of the case file, as set by its record class. When the period has passed, the DMS lists the records for review, and destroys them only after a records manager approves it, keeping a disposition record as proof.

```mermaid
sequenceDiagram
  participant S as Service application
  participant D as DMS
  participant M as Records manager
  S->>D: Case 2026-0412 closed (req-114)
  D-->>D: Start retention period of the case file (req-109, req-110)
  Note over D: Retention period passes
  D-->>M: Records due for review (req-112)
  M->>D: Approve destruction (req-113)
  D-->>D: Destroy, keep disposition record (req-116)
```
