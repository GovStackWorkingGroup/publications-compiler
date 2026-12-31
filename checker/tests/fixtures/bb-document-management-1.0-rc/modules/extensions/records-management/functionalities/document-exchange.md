---
title: Inter-agency Document Exchange
description: |
  Administrations send records to each other in an agreed envelope through the Information
  Mediator, and register what they receive, instead of exchanging them by email.
realises: [exchange]
conformance: EXTENSION
extension: records-management
requirements:
  - id: '133'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: REPLACEABLE
    contract: "govstack:spec:bb:information-mediator"
    statement: "The DMS sends a Records Document with its metadata to another organisation's DMS in an agreed exchange envelope through the Information Mediator BB."
    documentation: |
      Constraint: this specification does not prescribe an envelope. The exchanging organisations agree on one.
    api_operation_id:
    test:
  - id: '134'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: REPLACEABLE
    contract: "govstack:spec:bb:information-mediator"
    statement: "The DMS receives Records Documents in the agreed exchange envelope and registers each with its sender and receiver."
    api_operation_id:
    test:
---

## Introduction

When one administration processes a document and returns it to another, both keep it as a record. Inter-agency Document Exchange lets the DMS of each send and receive records in an agreed envelope, carried over the Information Mediator Building Block. The envelope names at least the sending and receiving organisation or person.

Both requirements are RECOMMENDED, because no common envelope is specified yet. Administrations that exchange records agree on one.
