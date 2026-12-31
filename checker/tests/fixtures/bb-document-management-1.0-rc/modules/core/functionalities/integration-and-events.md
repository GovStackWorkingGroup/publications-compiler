---
title: Integration and Events
description: |
  Services, process engines and other Building Blocks act on documents through agreed interfaces
  and learn when documents change, without polling.
realises: [integration]
conformance: CORE
requirements:
  - id: '52'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: REPLACEABLE
    statement: "The DMS delivers an event to each registered subscriber by webhook when a File is created, given a new Version, renamed, moved, deleted, restored or purged."
    documentation: |
      Extends govstack-cfr-architecture#req-14.
      Constraint: a failed delivery is retried.
      Safeguards: req-54 keeps File names and content out of events, and req-57 signs each delivery.
    api_operation_id:
    test:
  - id: '53'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS registers event subscriptions, filtered by Container and event kind, through its API."
    documentation: |
      The filter by document type is in *Records Processes* (req-103).
    api_operation_id:
    test:
  - id: '54'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS includes the event identifier, event kind, item identifier, Container identifier, actor identifier, timestamp and correlation identifier in each event, and leaves out the File name and content."
    api_operation_id:
    test:
  - id: '55'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS applies configured rules when a File enters a Container; a rule sets a metadata value, adds a tag or moves the File."
    api_operation_id:
    test:
  - id: '56'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: REPLACEABLE
    contract: "IETF RFC 4918"
    statement: "The DMS offers access to Containers and Files over WebDAV."
    documentation: |
      Constraint: WebDAV class 1 of IETF RFC 4918.
    api_operation_id:
    test:
  - id: '57'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS signs each event delivery so that the subscriber can verify its origin and integrity."
    documentation: |
      Condition: applies when the software solution offers events (req-52).
    api_operation_id:
    test:
---

## Introduction

The DMS is one component of a larger service system. Two kinds of process logic surround it: intra-system records processes, which run inside the DMS (*Records Processes*), and cross-system orchestration by the Workflow Building Block or another process engine. Events (req-52 to req-54, req-57) are the bridge to the second kind: a new upload can start a process elsewhere, which then calls the DMS back through its API.

req-54, which is RECOMMENDED, keeps the File name and content out of events, so that a subscriber must still pass Access Control to read a document.

req-56 names a standard interface that many software products already implement, which lowers the cost of integrating an existing software product.
