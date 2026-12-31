---
id: records-management
status: ACCEPTED
title: Records Management
description: A software solution that claims it manages Records Documents from declaration through predefined processes, finalization, classification and retention to disposition or archival transfer, with a complete audit trail.
requires: []
---

# Records Management (extension)

## Why choose this extension?

Choose Records Management when documents are evidence of what the administration decided and did. A record is edited only by the people assigned to each step of a predefined process, is fixed when the process ends, and changes afterwards only by adding traceable versions. It belongs to a class of the organisation's classification scheme, is kept as long as the law requires, and is then destroyed or transferred to an archive after an authorised decision. Every action on it, including who viewed it, is recorded.

The extension covers records management only. A software solution that claims it also meets the File Management core, which stores, versions, finds and protects every record.

## Example use cases

- **A construction permit decision.** Case officer A drafts the decision, structural engineer B adds the safety conditions, head of unit C approves it, and the decision is finalized and fixed.
- **Evidence received as submitted.** The application form an applicant submits is declared a finalized record on receipt.
- **Retention and disposition.** When the case is closed, the case file's retention period starts. When it ends, a records manager reviews the file and approves its destruction or its transfer to the archive.
- **Handover to the archive.** Records no longer in active use move to the organisational archive, and later go to the central archive as a transfer package with their metadata, process history and activity trail.
- **Exchange between administrations.** A ministry sends a signed decision to another agency through the Information Mediator, and the agency registers it as received.

## Functionalities

| Functionality | Realises | Description | REQUIRED | RECOMMENDED |
|---|---|---|---|---|
| [Records Capture](functionalities/records-capture.md) | Document Capture, Controlled Processing, Long-term Preservation | Documents that serve as evidence enter the records regime with a document type, a state and a fixed content once finalized, whether they start as an upload, a draft or a set of metadata fields. | 7 | 5 |
| [Records Processes](functionalities/records-processes.md) | Controlled Processing | A Records Document in process is edited, reviewed, approved and signed only by the people assigned to each step of a predefined process, in series or in parallel, and is finalized when the last step is completed. | 10 | 9 |
| [Classification and Retention](functionalities/classification-and-retention.md) | Retention and Disposition, Access Protection | Each record belongs to a class of the organisation's classification scheme, which sets who may see it and how long it is kept, and records are destroyed or transferred only after an authorised decision. | 7 | 4 |
| [Archival Preservation](functionalities/archival-preservation.md) | Long-term Preservation | Records stay authentic and readable for decades, move to an organisational archive when their active use ends, and are handed over to the central archive in a standard package with their context. | 1 | 5 |
| [Records Audit Trail](functionalities/records-audit-trail.md) | Accountability | Every action on a record, including views, approvals and signatures, can be traced to a person, or to an automated agent acting for one, and a time, in a trail that cannot be altered unnoticed. | 1 | 8 |
| [Inter-agency Document Exchange](functionalities/document-exchange.md) | Document Exchange | Administrations send records to each other in an agreed envelope through the Information Mediator, and register what they receive, instead of exchanging them by email. | 0 | 2 |
| **Total** | | | **26** | **33** |

```mermaid
flowchart LR
  Assignee(["Step assignee"])
  RM(["Records manager"])
  Engine[["Process engine or<br/>automated agent"]]
  OtherDMS[["Other administration's DMS"]]
  Archive[["Central government archive"]]

  subgraph Core["File Management core"]
    Storage["File Storage"]
    Integ["Integration and Events"]
  end
  subgraph Ext["Records Management"]
    RCap["Records Capture"]
    Proc["Records Processes"]
    Ret["Classification and Retention"]
    Pres["Archival Preservation"]
    Audit["Records Audit Trail"]
    Xch["Inter-agency Document Exchange"]
  end

  RCap --> Storage
  RCap --> Proc
  Proc --> Ret
  Ret --> Pres
  Proc --> Audit
  Proc --> Integ
  Assignee -- "edits, approves, signs" --> Proc
  RM -- "declares, classifies, approves disposition" --> Ret
  Engine -- "drives steps" --> Proc
  Xch -- "exchange envelope (Information Mediator)" --> OtherDMS
  Pres -- "transfer packages" --> Archive
```

*Figure: functionality map of the Records Management extension, with the core functionalities it builds on.*

## Actors relevant for testing

Testing this extension assumes the software solution meets the File Management core; the actors of the core are described in the core's introduction (`modules/core/introduction.md`).

| Actor | Kind | Role in tests | Functionalities |
|---|---|---|---|
| Step assignee | Person | Edits, reviews, approves or signs a record in process when the step is assigned to them; receives step notifications | Records Processes |
| Records manager | Person or system | Declares records, configures document types, classification schemes and retention schedules, places legal holds, approves disposition | Records Capture, Classification and Retention, Archival Preservation |
| Process engine or automated agent | System | Drives process steps through the Service API on a person's behalf | Records Processes, Records Audit Trail |
| Other administration's document management system | System | Sends and receives records in the exchange envelope through the Information Mediator | Inter-agency Document Exchange |
| Central government archive | System | Receives transfer packages and checks that they are complete and readable | Archival Preservation |

## Interfaces

The interfaces of the File Management core are described in the core's introduction (`modules/core/introduction.md`).

| Interface | Counterpart | Direction | Functionalities | Type | Contract defined in |
|---|---|---|---|---|---|
| Document Management API | Service application, records manager, process engine, automated agent | Inbound | All Records Management functionalities | Service API | This specification, `resources/api.yml` (from specification maturity 2) |
| Web interface | Step assignee | Both | Records Processes (req-94, req-100) | User interface | This specification |
| Records events | Event subscriber | Outbound | Records Processes (req-103) | Event | This specification |
| Exports | Administrator, security monitoring | Outbound | Records Audit Trail (req-127) | File | This specification |
| Records renditions and signature containers | Archive, e-Signature BB | Both | Records Capture (req-86, req-87) | File | ISO 19005 (PDF/A); ETSI EN 319 162-1 (ASiC) |
| Archival transfer packages | Central government archive | Outbound | Archival Preservation (req-118, req-120, req-121) | File | E-ARK SIP specification |
| Document exchange envelope | Other administration's document management system, through the Information Mediator | Outbound send, inbound receipt | Inter-agency Document Exchange | Consumed API | `govstack:spec:bb:information-mediator`; envelope specification to be agreed |
