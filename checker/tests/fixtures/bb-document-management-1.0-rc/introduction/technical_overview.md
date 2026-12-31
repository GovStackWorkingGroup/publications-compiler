---
title: Technical Overview
---

# Technical Overview

## Market assessment

The Working Group looked at four types of software that governments use, or could use, to manage the documents of their services and administrations.

| Software type | What it does |
|---|---|
| File synchronisation and sharing platforms | Storing files with versions, synchronising them to desktop and mobile devices, sharing with named people and through links, simultaneous editing through a connected office editor, federated sharing between institutions |
| Enterprise content and records management systems | Document types with typed metadata, documents made of metadata alone, workflows with serial and parallel steps, classification and retention, legal holds, detailed audit trails, archival transfer, exchange of documents between administrations |
| Single-purpose public service applications | Collecting and checking the documents citizens submit for one procedure, deleting them when no longer needed, and telling the account holder apart from the persons the documents concern |
| Office editors connected to a document store | Simultaneous editing of office documents in the browser |

The functionalities follow from this comparison:

- **What every document store has in common** became the File Management core: storing files under stable identifiers with versions, metadata and search, permissions, sharing, integration and reporting. Software products of the first two types can meet it.
- **What distinguishes file synchronisation and sharing platforms** became the Working Document Collaboration extension: collaborative editing and its history.
- **What distinguishes records management systems** became the Records Management extension: records capture, records processes, classification and retention, archival preservation, the records audit trail, and exchange between administrations. The extension also takes in obligations from records law and standards, such as ISO 15489-1 and the three archiving phases of active use, organisational archive and central government archive.
- **Single-purpose public service applications** contributed requirements rather than a module. They showed that documents must be linked to the persons they concern separately from their uploader (req-31, req-36), and that data minimisation can call for automatic deletion (req-19).

Functionalities a reader might expect but that are placed elsewhere: orchestrating processes across systems (Workflow Building Block), creating and validating electronic signatures (e-Signature Building Block), generating documents from data (the service application), publishing documents on public websites (a Content Management System Building Block), holding credentials for citizens (Wallet Building Block), and operating the central government archive (the adopting government). See the scope for their owners.

## Core and extensions

The specification has three modules: the File Management core and two extensions.

| Module | Conformance | Functionalities | Requires | Suited to |
|---|---|---|---|---|
| [File Management](../modules/core/introduction.md) | Core | File Storage, Metadata and Search, Access Control, File Sharing, Integration and Events, Usage Reporting | | Every conformant software solution: it keeps the supporting documents and produced files of government services, finds them again and protects them |
| [Working Document Collaboration](../modules/extensions/working-document-collaboration/introduction.md) (`ACCEPTED`) | Extension | Collaborative Editing, Collaboration History | | Software solutions where officials and partners draft documents together |
| [Records Management](../modules/extensions/records-management/introduction.md) (`ACCEPTED`) | Extension | Records Capture, Records Processes, Classification and Retention, Archival Preservation, Records Audit Trail, Inter-agency Document Exchange | | Software solutions that manage documents as evidence, from guided editing to retention and archiving |

**The core stands alone.** A software solution that meets only the File Management core keeps the documents of government services under stable identifiers with their versions and metadata, finds them again, controls who may reach them, shares them through links and tells other systems when they change. That is what every surveyed document store does, and it is enough for most service applications that handle supporting documents.

**Why the extensions are not core.** Each extension covers something that some conformant software products legitimately lack. Many document stores offer no simultaneous editing, and an administration that only keeps supporting documents does not need it: Working Document Collaboration is therefore an extension. Records processes, classification schemes, retention and archival transfer are the domain of records management systems, and file synchronisation and sharing platforms do not offer them: Records Management is therefore an extension. Neither extension requires the other.

Every conformant software solution meets the File Management core. It may also claim one or both extensions, and then meets every REQUIRED requirement of each extension it claims. The extensions cover only what they add; they do not repeat the core. Both extensions are `ACCEPTED` in this release candidate, and can be claimed once version 1.0 is published. Each module is described in its introduction, with why to choose it, example use cases, its functionalities and functionality map, the actors relevant for testing and its interfaces.

### What a conformance claim looks like

The claims below show what software solutions of each kind can state once version 1.0 is published.

| Software solution | Claim |
|---|---|
| A file synchronisation and sharing platform with a connected office editor | Document Management 1.0: core, Working Document Collaboration |
| An enterprise content and records management system | Document Management 1.0: core, Records Management |
| An enterprise content and records management system with simultaneous editing in the browser | Document Management 1.0: core, Working Document Collaboration, Records Management |
| A document store used only by service applications through its API | Document Management 1.0: core. No extension |
| A single-purpose public service application that collects the documents of one procedure | Fails the core: it does not grant permissions to users, groups and service identities (req-38), and does not assign Containers to organisational units (req-10) |
| An office editor without its own document store | Fails the core: it does not store Files under an identifier (req-1) |

### How the core and extensions divide the capabilities

| Capability | File Management (core) | Working Document Collaboration | Records Management |
|---|---|---|---|
| Document Capture | File Storage, Metadata and Search | | Records Capture |
| Collaborative Authoring | | Collaborative Editing, Collaboration History | |
| Controlled Processing | | | Records Capture, Records Processes |
| Document Exchange | File Sharing | Collaborative Editing | Inter-agency Document Exchange |
| Retention and Disposition | | | Classification and Retention |
| Long-term Preservation | | | Records Capture, Archival Preservation |
| Document Findability | Metadata and Search | | |
| Access Protection | Metadata and Search, Access Control, File Sharing | | Classification and Retention |
| Accountability | Usage Reporting | Collaboration History | Records Audit Trail |
| Service Integration | Integration and Events | | |

Where a capability spans several modules, the extensions add to the core as follows. For **Document Capture**, Records Management adds declaration as a record, document types and fixed content after finalization. For **Document Exchange**, Working Document Collaboration adds guest editing and federated sharing, and Records Management adds exchange between administrations. For **Access Protection**, Records Management adds access rules per record class. For **Accountability**, Working Document Collaboration adds the history of Working Documents, and Records Management the tamper-evident audit trail of Records Documents.

Collaborative Authoring is provided only by Working Document Collaboration. Controlled Processing, Retention and Disposition, and Long-term Preservation are provided only by Records Management.
