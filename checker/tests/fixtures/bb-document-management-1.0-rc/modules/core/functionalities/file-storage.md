---
title: File Storage
description: |
  Officials, citizens and services hand documents and files to the administration and get them
  back, under an identifier that never changes, with its earlier versions kept and nothing lost
  when a person leaves or the software product is replaced.
realises: [capture]
conformance: CORE
requirements:
  - id: '1'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS stores a File submitted through its API and returns a unique identifier."
    api_operation_id:
    test:
  - id: '2'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: IMMUTABLE
    statement: "The DMS returns the content of a File, byte for byte as submitted, when given its identifier."
    api_operation_id:
    test:
  - id: '3'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: IMMUTABLE
    statement: "The DMS keeps the identifier of a File or Container unchanged when it is renamed, moved, given a new Version or restored after deletion."
    api_operation_id:
    test:
  - id: '4'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS creates, renames, moves and deletes Containers through its API."
    api_operation_id:
    test:
  - id: '5'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS stores replaced content as a new Version under the same identifier."
    api_operation_id:
    test:
  - id: '6'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS lists the Versions of a File and returns the content of any retained Version."
    documentation: |
      Constraint: a Version is removed only on request of a caller with delete permission or under a configured Version policy.
    api_operation_id:
    test:
  - id: '7'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS rejects an upload that exceeds a configured maximum file size and states the limit in its error response."
    api_operation_id:
    test:
  - id: '8'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS keeps a deleted File or Container restorable for a configured period before purging it."
    documentation: |
      Replaces the rule of govstack-cfr-data#req-7 on hard deletion for this Building Block: the purge after the recovery period is routine, for data minimisation, where the cross-functional requirement permits hard deletion only when a regulation or a data subject request demands it.
      The deletion record of govstack-cfr-data#req-7, with actor, time and method, is inherited and covers each purge.
      Recoverable deletion is REQUIRED here, because a citizen's lost submission is costly to recover.
    api_operation_id:
    test:
  - id: '9'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "On an erasure request for a data subject from a caller holding the data subject permission, the DMS either purges the Files linked only to that data subject, with their Versions, extracted text and redacted copies, or pseudonymises them and blocks access to them, and returns, with the reason, the Files it neither purged nor pseudonymised."
    documentation: |
      Right to erasure. The data subject permission is the one of req-36; the link between a File and a data subject is the one of req-31.
      Pseudonymisation removes the data subject identifiers of req-31 and the identifying information in the metadata and, where the software solution can, in the content, and blocks all access to the File. The caller chooses purging or pseudonymisation in the request.
      Files linked to further data subjects, and Records Documents under a retention schedule or a legal hold, are not purged and are returned with the reason; pseudonymisation may still apply to them.
    api_operation_id:
    test:
  - id: '10'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS assigns each Container to an organisational unit or group with one or more managers, and keeps the Container and its contents manageable when a user account is removed."
    api_operation_id:
    test:
  - id: '11'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: REPLACEABLE
    statement: "The DMS exports a Container as a package that holds every File in its stored format with its identifier, Versions, metadata and folder structure, described by a documented JSON manifest."
    documentation: |
      Purpose: documents stay usable if the software product is switched off or replaced (exit-first strategy).
      The package serves as the archive download of a whole Container and as the JSON export of its metadata.
      Extends govstack-cfr-data#req-8.
    api_operation_id:
    test:
  - id: '12'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS lists the Containers and Files directly inside a Container."
    api_operation_id:
    test:
  - id: '13'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS deletes a File on request of a caller with delete permission."
    api_operation_id:
    test:
  - id: '14'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS lists the deleted Files and Containers that are still restorable and restores one on request, with its identifier, Versions and metadata."
    api_operation_id:
    test:
  - id: '15'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS restores a previous Version by storing its content as a new current Version."
    api_operation_id:
    test:
  - id: '16'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS rejects an upload whose media type, as detected from its content, is not on a configured allow-list."
    api_operation_id:
    test:
  - id: '17'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS accepts resumable uploads, so that an interrupted upload continues from the last byte received."
    documentation: |
      Constraint: the resumable upload protocol is defined with the Service API (`resources/api.yml`, from specification maturity 2). Until then, two conformant software solutions need not accept the same client.
    api_operation_id:
    test:
  - id: '18'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS rejects an upload that would exceed the storage quota configured for its Container and states the quota in its error response."
    documentation: |
      Constraint: a quota never causes a purge before the recovery period of req-8 ends.
    api_operation_id:
    test:
  - id: '19'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS deletes Files automatically when the expiry period configured for their Container has passed since their creation, unless they are marked as protected."
    documentation: |
      The deletion follows req-8. The protection mark is the one of req-20.
    api_operation_id:
    test:
  - id: '20'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS rejects the deletion and the automatic deletion of a File or Container that a manager of its Container has marked as protected, until the mark is removed."
    api_operation_id:
    test:
  - id: '21'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS passes each uploaded File to a configured malware scanner, withholds its content until the scan ends, and rejects or quarantines a File reported as infected."
    api_operation_id:
    test:
  - id: '22'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS rejects a replacement of content that names an expected current Version other than the actual one."
    documentation: |
      Prevents a lost update when two callers replace the content of one File at the same time (req-5).
    api_operation_id:
    test:
---

## Introduction

File Storage is the part of the DMS every other functionality relies on. A service application or an official submits a File, and the DMS returns an identifier that stays valid when the File is renamed, moved, given a new Version or restored. Replacing the content never overwrites it.

Files live in Containers, such as folders, team spaces or case files. A Container belongs to an organisational unit or group rather than to one person (req-10), so that documents survive staff changes. A whole Container can be exported as a package with its Files, their Versions and their metadata (req-11), so that documents stay usable whatever happens to the software solution.

Deletion is reversible for a configured period. Records Documents follow the stricter deletion rules of *Classification and Retention*. When a data subject asks for erasure, the DMS purges or pseudonymises the Files that concern only that person (req-9), using the link between Files and data subjects of *Metadata and Search* (req-31).

## Workflows

### A citizen's evidence is stored for a construction permit application

This workflow follows the construction permit example used throughout the specification. A citizen applies for a construction permit through the permit portal, a service application. The portal keeps each application's supporting documents in a Container of its own, and stores the site photo the citizen uploads. When the citizen later replaces the photo with a better scan, the File keeps its identifier and the first scan stays available as Version 1.

```mermaid
sequenceDiagram
  participant S as Service application
  participant D as DMS
  S->>D: Create Container for case (req-4)
  D-->>S: Container identifier
  S->>D: Upload site photo into the Container (req-1)
  D-->>S: File identifier, Version 1
  S->>D: Upload a better scan of the same photo (req-5)
  D-->>S: Same identifier, Version 2
```
