---
title: Records Audit Trail
description: |
  Every action on a record, including views, approvals and signatures, can be traced to a person,
  or to an automated agent acting for one, and a time, in a trail that cannot be altered
  unnoticed.
realises: [accountability]
conformance: EXTENSION
extension: records-management
requirements:
  - id: '124'
    status: ACCEPTED
    level: REQUIRED
    observability: AUDITABLE
    mutability: EXTENSIBLE
    statement: "The DMS records each create, view, download, update, move, permission change, process step, approval, signature and deletion of a Records Document with the actor and a UTC timestamp."
    documentation: |
      Extends govstack-cfr-data#req-9. Conformance evidence a software provider produces: a sample activity log covering each listed action, and the configuration that enables it.
    api_operation_id:
    test:
  - id: '125'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS returns the activity history of a Records Document through its API to a caller entitled to see it."
    api_operation_id:
    test:
  - id: '126'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS records the reason for a permission change or a deletion when the caller supplies one."
    api_operation_id:
    test:
  - id: '127'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS exports activity records for a period in a machine-readable format."
    api_operation_id:
    test:
  - id: '128'
    status: ACCEPTED
    level: RECOMMENDED
    observability: AUDITABLE
    mutability: IMMUTABLE
    statement: "The DMS protects the activity trail of Records Documents against alteration, so that any change or deletion of an entry is detectable."
    documentation: |
      Conformance evidence a software provider produces: a description of the integrity mechanism, such as hash chaining or write-once storage, and a verification run.
    api_operation_id:
    test:
  - id: '129'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS records whether a person performed an action directly or an automated agent performed it on the person's behalf, and which agent."
    api_operation_id:
    test:
  - id: '130'
    status: ACCEPTED
    level: RECOMMENDED
    observability: AUDITABLE
    mutability: IMMUTABLE
    statement: "The DMS refuses an operation on a Records Document when it cannot write the activity record for that operation."
    documentation: |
      Conformance evidence a software provider produces: a description of how the operation and its activity record are written together, and a test that shows an operation is refused when logging fails.
    api_operation_id:
    test:
  - id: '131'
    status: ACCEPTED
    level: RECOMMENDED
    observability: AUDITABLE
    mutability: EXTENSIBLE
    statement: "The DMS keeps activity records for a configured period of at least twelve months."
    documentation: |
      Conformance evidence a software provider produces: the retention configuration of the activity trail.
    api_operation_id:
    test:
  - id: '132'
    status: ACCEPTED
    level: RECOMMENDED
    observability: AUDITABLE
    mutability: EXTENSIBLE
    statement: "The DMS identifies persons and documents in activity records by identifier, without names or document content."
    documentation: |
      Conformance evidence a software provider produces: the description of the fields of an activity record, and a sample of activity records covering each recorded action.
    api_operation_id:
    test:
---

## Introduction

The Records Audit Trail is the strict counterpart of *Collaboration History*. It records reads and downloads as well as changes (req-124), so that the DMS can show who saw a record, not only who changed it. It distinguishes actions of a person from actions of an automated agent acting for that person (req-129).

The RECOMMENDED requirements make the trail harder to dispute: protection against alteration (req-128), no operation without its record (req-130), a minimum retention (req-131) and identifiers instead of personal data (req-132). Security event logging stays with govstack-cfr-security#req-7.
