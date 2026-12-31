---
title: File Management
description: Storing documents and files under stable identifiers with their versions and metadata, finding them again, controlling who may reach them, sharing them, and notifying other systems when they change.
---

# File Management (core)

## What the core guarantees

Choose a software solution that meets the File Management core when government services need one reliable place for the documents they receive and produce. Citizens' supporting documents and the files officials produce are kept under identifiers that never change, with their earlier versions and the context a service needs to find them again, and are reachable only by those entitled to them. Where the software solution offers it, documents are shared through links and other systems learn when they change.

A government is not locked in: it can export every document with its versions and metadata in a documented package, and take them to another software product. This version of the specification sets what the software does, not yet a common API. Service applications therefore still integrate with the API of the software product they use.

Every conformant software solution meets the File Management core. The Working Document Collaboration and Records Management extensions add to it without repeating it.

## Example use cases

- **Supporting documents for an application.** A construction permit portal creates a Container for each application and stores the site photos and ownership certificate the applicant uploads. The portal keeps the Container identifier with the application, and the case officer's application lists the Files of that Container.
- **Handing out a document.** The permit office gives an applicant a download link to the issued permit that expires after 30 days.
- **Collecting documents without an account.** A social services office sends a citizen an upload-only link to submit missing evidence.
- **Starting work elsewhere.** A process engine receives an event when a new document arrives and starts the review of the application.
- **Answering a data subject access request.** An official lists every document that concerns a given person, across cases.

## Functionalities

| Functionality | Realises | Description | REQUIRED | RECOMMENDED |
|---|---|---|---|---|
| [File Storage](functionalities/file-storage.md) | Document Capture | Officials, citizens and services hand documents and files to the administration and get them back, under an identifier that never changes, with its earlier versions kept and nothing lost when a person leaves or the software product is replaced. | 13 | 9 |
| [Metadata and Search](functionalities/metadata-and-search.md) | Document Capture, Document Findability, Access Protection | Documents carry the context a service needs, such as the case they belong to or the person they concern, and officials and services find them again by that context, by their content or by the person concerned. | 3 | 12 |
| [Access Control](functionalities/access-control.md) | Access Protection | Each document is reachable only by the people and services entitled to it, and the same rules hold whichever way it is reached. | 4 | 5 |
| [File Sharing](functionalities/file-sharing.md) | Document Exchange, Access Protection | Documents reach citizens and partners in a controlled way: handed out or collected through links, withdrawn when no longer needed, and released as redacted copies. | 0 | 5 |
| [Integration and Events](functionalities/integration-and-events.md) | Service Integration | Services, process engines and other Building Blocks act on documents through agreed interfaces and learn when documents change, without polling. | 0 | 6 |
| [Usage Reporting](functionalities/usage-reporting.md) | Accountability | Administrators and auditors see how the document stock develops and where access was refused, so that capacity, housekeeping and security issues are noticed early. | 0 | 4 |
| **Total** | | | **20** | **41** |

```mermaid
flowchart LR
  Service[["Service application"]]
  Citizen(["Citizen or business<br/>(link recipient)"])
  Official(["Official"])
  Admin(["Administrator"])
  Subscriber[["Event subscriber<br/>(e.g. Workflow BB)"]]

  subgraph Core["File Management core"]
    Storage["File Storage"]
    Meta["Metadata and Search"]
    Access["Access Control"]
    Share["File Sharing"]
    Integ["Integration and Events"]
    Report["Usage Reporting"]
  end

  Storage --> Meta
  Access --> Storage
  Share --> Access
  Integ --> Storage
  Service -- "stores, retrieves, searches" --> Storage
  Service -- "manages permissions" --> Access
  Citizen -- "download and upload links" --> Share
  Official -- "finds, shares, redacts" --> Meta
  Admin -- "configures limits, reads reports" --> Report
  Integ -- "File events" --> Subscriber
```

*Figure: functionality map of the File Management core.*

## Actors relevant for testing

| Actor | Kind | Role in tests | Functionalities |
|---|---|---|---|
| Service application | System | Calls the Service API: stores, retrieves and searches documents, manages Containers, permissions and links, reads reports | File Storage, Metadata and Search, Access Control, File Sharing, Integration and Events, Usage Reporting |
| Administrator | Person or system | Configures size limits, quotas, allow-lists and expiry periods; enables outside services for content analysis | File Storage, Metadata and Search, Usage Reporting |
| Official | Person | Accepts metadata proposals, marks items as protected as a manager of a Container, selects the areas to redact, lists the Files of a data subject | File Storage, Metadata and Search, File Sharing |
| Event subscriber | System | Registers for File events and receives them by webhook, as a process engine would | Integration and Events |
| Link recipient | Person | Opens a download or upload link without an account, as a citizen would | File Sharing |

## Interfaces

| Interface | Counterpart | Direction | Functionalities | Type | Contract defined in |
|---|---|---|---|---|---|
| Document Management API | Service application, also on behalf of officials; administrator | Inbound | All File Management functionalities | Service API | This specification, `resources/api.yml` (from specification maturity 2) |
| WebDAV access | Clients and service applications | Inbound | Integration and Events (req-56) | Service API | IETF RFC 4918 |
| Share page | Link recipient | Inbound | File Sharing (req-48) | User interface | This specification |
| File events | Event subscriber | Outbound | Integration and Events | Event | This specification |
| Exports and reports | Administrator, other systems | Outbound | File Storage (req-11), Usage Reporting (req-61) | File | This specification |
