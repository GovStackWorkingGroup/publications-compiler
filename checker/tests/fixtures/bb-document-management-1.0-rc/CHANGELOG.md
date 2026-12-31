---
title: Changelog
---

# Changelog

## 1.0-rc, release candidate for public review

### Changed

- **Requirement numbers.** Each of the 134 requirements has a number in its `id` field in place of its working label, in one sequence in the order of `toc.yml`. The numbers become permanent with version 1.0. Text and diagrams cite them as `req-1`. The table below maps the labels. Entries of earlier drafts further down keep the labels.
- **Status.** All requirements and both extensions moved from `DRAFT` to `ACCEPTED`. They become `PUBLISHED` with version 1.0.
- Wording of statements, without a change of intent: req-63 says "two or more users" instead of "several users".
- req-62 and req-65: the software provider declares the office formats the software solution supports, because "common office formats" alone cannot be assessed.
- The standard a requirement depends on is named in its `contract` field instead of a note in its documentation: req-32 (ISO 15836-1), req-56 (IETF RFC 4918), req-86 (ISO 19005), req-87 (ETSI EN 319 162-1), req-120 (E-ARK SIP) and req-134 (Information Mediator Building Block).
- Notes on open questions and on earlier drafts are gone from the requirements. req-9 states the rule as drafted: Files under a retention schedule or a legal hold are not purged on an erasure request. req-133 states that the exchanging organisations agree on the envelope.
- Purpose and core introduction: they no longer say that software solutions can be exchanged through a common interface. That needs the API contract of specification maturity 2.
- Scope: added the boundary of the Building Block, how it is assessed, and where change requests go. *Not covered* names the partner organisation's system in federated sharing and the envelope for document exchange.
- Federated sharing names Open Cloud Mesh as an example everywhere, as req-72 does.
- Terminology follows the rules of GovStack Terminologies: definitions are single phrases, and explanations are notes. Added *document management system* (DMS). *user* and *data subject* cite the GovStack Common Terminology they narrow.
- References: editions and addresses added; Open Cloud Mesh points to the current IETF working group draft; added the standard for SHA-256.
- `metadata.yml`: version 1.0-rc, and the repository under its current name.
- Headings in functionality files start at the second level, as in `bb-template`.

### Added

- `RELEASE_NOTES.md`, the names in `authors.yml`, and the files `bb-template` asks for: `.github/`, `ADR/` and `assets/`.
- The central government archive as an actor relevant for testing Records Management.

### Removed

- `resources/reference-software.md` and `resources/open-questions.md`.
- A sentence in Collaborative Editing on starting a Working Document from a record, whose requirement was removed in v0.7.

### Working labels and requirement numbers

| Functionality | Working label → number |
|---|---|
| File Storage | STO-1 → 1, STO-2 → 2, STO-3 → 3, STO-4 → 4, STO-5 → 5, STO-6 → 6, STO-7 → 7, STO-8 → 8, MET-17 → 9, STO-9 → 10, STO-10 → 11, STO-20 → 12, STO-22 → 13, STO-23 → 14, STO-11 → 15, STO-12 → 16, STO-13 → 17, STO-14 → 18, STO-16 → 19, STO-18 → 20, STO-24 → 21, STO-25 → 22 |
| Metadata and Search | MET-1 → 23, MET-2 → 24, MET-3 → 25, MET-4 → 26, MET-5 → 27, MET-6 → 28, MET-7 → 29, MET-10 → 30, MET-11 → 31, MET-13 → 32, MET-14 → 33, MET-16 → 34, MET-18 → 35, MET-19 → 36, MET-20 → 37 |
| Access Control | ACC-1 → 38, ACC-2 → 39, ACC-3 → 40, ACC-4 → 41, ACC-5 → 42, ACC-6 → 43, ACC-7 → 44, ACC-17 → 45, ACC-18 → 46 |
| File Sharing | ACC-8 → 47, ACC-9 → 48, ACC-10 → 49, ACC-11 → 50, ACC-16 → 51 |
| Integration and Events | INT-1 → 52, INT-2 → 53, INT-3 → 54, INT-4 → 55, INT-5 → 56, INT-7 → 57 |
| Usage Reporting | RPT-1 → 58, RPT-2 → 59, RPT-4 → 60, RPT-5 → 61 |
| Collaborative Editing | WRK-1 → 62, WRK-2 → 63, WRK-3 → 64, WRK-4 → 65, WRK-5 → 66, WRK-6 → 67, WRK-7 → 68, WRK-8 → 69, WRK-9 → 70, WRK-10 → 71, WRK-11 → 72 |
| Collaboration History | WRK-14 → 73, WRK-15 → 74, WRK-16 → 75 |
| Records Capture | REC-1 → 76, REC-2 → 77, REC-3 → 78, MET-15 → 79, REC-4 → 80, REC-5 → 81, REC-6 → 82, REC-7 → 83, REC-8 → 84, REC-9 → 85, REC-10 → 86, REC-11 → 87 |
| Records Processes | PRC-1 → 88, PRC-2 → 89, PRC-3 → 90, PRC-4 → 91, PRC-5 → 92, PRC-6 → 93, PRC-7 → 94, PRC-8 → 95, PRC-9 → 96, PRC-10 → 97, PRC-11 → 98, STO-17 → 99, PRC-12 → 100, PRC-13 → 101, PRC-14 → 102, PRC-15 → 103, PRC-16 → 104, PRC-19 → 105, PRC-20 → 106 |
| Classification and Retention | RET-1 → 107, RET-2 → 108, RET-3 → 109, RET-4 → 110, RET-5 → 111, RET-6 → 112, RET-7 → 113, RET-9 → 114, RET-10 → 115, RET-11 → 116, RET-15 → 117 |
| Archival Preservation | RET-8 → 118, RET-12 → 119, RET-13 → 120, RET-14 → 121, RET-16 → 122, RET-17 → 123 |
| Records Audit Trail | ACT-1 → 124, ACT-2 → 125, ACT-3 → 126, ACT-4 → 127, ACT-5 → 128, ACT-6 → 129, ACT-7 → 130, ACT-9 → 131, ACT-10 → 132 |
| Inter-agency Document Exchange | XCH-1 → 133, XCH-2 → 134 |

## Draft v0.7, module layout of the Specification Framework

Based on v0.5; the API trial of v0.6 is not carried over, and the specification stays at specification maturity 1.

### Changed

- **Folder structure** follows the Specification Framework (`development` branch): `modules/core/` and `modules/extensions/<id>/`, each with an `introduction.md` and a `functionalities/` folder. The folders `requirements/` and `conformance-modules/` are gone; the module pages are now the modules' introductions.
- **"Conformance modules" renamed "modules"** throughout. `metadata.yml` no longer lists the modules; each extension is declared in the front matter of its introduction (`id`, `status: DRAFT`, `title`, `description`, `requires`). The core introduction has a `title` and a `description`.
- Functionality files carry `conformance` (`CORE` or `EXTENSION`) and `extension` again, matching their folder.
- `introduction/technical-overview.md` renamed `technical_overview.md`, and restructured into *Market assessment* and *Core and extensions*, with *What a conformance claim looks like* and *How the core and extensions divide the capabilities*. The functionalities table and the functionality map moved into the module introductions, one map per module.
- Module introductions: *What the core guarantees* and *Why choose this extension?* replace *Why choose this conformance module?*; the functionalities table shows what each functionality realises and its description, followed by a functionality map.
- `introduction/references.yml` replaced by `references.md`, in the style of the Chicago Manual of Style, with the GovStack publications the text cites.
- `terminology.yml` in the format of GovStack Terminologies (`terms` with `term`, `definition`, `urn`, `origin`, `source`, `notes`, `related`). "Conformance module" became "module".
- Body chapter *Description* of every functionality file renamed *Introduction*.
- Each workflow has a heading and a short explanation: the construction permit example for File Storage, Classification and Retention, Records Processes and Issued Document Access, a generic example for Records Capture and Collaborative Editing. "Building permit" became "construction permit" everywhere, so that the specification uses one running example.
- Scope: both extensions are named as `DRAFT` and not yet claimable.
- MET-17 (erasure request for a data subject) moved from *Metadata and Search* to *File Storage*, next to purging (STO-8), and offers pseudonymisation with blocked access as an alternative to purging, as in the first functionality list of the Working Group.
- `metadata.yml`: version 0.7-draft and `maturity: 1`.

### Added

- `mutability` on all requirements: 14 `IMMUTABLE`, 15 `REPLACEABLE`, 113 `EXTENSIBLE`.
- ACT-10, which is `AUDITABLE`, lists the evidence a software provider produces, as maturity 1 requires.
- Terminology: a Static File can be opened for co-editing without making a copy, and then becomes a Working Document under the same identifier (answer to the open question).

### Removed

- The `interaction` classifier of all requirements: it is optional at specification maturity 1 (Specification Framework, branch `feat/maturity`). Every requirement keeps the mandatory `level`, `observability` and `mutability`. The open question on the interaction type of WRK-5 is gone with it.
- The functionality *Issued Document Access* (DOC-1 to DOC-8) of the Records Management extension, with its mentions in the purpose, scope, technical overview, terminology (*issued document*), the extension's introduction and the open questions. It is proposed again in a separate pull request.
- The leftover files `introduction/technical-overview.md` and `introduction/references.yml`, replaced by `technical_overview.md` and `references.md`.
- *Data structures* draft chapters of all functionality files.
- Every reference to `govstack:ra:credentials` and to Domain Reference Architectures: the statement that none exists for document and records management, the Credentials Reference Architecture paragraph in the purpose and the relationship in the scope, the reference in *Covered* and *Not covered*, the label in the purpose diagram, and the mention of the Trust Framework Reference Architecture in DOC-5.
- Issued Document Access: the note that all its requirements are RECOMMENDED for now.
- Eight RECOMMENDED requirements that cover niche use cases: MET-8 (search within one character edit), ACT-8 (syslog export), STO-19 (second manager approves an early purge), PRC-17 (automated agent completes an approve or sign step after confirmation), PRC-18 (step assigned to the starter's manager), ACC-15 (time-limited override of access rules), WRK-12 (Working Document derived from a Records Document) and DOC-9 (private Container for each data subject).
- References: MoReq2010, ISO 16175-1:2020, and IETF RFC 5424 (Syslog), which no requirement cites after ACT-8 was removed.

### Fixed

- Federated sharing through Open Cloud Mesh is WRK-11, not WRK-12, in the introduction of Collaborative Editing, the interfaces of the extension and the reference software.

## Draft v0.5, second review of the File Management core

Applies the decisions of the second review, which looked for statements that can go, and renames two functionalities.

- Functionalities renamed: Document Storage is now File Storage (`requirements/file-storage.md`) and Document Sharing is now File Sharing (`requirements/file-sharing.md`), because the core manages Files and Containers. The interface *Document events* is now *File events*. Capability names and the name of the Building Block are unchanged.
- Terminology: the entry *Document* notes that only the capitalised term is the defined one.

| Change | Labels |
|---|---|
| Removed | ACC-14 (attribute-based access), RPT-3 (inactive Files) |
| Turned into a Constraint of STO-6 | STO-21 (Version removal), which thereby becomes part of a REQUIRED requirement |
| Clause removed because a cross-functional requirement already states it | STO-8 (deletion record, govstack-cfr-data#req-7), MET-6 (error naming the field, govstack-cfr-data#req-5), MET-19 and ACC-15 (logging, govstack-cfr-security#req-3), ACC-7 (identity provider, govstack-cfr-security#req-3), MET-1 and INT-3 (UTC, govstack-cfr-data#req-2) |
| Clause removed because ACC-4 already states it | MET-3, INT-2 |
| One interaction type per requirement | INT-1 keeps event delivery, with retry as a Constraint; INT-2 now registers subscriptions through the API; ACC-9 is of type USER_INTERFACE |

- Module page: the actor and the interface *Identity provider* are removed, because identity is inherited from the cross-functional requirements.
- *Data structures* of File Storage no longer repeats the fields of a File; they are listed in *Metadata and Search*.
- Descriptions of File Storage, Metadata and Search, Access Control and Usage Reporting no longer list the requirements label by label.

## Draft v0.5, review of the File Management core

Applies the decisions of the per-requirement review of the File Management core. The extensions change only where a requirement moved into them.

- The core knows Files and Containers only. Statements say File; *item* is defined as a File or a Container; Documents enter with the Records Management extension.
- *Expiry period* replaces *retention period* in the core (STO-16). Retention stays a term of the Records Management extension.
- Terminology: added item, caller, user, recipient, manager, share permission and expiry period. "Authorised" and "designated" users are replaced by a named permission or by the manager of a Container.

| Change | Labels |
|---|---|
| Reworded | STO-2, STO-3, STO-8 to STO-12, STO-14, STO-16, STO-18, STO-19, MET-1 to MET-4, MET-6, MET-8, MET-10, MET-14, MET-16, MET-17, ACC-1 to ACC-4, ACC-7, ACC-8, ACC-10, ACC-11, ACC-14 to ACC-16, INT-1 to INT-4, RPT-2 to RPT-4 |
| Documentation only | STO-6, STO-13, MET-13 (now AUDITABLE), INT-5, RPT-1 |
| Split | STO-4 into STO-4 and STO-20 (listing the contents of a Container); MET-7 into MET-7 and MET-18 (optical character recognition); MET-11 into MET-11 and MET-19 (listing the Files of a data subject) |
| New, REQUIRED | STO-22 (deleting a File), STO-23 (listing and restoring deleted items) |
| New, RECOMMENDED | STO-21 (Version removal), STO-24 (malware scan), STO-25 (conditional replacement), MET-20 (SHA-256 digest), ACC-17 (permissions of a moved item), ACC-18 (sensitivity classification), INT-7 (signed event deliveries) |
| Merged and removed | STO-15 and MET-12 into STO-10; ACC-12 into ACC-1 |
| Removed | MET-9 (named as an option in MET-7), ACC-13, INT-6 (CMIS, now named in the reference software) |
| Moved to the Records Management extension | STO-17 to Records Processes; MET-15 to Records Capture; the document type filter of INT-2 to PRC-15 |
| Parked for the Working Group | STO-1, see the open questions |

- Module page: reworded *Why choose this conformance module?* and the first use case, added the actors Official and Identity provider and the interfaces Share page and Identity provider, removed CMIS.
- Functionality descriptions no longer state RECOMMENDED behaviour as a guarantee.
- Metadata fields are of three kinds: system, reserved and custom.

## Draft v0.5 (test branch)

- Conformance profiles replaced by conformance modules: the File Management core and the Working Document Collaboration and Records Management extensions.
- The extensions no longer include the File Management core in their scope, as in v0.3: every conformant software solution meets the core and may claim one or both extensions.
- Folder `conformance-profiles` renamed `conformance-modules`. The extension pages list only their own functionalities, actors and interfaces, and refer to the core page for the rest. "Why choose this profile?" became "Why choose this conformance module?".
- `metadata.yml`: `conformance_profiles` replaced by `conformance_modules`, each with a `type` (`CORE` or `EXTENSION`) instead of `includes`. Version set to 0.5-draft.
- Technical overview: the functionalities table names one conformance module per functionality, and the section *Conformance profiles* became *Conformance modules*.
- Purpose, scope, requirement documentation, reference software and open questions use core and extension again.
- Terminology: added conformance module, core and extension.


## Draft v0.4 (test branch)

- Core and extensions replaced by three conformance profiles: File Management (formerly the core), Working Document Collaboration and Records Management. The latter two include File Management. Their scope is unchanged.
- `metadata.yml`: `extensions` replaced by `conformance_profiles`, each with `includes` and the list of its functionalities.
- New folder `conformance-profiles` with one file per profile: why choose it, example use cases, functionalities, actors relevant for testing, interfaces.
- `introduction/overview.md` renamed `introduction/technical-overview.md` and moved after the scope in `toc.yml`. The chapter *Building Block Software* became *Market assessment*, with the former boundary description as its last section. *Core and extensions* became *Conformance profiles*. The actors and interfaces tables moved to the profile files.
- Functionalities table: column *Conformance* became *Conformance profiles*.
- `conformance` and `extension` fields removed from all functionality files.
- "system under test" replaced by "Building Block Software"; product and solution now always read "software product" and "software solution".
- `toc.yml`: fixed the entry for `reference-software.md`, which still pointed to `reference-products.md`.


## Draft v3

### Structure

- Rewritten in the layout of `bb-template` (beta/2.0) and the model of the Specification Framework pull request #1: capabilities in `metadata.yml`, one file per functionality in `requirements/`, a core and two extensions.
- Ten capabilities declared along the document lifecycle. Each functionality names the capabilities it realises.
- The three key functionalities of draft v2 became fifteen functionalities:

| Draft v2 | Draft v3 functionality | Conformance |
|---|---|---|
| KF1 File Management, storage and versions | Document Storage | Core |
| KF1, metadata and search | Metadata and Search | Core |
| KF1, access control and sharing | Access Control; Document Sharing | Core |
| KF1, integration | Integration and Events | Core |
| (new) | Usage Reporting | Core |
| KF2 Working Document Collaboration, editing and sharing | Collaborative Editing | Working Document Collaboration extension |
| KF2, activity history | Collaboration History | Working Document Collaboration extension |
| KF3 Records Management, records and their states | Records Capture | Records Management extension |
| KF3, records processes | Records Processes | Records Management extension |
| KF3, classification, retention and disposition | Classification and Retention; Archival Preservation | Records Management extension |
| KF3, activity trail | Records Audit Trail | Records Management extension |
| KF3, document exchange between organisations | Inter-agency Document Exchange | Records Management extension |
| KF3, issued documents for document wallets | Issued Document Access | Records Management extension |

### Requirement labels

All working labels of draft v2 are kept. They moved as follows:

| Labels | Now in |
|---|---|
| STO-1 to STO-16 | Document Storage |
| MET-1 to MET-12 | Metadata and Search |
| ACC-1 to ACC-7 | Access Control |
| ACC-8 to ACC-13 | Document Sharing |
| INT-1 to INT-4 | Integration and Events |
| WRK-1 to WRK-13 | Collaborative Editing |
| WRK-14 to WRK-16 | Collaboration History |
| REC-1 to REC-10 | Records Capture |
| PRC-1 to PRC-17 | Records Processes |
| RET-1 to RET-7, RET-9 to RET-11 | Classification and Retention |
| RET-8, RET-12 to RET-14 | Archival Preservation |
| ACT-1 to ACT-6 | Records Audit Trail |
| XCH-1, XCH-2 | Inter-agency Document Exchange |
| DOC-1 to DOC-9 | Issued Document Access |

### New requirements, all RECOMMENDED

Taken from the first write-up in `bb-file-management/spec/4-key-digital-functionalities.md`:

| Label | Subject |
|---|---|
| STO-17 | Major and minor Version labels |
| STO-18 | Protection mark against deletion |
| STO-19 | Second approval before an early purge |
| MET-13 | Metadata as Dublin Core elements |
| MET-14, MET-15 | Proposed metadata and document type, confirmed by a person |
| MET-16 | No content sent outside the deployment for analysis |
| MET-17 | Erasure or pseudonymisation on a data subject's request |
| ACC-14 | Attribute-based access |
| ACC-15 | Recorded emergency override (break-glass) |
| ACC-16 | Redacted copies |
| INT-6 | CMIS access |
| RPT-1 to RPT-5 | Usage Reporting: storage, activity, inactive documents, refused access, exports |
| REC-11 | Reading ASiC signature containers |
| PRC-18 | Assignment to the initiator's manager |
| PRC-19 | Claiming a group step |
| PRC-20 | Periodic review of a finalized record |
| RET-15 | Destruction approved by two users |
| RET-16 | Periodic checksum verification |
| RET-17 | Report of formats at risk of obsolescence |
| ACT-7 | No operation without its activity record |
| ACT-8 | Syslog export |
| ACT-9 | Activity records kept at least twelve months |
| ACT-10 | Identifiers instead of personal data in activity records |

Added by this draft: INT-5 (WebDAV access), because most candidate software products offer it and the Service API strategy is open.

### Changed wording

- ACC-4 now covers search results as well as the web interface, API, WebDAV and synchronisation clients (first write-up: the same authorisation for UI, API and search).
- REC-9 names SHA-256 as the checksum algorithm (first write-up).
- Every requirement has an `interaction` classifier and an `observability` classifier.

### Considered and not taken

| Consideration | Reason |
|---|---|
| Delta storage of Versions | An implementation choice; the working group discussed the risk of a corrupted increment |
| Documents as code (declarative source with rendering to PDF/A) | Marked as future; listed in the open questions |
| Semantic search and anomaly detection by AI | Not yet stated as verifiable behaviour; MET-16 already keeps content inside the deployment |
| Scheduled publication and removal on public websites | Belongs to a Content Management System Building Block |
| SAML and OIDC, AES-256 and TLS 1.3, WCAG 2.1 AA | Inherited from the cross-functional requirements |
| Two data centres, RPO and RTO, sizing tool | Deployment and hosting concerns, outside the Building Block Software |
