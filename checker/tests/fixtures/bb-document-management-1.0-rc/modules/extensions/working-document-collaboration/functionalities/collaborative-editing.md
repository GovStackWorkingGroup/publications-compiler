---
title: Collaborative Editing
description: |
  Officials and invited partners draft and revise Working Documents together, at the same time and
  from any device, without exchanging copies by email.
realises: [co-authoring, exchange]
conformance: EXTENSION
extension: working-document-collaboration
requirements:
  - id: '62'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS creates a new, empty Working Document in common office formats."
    documentation: |
      The software provider declares the formats the software solution supports.
    api_operation_id:
    test:
  - id: '63'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS lets two or more users edit the same Working Document at the same time in a web browser, through a built-in or connected editor."
    documentation: |
      A connected editor MAY be attached through the Web Application Open Platform Interface (WOPI).
    api_operation_id:
    test:
  - id: '64'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS saves the result of a co-editing session as a new Version."
    api_operation_id:
    test:
  - id: '65'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS displays a preview of PDF, image and common office formats without downloading the File."
    documentation: |
      The software provider declares the formats the software solution supports.
    api_operation_id:
    test:
  - id: '66'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS synchronises Containers with desktop and mobile clients and applies the same permissions there as on the web."
    api_operation_id:
    test:
  - id: '67'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS lets a person without an account in the organisation edit a shared Working Document through a link or guest access."
    api_operation_id:
    test:
  - id: '68'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS creates a Working Document from a stored template."
    api_operation_id:
    test:
  - id: '69'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS locks a File for exclusive editing by one user and releases the lock on request or after a configured time-out."
    api_operation_id:
    test:
  - id: '70'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS attaches comments to a Working Document and returns them with author and UTC timestamp."
    api_operation_id:
    test:
  - id: '71'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS notifies the collaborators on a Working Document when it is changed or commented on."
    api_operation_id:
    test:
  - id: '72'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS shares a Container with a user at another organisation, who signs in with the account of their own organisation, without an account created in this DMS."
    documentation: |
      The protocol is not fixed. An example is Open Cloud Mesh (OCM).
    api_operation_id:
    test:
---

## Introduction

A Working Document is a Document still being created or revised, editable by several people at once without a mandatory process. Collaborative Editing provides what that needs: creation in common office formats (req-62), simultaneous editing in a browser (req-63), a new Version for every saved result (req-64), previews (req-65), synchronisation with desktop and mobile clients (req-66) and editing by guests (req-67).

Co-editing may be built in or provided by a connected office editor. The DMS remains responsible for storage, Versions and permissions.

Federated sharing (req-72), for example through Open Cloud Mesh, lets an organisation share with partners at other institutions while keeping the master copy.

## Workflows

### A briefing note is drafted by three officials

This is a generic workflow, not tied to one service. Official A creates a briefing note for the minister from a template and gives a colleague, official B, permission to write. Both edit the note in their browsers at the same time. The DMS saves the result of the session as a new Version, and tells A about B's changes. A third official joins in the same way.

```mermaid
sequenceDiagram
  participant A as Official A
  participant D as DMS
  participant B as Official B
  A->>D: Create Working Document from template (req-68)
  A->>D: Grant B write permission (req-38)
  A->>D: Edit in browser
  B->>D: Edit in browser at the same time (req-63)
  D-->>D: Save result as new Version (req-64)
  D-->>A: Notify of B's changes (req-71)
```
