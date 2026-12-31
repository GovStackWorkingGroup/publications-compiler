---
title: File Sharing
description: |
  Documents reach citizens and partners in a controlled way: handed out or collected through
  links, withdrawn when no longer needed, and released as redacted copies.
realises: [exchange, protection]
conformance: CORE
requirements:
  - id: '47'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS creates a link that gives read access to one File or Container until an expiry date, when one is set."
    documentation: |
      Safeguards: a password on the link (req-48) and revocation (req-50).
    api_operation_id:
    test:
  - id: '48'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS requires the password set on a share link before it grants access through that link."
    api_operation_id:
    test:
  - id: '49'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS creates an upload-only link with an expiry date through which a recipient adds Files to a Container without seeing its contents."
    documentation: |
      Safeguard: revocation (req-50).
    api_operation_id:
    test:
  - id: '50'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: IMMUTABLE
    statement: "The DMS revokes a Share so that every later request through it is refused."
    documentation: |
      Condition: applies when the software solution offers any Share.
    api_operation_id:
    test:
  - id: '51'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS produces a copy of a PDF File in which the areas a user selects are removed from the image, the text layer and the embedded metadata, links the copy to the original, and keeps the original unchanged."
    documentation: |
      Data minimisation by redaction.
    api_operation_id:
    test:
---

## Introduction

File Sharing covers the ways an item leaves its Container's normal permissions without a grant to a named user: links that hand out a document (req-47, req-48) or collect documents (req-49), and redacted copies (req-51). A Share can be revoked (req-50); like every requirement of this functionality, revocation is RECOMMENDED.

The links serve citizen-facing cases: a permit handed out for download, or evidence collected from an applicant without a portal account. Where the service application authenticates the citizen and streams the File itself, neither is needed.

Sharing with named users and groups is a grant under *Access Control* (req-38). Co-editing with external partners and federated sharing between organisations are in the Working Document Collaboration extension.
