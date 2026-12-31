---
title: Metadata and Search
description: |
  Documents carry the context a service needs, such as the case they belong to or the person they
  concern, and officials and services find them again by that context, by their content or by the
  person concerned.
realises: [capture, findability, protection]
conformance: CORE
requirements:
  - id: '23'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS returns for each File its identifier, name, parent Container, media type, size in bytes, creator, creation time, last modification time and current Version number."
    api_operation_id:
    test:
  - id: '24'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS stores, changes and removes custom metadata as key-value pairs with string values on a File, and returns them with it."
    documentation: |
      Typed values come with a metadata schema (req-28).
    api_operation_id:
    test:
  - id: '25'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS returns the Files and Containers whose name or system metadata match a query."
    documentation: |
      Constraint: a query supports at least an exact match per field, a substring match on the name, ranges on times and size, and paged results.
    api_operation_id:
    test:
  - id: '26'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS returns the Files that match a query on custom metadata values."
    api_operation_id:
    test:
  - id: '27'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS assigns tags from a managed vocabulary and filters items by tag."
    api_operation_id:
    test:
  - id: '28'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS validates custom metadata against a configured schema with typed and mandatory fields."
    documentation: |
      Extends govstack-cfr-data#req-5. In the Records Management extension, document types with typed and mandatory fields are REQUIRED (req-78).
    api_operation_id:
    test:
  - id: '29'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS searches the text content of Files."
    documentation: |
      The software provider declares the languages and scripts the search supports.
      A software solution MAY also search the Files inside compressed archives, such as ZIP files.
    api_operation_id:
    test:
  - id: '30'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: IMMUTABLE
    statement: "The DMS records the authenticated calling service and the correlation identifier of each upload as system metadata that callers cannot change."
    documentation: |
      Extends govstack-cfr-data#req-9.
    api_operation_id:
    test:
  - id: '31'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS records one or more data subject identifiers, each with its scheme, on a File."
    documentation: |
      The scheme names the kind of identifier, such as a national identity number or a reference of the service application.
    api_operation_id:
    test:
  - id: '32'
    status: ACCEPTED
    level: RECOMMENDED
    observability: AUDITABLE
    mutability: REPLACEABLE
    contract: "ISO 15836-1:2017"
    statement: "The DMS returns the metadata of an item mapped to the Dublin Core elements."
    documentation: |
      Conformance evidence a software provider produces: the table that maps the metadata fields of the DMS to the Dublin Core elements.
    api_operation_id:
    test:
  - id: '33'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS returns metadata values extracted from the content of an uploaded File as proposals marked with their origin, and stores a proposal as metadata only when a caller accepts it."
    documentation: |
      The origin names the analysis that produced the proposal, such as an extraction rule or a model.
      Safeguard: req-34 keeps the content inside the deployment during the analysis.
    api_operation_id:
    test:
  - id: '34'
    status: ACCEPTED
    level: RECOMMENDED
    observability: AUDITABLE
    mutability: EXTENSIBLE
    statement: "The DMS processes document content without sending it to a service outside the deployment unless an administrator enables that service."
    documentation: |
      Condition: applies when the software solution analyses document content.
      Conformance evidence a software provider produces: the architecture description of the components that analyse content, with their network destinations, and the configuration through which an administrator enables or disables external services.
    api_operation_id:
    test:
  - id: '35'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS searches text that it extracts by optical character recognition from scanned images and PDF files."
    documentation: |
      The software provider declares the languages and scripts the recognition supports.
    api_operation_id:
    test:
  - id: '36'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS lists all Files linked to a data subject for a caller holding the data subject permission."
    documentation: |
      Supports data subject access requests: one query returns every File that concerns a person, across Containers and cases.
      Constraint: the data subject permission is separate from read permission.
      The query is logged as an access decision under govstack-cfr-security#req-3.
    api_operation_id:
    test:
  - id: '37'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: REPLACEABLE
    statement: "The DMS returns a SHA-256 digest of the content of each Version."
    documentation: |
      A service application can verify an upload and later show that the content is unchanged. req-85 adds verification on request for finalized Versions.
    api_operation_id:
    test:
---

## Introduction

Metadata gives a document its context. The DMS keeps a fixed set of system metadata for every File (req-23) and lets services attach their own key-value pairs (req-24), such as an application number.

Data subject identifiers (req-31) tie documents to the people they concern, who are not necessarily their uploaders or owners. One query then answers a data subject access request (req-36), and the same link supports erasure requests (req-9, in *File Storage*).

Proposals for metadata (req-33) may come from automated analysis, including AI models. A proposal is stored only when a caller accepts it. req-34, which is RECOMMENDED, keeps content inside the deployment unless an administrator enables an outside service. Proposals for document types are in *Records Capture* (req-79).
