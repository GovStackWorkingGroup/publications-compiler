---
id: working-document-collaboration
status: ACCEPTED
title: Working Document Collaboration
description: A software solution that claims it lets officials and partners edit Working Documents at the same time in a browser and on synchronised devices, with guests and partner organisations, and see who changed what.
requires: []
---

# Working Document Collaboration (extension)

## Why choose this extension?

Choose Working Document Collaboration when officials and their partners draft and revise documents together. Several people edit the same document at the same time in the browser or on synchronised devices, invite guests and partner organisations without exchanging copies by email, and can always see who changed what. A Static File can be opened for co-editing without making a copy; it then becomes a Working Document under the same identifier.

The extension covers collaboration only. A software solution that claims it also meets the File Management core, which stores, versions, finds and protects the documents worked on together.

## Example use cases

- **A briefing note for the minister.** Three officials write the note at the same time in their browsers; every saved result becomes a new version, and each sees the others' changes.
- **Work on the move.** An inspector synchronises the inspection folder to a laptop, works offline on site and has the changes synchronised back.
- **A consultant contributes.** An external expert edits a draft concept paper through a guest link without getting an account.
- **Inter-ministerial coordination.** A ministry shares the agenda folder of a coordination meeting with a partner ministry through federated sharing; each keeps its own accounts.
- **Who changed what.** Before the meeting, the coordinator checks the activity history to see which sections were changed since the last version.

## Functionalities

| Functionality | Realises | Description | REQUIRED | RECOMMENDED |
|---|---|---|---|---|
| [Collaborative Editing](functionalities/collaborative-editing.md) | Collaborative Authoring, Document Exchange | Officials and invited partners draft and revise Working Documents together, at the same time and from any device, without exchanging copies by email. | 5 | 6 |
| [Collaboration History](functionalities/collaboration-history.md) | Accountability, Collaborative Authoring | Collaborators see who created, changed, moved, shared or deleted a Working Document, and when. | 2 | 1 |
| **Total** | | | **7** | **7** |

```mermaid
flowchart LR
  Official(["Collaborating official"])
  Guest(["Guest editor"])
  Partner[["Partner organisation's system"]]

  subgraph Core["File Management core"]
    Storage["File Storage"]
    Access["Access Control"]
  end
  subgraph Ext["Working Document Collaboration"]
    Edit["Collaborative Editing"]
    Hist["Collaboration History"]
  end

  Edit --> Storage
  Edit --> Access
  Edit --> Hist
  Official -- "co-edits, synchronises" --> Edit
  Official -- "views history" --> Hist
  Guest -- "edits through a link" --> Edit
  Partner -- "federated sharing" --> Edit
```

*Figure: functionality map of the Working Document Collaboration extension, with the core functionalities it builds on.*

## Actors relevant for testing

Testing this extension assumes the software solution meets the File Management core; the actors of the core are described in the core's introduction (`modules/core/introduction.md`).

| Actor | Kind | Role in tests | Functionalities |
|---|---|---|---|
| Collaborating official | Person | Edits Working Documents in the browser and through synchronisation clients, receives change notifications, views the activity history | Collaborative Editing, Collaboration History |
| Guest editor | Person | Edits a shared Working Document through a link or guest access without an account | Collaborative Editing |
| Partner organisation's system | System | Exchanges a federated share, for example through Open Cloud Mesh | Collaborative Editing |

## Interfaces

The interfaces of the File Management core are described in the core's introduction (`modules/core/introduction.md`).

| Interface | Counterpart | Direction | Functionalities | Type | Contract defined in |
|---|---|---|---|---|---|
| Web interface and synchronisation clients | Collaborating official, guest editor | Both | Collaborative Editing, Collaboration History | User interface | This specification |
| Federated sharing | Partner organisation's system | Both | Collaborative Editing (req-72) | Protocol | Not fixed by this specification; for example Open Cloud Mesh (OCM) |
| Document Management API | Service application | Inbound | Collaborative Editing, Collaboration History | Service API | This specification, `resources/api.yml` (from specification maturity 2) |
