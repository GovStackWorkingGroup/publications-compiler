---
title: Archival Preservation
description: |
  Records stay authentic and readable for decades, move to an organisational archive when their
  active use ends, and are handed over to the central archive in a standard package with their
  context.
realises: [preservation]
conformance: EXTENSION
extension: records-management
requirements:
  - id: '118'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS exports Records Documents with their metadata, process history and activity trail as a transfer package for an archive."
    api_operation_id:
    test:
  - id: '119'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS moves finalized Records Documents that are no longer in active use to an organisational archive with restricted access."
    api_operation_id:
    test:
  - id: '120'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: REPLACEABLE
    contract: "E-ARK Submission Information Package (SIP) Specification"
    statement: "The DMS produces transfer packages as E-ARK Submission Information Packages."
    api_operation_id:
    test:
  - id: '121'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS leaves out the metadata fields marked as not for transfer when it produces a transfer package."
    api_operation_id:
    test:
  - id: '122'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS verifies the checksums of finalized Versions at a configured interval and reports every mismatch."
    api_operation_id:
    test:
  - id: '123'
    status: ACCEPTED
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The DMS reports Records Documents stored in a format that an administrator has marked as at risk of obsolescence, with the target format configured for it."
    api_operation_id:
    test:
---

## Introduction

Archival Preservation covers the DMS's part in an archiving model with three phases: active use, the organisational archive and the central government archive.

Records whose active use has ended move to a restricted organisational archive (req-119). When the retention schedule says transfer, the DMS produces a transfer package with the records, their metadata, process history and activity trail (req-118), preferably in the E-ARK SIP format (req-120), leaving out fields not meant for the archive (req-121).

Between capture and transfer, the DMS keeps records readable and intact: periodic checksum verification (req-122) detects corruption, and format reports (req-123) show which records need migration before their format becomes obsolete. Operating the central archive itself is outside this specification.
