---
title: Modules and Functionalities
description: |
  Requirements are grouped by what they provide, in a core that everything conformant meets and extensions that add to it.
realises: [requirement-verifiability, publication-compilation, reader-orientation]
conformance: EXTENSION
extension: normative
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps its requirements in `modules/`."
    documentation:
    test:
      - repository_layout#req-18
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification has `modules/` as its only body, and no `chapters/`."
    documentation:
    test:
      - repository_layout#req-5
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification does not keep its requirements in the earlier folder `requirements/`."
    documentation:
    test:
      - repository_layout#req-19
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification has a core in `modules/core/`, and no other folder or file beside it than `extensions/`."
    documentation:
    test:
      - modules_parser#req-2
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps in `modules/extensions/` one folder per extension and nothing else."
    documentation:
    test:
      - modules_parser#req-3
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names every extension folder in `kebab-case`, and none of them `core`."
    documentation:
    test:
      - modules_parser#req-4
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification has at least one functionality in every module."
    documentation:
    test:
      - modules_parser#req-5
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification introduces every module in an `introduction.md`."
    documentation:
    test:
      - modules_parser#req-6
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps every functionality directly in the `functionalities/` folder of its module."
    documentation:
    test:
      - modules_parser#req-7
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names every functionality file in `kebab-case`."
    documentation:
    test:
      - repository_layout#req-20
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification lists every module in `toc.yml` once, by its folder."
    documentation:
    test:
      - toc_parser#req-28
      - toc_parser#req-29
      - toc_parser#req-33
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification lists the core first in `toc.yml`."
    documentation:
    test:
      - toc_parser#req-31
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification lists the introduction of a module as its first page."
    documentation:
    test:
      - toc_parser#req-32
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every extension an `id`, a `title` and a `description`."
    documentation:
    test:
      - modules_parser#req-8
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every extension an `id` that is the name of its folder."
    documentation:
    test:
      - modules_parser#req-19
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every extension a title of its own."
    documentation:
    test:
      - modules_parser#req-10
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every extension a `status` from the lifecycle of an extension."
    documentation:
    test:
      - modules_parser#req-20
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names in `requires` only other extensions of its own, without cycles."
    documentation:
    test:
      - modules_parser#req-13
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification has no published extension that requires an extension that is not published."
    documentation:
    test:
      - modules_parser#req-22
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives the `role` of an extension, when it has one, as text, and its `reference_architecture` as a `govstack:ra:` identifier."
    documentation:
    test:
      - modules_parser#req-11
      - modules_parser#req-12
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification declares its core with a `title` and a `description` only."
    documentation:
    test:
      - modules_parser#req-9
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification declares extensions nowhere other than in their introductions."
    documentation:
    test:
      - modules_parser#req-16
      - modules_parser#req-17
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification has a published requirement in every published extension."
    documentation:
    test:
      - modules_parser#req-23
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification links every functionality to at least one capability it declares."
    documentation:
    test:
      - requirements_parser#req-23
      - requirements_parser#req-24
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification realises every capability it declares in at least one functionality."
    documentation:
    test:
      - requirements_parser#req-25
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every functionality a `title` and a list of `requirements`."
    documentation:
    test:
      - requirements_parser#req-1
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every functionality a title of its own."
    documentation:
    test:
      - requirements_parser#req-4
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification describes every functionality in its `description`."
    documentation:
    test:
      - requirements_parser#req-22
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every functionality a `conformance` and an `extension` that agree with the folder of its file."
    documentation:
    test:
      - requirements_parser#req-67
      - requirements_parser#req-68
      - requirements_parser#req-69
      - modules_parser#req-14
      - modules_parser#req-15
  - id:
    status: DRAFT
    level: REQUIRED
    observability: AUDITABLE
    mutability: EXTENSIBLE
    statement: "The specification has in its core what everything that conforms to it needs, and in its extensions what some of it legitimately lacks."
    documentation: "Evidence: the review of the Working Group against the page on the core and extensions, and the reasons given in `technical_overview.md`."
    test:
references:
  - ISO/IEC/IEEE 29148:2018(E) Systems and software engineering — Life cycle processes — Requirements engineering, International Organization for Standardization, International Electrotechnical Commission, 2018.
---

This page explains how a specification is divided: into a core and extensions, called its modules, and in each module into functionalities. It ends with how to decide what goes where.

## Modules

What every GovStack publication has in its repository is described in [Repository and Compilation, *Repository Layout*](../../../core/functionalities/repository-and-compilation.md#repository-layout).

### Repository outline

The structure of GovStack Specifications is based off the Software Requirements Specification instrument outlined at ISO/IEC/IEEE 29148:2018 Systems and software engineering — Life cycle processes — Requirements engineering. It takes the sections as a starting point and discards everything related to specific implementations. The minimum structure is as follows:

```mermaid
treeView-beta
  .github/
  ADR/
  assets/
  introduction/
      purpose.md
      scope.md
      technical_overview.md
      terminology.yml
      references.md
  modules/
      core/
          introduction.md
          functionalities/
              functionality-1.md
              functionality-2.md
      extensions/
          extension-1/
              introduction.md
              functionalities/
                  functionality-3.md
  resources/
      api.yml
      skills.md
      tests/
  metadata.yml
  authors.yml
  toc.yml
```

### Compilation files

metadata.yml, authors.yml and toc.yml are files necessary for the compilation of a specification. Every GovStack publication has them. They are described in [Metadata and Authors, *Publication Metadata*](../../../core/functionalities/metadata-and-authors.md#publication-metadata), [Metadata and Authors, *Authors*](../../../core/functionalities/metadata-and-authors.md#authors) and [Repository and Compilation, *Table of Contents*](../../../core/functionalities/repository-and-compilation.md#table-of-contents).

A specification declares its capabilities in metadata.yml, under `capabilities`. Its extensions are not declared in metadata.yml: each is declared in the front matter of its own `introduction.md` (see *Module files* below, and *Extensions*).

### Module files

The `modules/` directory holds the normative part of the specification: the core, in `modules/core/`, and one folder per extension, in `modules/extensions/<id>/`. A specification has requirements rather than chapters, so this directory takes the place that `chapters/` has in other GovStack publications.

```mermaid
treeView-beta
  modules/
      core/
          introduction.md
          functionalities/
              file-storage.md
              access-control.md
      extensions/
          records-management/
              introduction.md
              functionalities/
                  records-capture.md
```

- **`modules/core/`** holds the core, which every conformant software solution meets. It is always present
- **`modules/extensions/<id>/`** holds one extension, which a software solution may claim in addition to the core. The folder name is the extension's `id`, in kebab-case, as `records-management`. It names the extension, never its type. Present only when the specification has extensions
- **`introduction.md`** describes the module in its body: why a buyer would choose it, example use cases, its functionalities, and the actors and interfaces relevant for testing it. In an extension, its front matter also declares the extension. See *The introduction of a module* on this page
- **`functionalities/`** holds one file per functionality of the module

The folder a functionality's file sits in matches its `conformance` and `extension` fields. When they disagree, the specification fails to compile.

The front matter of the core's `introduction.md` has a `title` and a `description` only. The front matter of an extension's `introduction.md`:

```yaml
---
id: <extension-id> # kebab-case; the name of the extension's folder
status: DRAFT # DRAFT, WITHDRAWN, CANDIDATE, ACCEPTED, PUBLISHED, DEPRECATED
title: <extension name>
description: <one sentence: what a software solution that claims it can do that the core alone cannot>
requires: [] # ids of other extensions this one depends on
role: # optional: the role the Building Block performs through the extension, and towards whom
reference_architecture: # optional: the Domain Reference Architecture that describes the role
---
```

### Core and extension functionalities

The core and each extension are **modules** of the specification. Each module has its own folder under `modules/`: `modules/core/` for the core, and `modules/extensions/<id>/` for each extension, whose folder name is its id. A module's folder holds an `introduction.md` that describes it, and a `functionalities/` folder with the files of its functionalities.

```mermaid
treeView-beta
  modules/
      core/
          introduction.md
          functionalities/
              functionality-a.md
              functionality-b.md
              functionality-c.md
      extensions/
          extension-x/
              introduction.md
              functionalities/
                  functionality-x.md
          extension-y/
              introduction.md
              functionalities/
                  functionality-y.md
```

Every functionality carries one classifier for conformance:

| Value | Meaning |
|---|---|
| `CORE` | Every conformant software solution meets this functionality. Its file sits in `modules/core/functionalities/` |
| `EXTENSION` | A software solution meets this functionality if it claims the extension it belongs to, named in its `extension` field. Its file sits in `modules/extensions/<id>/functionalities/` |

```yaml
---
title: Functionality Y
description: |
   <description from the business point of view>
realises: [capability-b]
conformance: EXTENSION # CORE, EXTENSION
extension: extension-y # only when conformance is EXTENSION
requirements:
  - ...
---
```

`conformance` defaults to `CORE`. A specification with no extensions has only `modules/core/`.

The folder of a functionality file and its `conformance` and `extension` fields say the same thing twice: the folder for a reader of the repository and the table of contents, the fields for the compiler and the compliance process. The two must agree. When they disagree, the specification fails to compile, and the Working Group corrects whichever is wrong. To move a functionality to another module, change its fields and move its file in the same change.

### The core

The core is what makes a software solution an instance of the Building Block. Every conformant software solution meets it.

The core of a specification is never empty, and never depends on one particular extension: what every software solution needs is core. It may need **at least one** extension. A core variation point may offer options that are met by claiming an extension, and all of its options may be of that kind (see *Options met through an extension*). A software solution then conforms by meeting the core and claiming at least one of those extensions.

The core is not declared: `modules/core/introduction.md` has a `title` and a `description` in its front matter, and no id and no status. It is what the specification is, and it is released with every version.

### The introduction of a module

The `introduction.md` of a module is the page a reader opens to decide whether to require it, and the page an assessor opens to plan its tests. It describes the module only. An extension's introduction refers to the core's introduction for the core's actors and interfaces, and does not repeat them.

| Section | Required | Content |
|---|---|---|
| *What the core guarantees*, or *Why choose this extension?* | Yes | One or two paragraphs for a buyer: the need the module meets, and what a software solution that meets it guarantees. For an extension, also say that a software solution that claims it meets the core |
| *Example use cases* | Yes | Three to six short scenarios from real services, each a bold title and one or two sentences |
| *Functionalities* | Yes | One row per functionality, followed by a functionality map |
| *Actors relevant for testing* | No | The actors an assessor needs to simulate or involve |
| *Interfaces* | No | The exchanges that cross the boundary of the Building Block through this module |

#### Functionalities

List the functionalities of the module, one row each, in the order of `toc.yml`. The names match the file titles exactly and link to the files. The **Realises** column matches the `realises` field of each file, and the **Description** column repeats its `description` field. Columns that count the requirements of each functionality by level, with a total row, are optional; they help a buyer and an assessor see how much the module asks.

| Functionality | Realises | Description |
|---|---|---|
| Functionality Y (`functionalities/functionality-y.md`) | Capability B | <the `description` field of the file> |

Then draw a **functionality map**: the functionalities of the module, the actors outside the Building Block that reach them, and how. For an extension, draw the core functionalities it builds on as a separate group, so that a reader sees where the extension attaches to the core. This is the diagram a reader returns to while reading the requirements.

```mermaid
flowchart LR
  Q[["System Q"]]
  R[["Registry R"]]

  subgraph Core["Core"]
    B["Functionality B"]
  end
  subgraph ExtX["Extension X"]
    X["Functionality X"]
  end
  subgraph ExtY["Extension Y"]
    Y["Functionality Y"]
  end

  Y --> B
  Y --> X
  Q -- "Protocol Q request" --> Y
  Y -- "Protocol Q response" --> Q
  Y -. "lookup" .-> R
```

*Figure: functionality map of Extension Y, with the functionalities of the core and of Extension X it builds on. Abstract.*

#### Actors relevant for testing (optional)

Include an actor table when the functionality map alone does not make clear who the Building Block deals with through this module, or where each actor's behaviour is specified.

| Actor | Kind | Role in tests | Functionalities | Specified where |
|---|---|---|---|---|
| System Q | System | Sends Protocol Q requests and checks the responses, as a conformant System Q would | Functionality Y | `govstack:ra:example` |
| Registry R | System | Answers lookups | Functionality Y | `govstack:ra:example` |

Guidance:

- **Specified where** names the publication that defines the actor's behaviour: a Domain Reference Architecture, another Building Block specification, an external standard, or "not specified". An actor outside the boundary is never specified by this document. Only its interface with the Building Block is
- Use the role names of the Domain Reference Architecture where one exists, so that readers can move between the two publications without translating
- Every actor outside the boundary reappears in **Not covered** in `scope.md`, with its owner
- An actor that appears only in an extension's table is one a software solution that claims only the core never deals with
- When an actor reaches the Building Block only through an option, name the option's key: "System P (`kind-p`)". A software solution that does not declare the option never deals with that actor. The same applies to *Interfaces*

#### Interfaces (optional)

Include an interface table when a reader needs one place that lists every exchange crossing the boundary of the Building Block through this module. The table is a summary of what the requirements say, not a second source of truth. Requirements may record their interaction type in the optional `interaction` field ([Requirements, *Interaction Types*](requirements.md#interaction-types)), and the table agrees with it where they do.

| Interface | Counterpart | Direction | Functionalities | Type | Contract defined in |
|---|---|---|---|---|---|
| Protocol Q | System Q | Inbound request, outbound response | Functionality Y | Protocol | `govstack:ra:example`, realised by `functionalities/functionality-y.md` |
| Registry lookup | Registry R | Outbound | Functionality Y | Consumed API | `govstack:ra:example` |

Types worth distinguishing:

| Type | Meaning | Contract usually lives in |
|---|---|---|
| Service API | An API this Building Block exposes for others to call | This specification, `resources/api.yml` |
| Consumed API | An API of another Building Block or system that this one calls | That Building Block's specification |
| Protocol | A multi-party exchange defined for a domain | A Domain Reference Architecture or an external standard |
| Event | A message published or subscribed to | This specification, or the publishing Building Block's |
| User interface | Interaction with a person | This specification, as far as it is specified at all |
| Device | Interaction with hardware, such as a card reader or biometric sensor | This specification, or an external standard |
| File | A file or data package read or produced in a defined format | This specification, or an external standard for the format |

Guidance:

- Every interface in the table is realised by at least one requirement of the module. If that requirement carries the optional `interaction` field, it matches the type of the interface ([Requirements, *Interaction Types*](requirements.md#interaction-types)). An interface no requirement realises is either missing its requirement or does not belong in the table
- A protocol defined for a domain is usually realised by an extension, because it is an obligation towards a role that not every deployment has. If such an interface is realised by the core, explain in *What the core guarantees* why every conformant software solution needs it
- Interfaces every Building Block shares, such as logging, monitoring and deployment, are inherited from the cross-functional requirements and are not listed. List one only where this Building Block adds to the inherited contract
- Exchanges between deployments across a network go through an Information Mediator in the GovStack Architecture. Record the logical counterpart, not the mediator, unless the Building Block depends on a mediation feature specifically
- Name the contract, not the technology. Where a protocol is named, it is named in the requirement or in the reference architecture the table points to

### Table of contents

`toc.yml` lists the modules under `modules`: the core first, with the key `core`, then one subsection per extension, with the key `extensions/<id>`. The pages of a subsection are relative to the module's folder, and the introduction comes first:

```yaml
toc:
  modules:
    - core:
        - introduction.md
        - functionalities/file-storage.md
        - functionalities/access-control.md
    - extensions/records-management:
        - introduction.md
        - functionalities/records-capture.md
```

## Extensions

An extension adds to the core. It holds only what it adds, and does not repeat the core's functionalities. A software solution that claims an extension meets every `REQUIRED` requirement in it, as it does for the core. An extension is therefore all or nothing: a software solution cannot claim half of one.

Each extension is declared once, in the front matter of its `introduction.md`:

```yaml
---
id: extension-y # kebab-case; the name of the extension's folder
status: DRAFT # DRAFT, WITHDRAWN, CANDIDATE, ACCEPTED, PUBLISHED, DEPRECATED
title: Extension Y
description: <one sentence: what a software solution that claims it can do that the core alone cannot>
requires: [extension-x] # ids of other extensions this one depends on
role: Role B, towards Role Q # optional
reference_architecture: govstack:ra:example # optional
---
```

| Field | Content |
|---|---|
| `id` | A short identifier in `kebab-case`, lowercase words joined by hyphens, unique in the specification. The extension's folder carries the same name. Permanent once the extension is accepted: never changed and never reused |
| `status` | Where the extension is in its lifecycle (see *Status of an extension*). `DRAFT` when missing |
| `title` | The name used in the Technical Overview, the scope and GovMarket |
| `description` | One sentence: what a software solution that claims the extension can do that the core alone cannot |
| `requires` | The ids of other extensions a software solution must also claim when it claims this one. Every extension adds to the core, so the core is never listed |
| `role` | The role the Building Block performs through the extension, and towards whom. Optional when the extension serves no particular role |
| `reference_architecture` | The Domain Reference Architecture that describes that role. Optional |

`metadata.yml` does not declare extensions.

Rules:

1. A functionality is either core or in exactly one extension, and its file sits in the `functionalities/` folder of that module. Its requirements are not split between modules.
2. An extension may add to the behaviour of a core functionality when it is claimed. It may not weaken or replace a core requirement.
3. An extension may require other extensions, and there are no cycles. The core never depends on one particular extension. It may need at least one extension out of a choice, through a variation point.
4. A variation point (ARCH-ADR-6) may sit in an extension. It then binds only the software solutions that claim the extension.
5. A requirement that binds only software solutions that claim an extension is written in a functionality of that extension (see *Requirements that look conditional*).

### Status of an extension

An extension moves through the same lifecycle as a requirement ([Requirements, *Requirement status*](requirements.md#requirement-status); ARCH-ADR-5), as a whole:

| Status | Meaning | Can be claimed |
|---|---|---|
| `DRAFT` | Being written. Its id, functionalities and declaration may change freely | No |
| `CANDIDATE` | Submitted to the Working Group's review: is it an extension and not core, do its functionalities stand together, is its declaration complete | No |
| `ACCEPTED` | Approved by the Working Group, not yet in a released version. Its id is now permanent | No |
| `PUBLISHED` | In a released version of the specification | Yes |
| `DEPRECATED` | Retired. It keeps its folder, id and requirements, so that past claims can be audited, and may be reinstated as `PUBLISHED` | No new claims |
| `WITHDRAWN` | Abandoned before publication. Before acceptance it may be deleted or reopened as `DRAFT`; after acceptance it keeps its folder, so that its id is never reused | No |

The permitted transitions are those of a requirement: `DRAFT` to `CANDIDATE` or `WITHDRAWN`; `CANDIDATE` to `DRAFT`, `WITHDRAWN` or `ACCEPTED`; `WITHDRAWN` to `DRAFT`, only before acceptance; `ACCEPTED` to `PUBLISHED`, when a version containing it is released, or to `WITHDRAWN`; `PUBLISHED` to `DEPRECATED`; and `DEPRECATED` back to `PUBLISHED`.

The status of an extension and the status of its requirements work together:

- A requirement in an extension takes part in compliance only when both the requirement and its extension are `PUBLISHED`.
- A requirement is `PUBLISHED` only in an extension that is `PUBLISHED` or `DEPRECATED`. When a version is released, an `ACCEPTED` extension and the `ACCEPTED` requirements in it become `PUBLISHED` together.
- The one exception is a requirement already published elsewhere and moved into an extension that is not yet published, in a major release. It keeps its `PUBLISHED` status, since a published requirement never returns to an unpublished one, but it binds only once its new extension is published.
- A released version may contain extensions that are not yet published, so that implementations can experiment with them. They are rendered as not normative, and cannot be claimed.
- A `PUBLISHED` extension requires only `PUBLISHED` extensions, so that it can always be claimed.
- Deprecating an extension does not change the status of its requirements. They stop binding because the extension can no longer be claimed.

## Capabilities

A capability is an outcome the Building Block makes possible for its beneficiaries: "Document Findability", "Payment Settlement", "Long-term Preservation". Capabilities are named in the *Purpose*, for a reader deciding whether the Building Block is relevant to them ([Purpose, Scope and Technical Overview, *Value*](purpose-scope-and-technical-overview.md#value)).

A capability states **what**, never **how**. It names no product, vendor, protocol or technology, and it carries no requirements. Capabilities are informative: a software solution does not claim a capability and is not assessed against one. It is assessed against the functionalities that realise them.

Each capability is declared once, in `metadata.yml`:

```yaml
capabilities:
  - id: capability-a
    title: Capability A
    description: <one sentence: the outcome, from the point of view of the beneficiary>
  - id: capability-b
    title: Capability B
    description: <one sentence: the outcome, from the point of view of the beneficiary>
```

| Field | Content |
|---|---|
| `id` | A short identifier, unique in the specification and never reused |
| `title` | A noun phrase, used in the *Purpose* |
| `description` | One sentence: the outcome, from the point of view of the beneficiary |

### Capabilities and functionalities

Capabilities and functionalities answer different questions, for different readers, and are cut along different lines:

| | Capability | Functionality |
|---|---|---|
| Answers | What the Building Block makes possible | What a conformant software solution does, and for which actor |
| Written for | A decision-maker or buyer reading the *Purpose* | An implementer or assessor reading the requirements |
| Carries requirements | No | Yes, in its own file |
| Core or extension | Neither. It follows from the functionalities that realise it | Exactly one of the two, in its `conformance` and `extension` fields, and shown by the folder its file sits in |
| Declared in | `metadata.yml`, `capabilities` | Its own file, in the `functionalities/` folder of its module under `modules/` |

A functionality names the capabilities it realises in its `realises` field. The link is many-to-many. One capability is often realised by several functionalities, and these may sit in different modules: in the abstract example (`resources/abstract_example.md`), Functionality C (core) and Functionality Y (Extension Y) both realise Capability B. One functionality may also realise several capabilities: Functionality B realises both Capability A and Capability B.

A capability is therefore not a container for requirements. If it were, each requirement would belong to exactly one capability, and a capability that spans the core and an extension would have to be split in two, along a line drawn for conformance rather than for value.

Rules:

1. Every capability is realised by at least one functionality.
2. Every functionality realises at least one capability. A functionality that realises none serves no outcome the *Purpose* names: either the *Purpose* is missing a capability, or the functionality belongs elsewhere.
3. A capability that at least one core functionality realises is provided by every conformant software solution. A capability that only extension functionalities realise is provided only by software solutions that claim one of those extensions, and the *Purpose* says so.
4. When the core and an extension both realise a capability, the *Technical Overview* says what a software solution that claims the extension provides beyond the core.

A Domain Reference Architecture has capabilities of its own, in its capability map, and maps each one to a Building Block in a role (`govstack-process/chapters/reference_architectures.md`, Part 3). That mapping may cite the capabilities of a Building Block specification by their ids. The relationship runs one way, as for extensions: a Building Block's capabilities never reference a reference architecture.

## Functionalities

{% hint style="info" %}
The core and extensions were adopted by the Architecture Working Group in ARCH-ADR-7 (`ADR/ARCH-ADR-7.md`), the options in ARCH-ADR-6 (`ADR/ARCH-ADR-6.md`), and the capabilities in ARCH-TDR-1 (`ADR/ARCH-TDR-1.md`).
{% endhint %}

A Building Block specification is organised by functionalities, and each functionality realises one or more capabilities. Functionalities are sorted into a **core**, which every conformant software solution meets, and **extensions**, which a software solution may claim in addition to the core.

A functionality is a service the Building Block provides to an actor outside it, realised by a set of requirements. It is the unit a specification is organised by: each functionality has its own file in the `functionalities/` folder of its module, the core or an extension, and the functionalities named in that module's introduction are those files, with the same names (*Module files*).

This follows the "feature" organisation of requirements in ISO/IEC/IEEE 29148: a feature is a service the system provides externally, which may need a sequence of inputs to produce its result. A functionality is such a feature, and the sequence of inputs and responses that realises it is its workflow, described in the body of its file.

A functionality file holds:

| Part | Where | Content |
|---|---|---|
| Title | front matter, `title` | The name of the functionality, as in the introduction of its module |
| Description | front matter, `description` | What the functionality provides, from the point of view of the business. No requirements language. The *Functionalities* table of the module's introduction repeats it |
| Realises | front matter, `realises` | The ids of the capabilities, declared in `metadata.yml`, that the functionality realises |
| Conformance | front matter, `conformance` and `extension` | Whether the functionality is in the core or in an extension, and which one |
| Requirements | front matter, `requirements` | The requirements that realise the functionality |
| Body | below the front matter | Description, workflows and data structures. Free text that does not embed requirements |

A functionality is reached by an actor, directly or through another functionality. A functionality that no actor reaches is usually an internal mechanism, and may be better expressed as requirements of another functionality.

### Functionality files

Each file in a `functionalities/` folder is one functionality. It carries its requirements in its YAML front matter and describes the functionality, its workflows and its data structures in the body. Here's an example template

```yaml
---
title: <functionality name>
description: |
   <description from the business point of view>
realises: [] # ids of capabilities declared in metadata.yml
conformance: CORE # CORE, EXTENSION; must agree with the folder of the file
extension: # id of the extension; only when conformance is EXTENSION
requirements:
  - id: # the next free number, issued when the requirement is ACCEPTED; empty while DRAFT or CANDIDATE
    status: DRAFT # DRAFT, WITHDRAWN, CANDIDATE, ACCEPTED, PUBLISHED, DEPRECATED
    level: RECOMMENDED # RECOMMENDED, REQUIRED; OPTION only for an option, under options
    observability: # OBSERVABLE, AUDITABLE
    mutability: # IMMUTABLE, EXTENSIBLE, REPLACEABLE, INAPPLICABLE
    interaction: # optional, left empty when not known: SERVICE_API, CONSUMED_API, PROTOCOL, EVENT, USER_INTERFACE, DEVICE, FILE, INTERNAL
    contract: # where the contract is defined, when it is defined elsewhere
    statement: <one sentence>
    documentation: # conditions, constraints and, for AUDITABLE requirements, the evidence a vendor produces
    api_operation_id:
    test:
  - id: '1' # a variation point: no interaction, api_operation_id or test
    status: ACCEPTED
    level: REQUIRED
    statement: <the choice, and how many options a software solution meets>
    select:
      min: 1
    options:
      - id: '1.1'
        key: # only if the option is named elsewhere, such as in a conformance declaration
        status: ACCEPTED
        level: OPTION
        observability:
        interaction: # optional
        statement: <one sentence>
        test:
      - id: '1.2'
        status: ACCEPTED
        level: OPTION
        extension: # id of an extension, when the option is met by claiming it; then no interaction or test
        statement: <one sentence>
---
```

Options are explained in [Requirements, *Options*](requirements.md#options).

`realises` lists the capabilities the functionality realises. Every functionality realises at least one, and every capability declared in metadata.yml is realised by at least one functionality.

`conformance` says whether the functionality is part of the core or of an extension, and `extension` names the extension. `conformance` defaults to `CORE`. Moving a functionality to another module means changing these fields and moving its file, in the same change. See *Core and extension functionalities*.

## Deciding the core and the extensions

### Autonomous Building Blocks

A Building Block is **autonomous** when it needs no other Building Block to work. It is an attribute of the Building Block as a whole, with its extensions. It does not mean "a core without extensions", and it does not require that a software solution can conform by meeting the core alone.

A wallet shows the difference. Its core covers what every wallet does, such as storing and removing credentials, and a wallet claims at least one extension for the credentials it holds: bearer credentials, passes or verifiable credentials. A wallet that claims the extension for passes works without any other Building Block. The Building Block is autonomous, although its core alone is not enough to conform.

When the core needs at least one extension, a reader may wonder why something that feels like a natural part of the Building Block is not in the core. Say why in the *Technical Overview* or the *Scope*, and link to the extensions ([Purpose, Scope and Technical Overview, *Core and extensions*](purpose-scope-and-technical-overview.md#core-and-extensions)).

### Deciding what is core and what is an extension

Start from the core. For each functionality, ask whether a product without it would still be an instance of the Building Block. If it would not, the functionality is core.

Put a functionality in an extension when one of these holds:

| Reason | Example |
|---|---|
| **Some conformant products legitimately lack it.** The capability adds to the Building Block, and a product without it still does the Building Block's job | A Payments Hub that does not issue vouchers |
| **It is an obligation towards a role in a domain.** The functionality exists to work with a counterpart that follows the protocol of a particular domain, and not every deployment has that counterpart | Functionality X: the exchange with System P through Protocol P, defined in a Domain Reference Architecture |
| **It depends on infrastructure that not every deployment has.** | Functionality Y: lookups in Registry R, which a country may not operate |
| **It follows from a choice, and brings requirements of its own.** Every software solution makes the choice, but these requirements bind only those that chose this way | A payment rail: a payment system connects to at least one, and each has its own requirements |

The second reason follows from how reference architectures work. A Domain Reference Architecture carries no requirements. The obligations a Building Block has towards a role in it belong in the Building Block specification (`govstack-process/chapters/reference_architectures.md`, Part 5). When those obligations are not part of what makes a software solution an instance of the Building Block, they are an extension. A software solution whose deployment has no such counterpart can then still conform.

An extension names the role it serves and the reference architecture that describes the role, for the reader. Its requirements cite the standards they use directly, and are complete without the reference architecture. The relationship still runs one way: a reference architecture references the specification, never the reverse.

Group the extension functionalities into extensions by the reason a buyer would require them. Functionalities that a buyer always requires together belong in one extension; functionalities a buyer may require separately belong in separate ones.

#### Options met through an extension

Every software solution may have to do something that each does in its own way. In the abstract example, Functionality A accepts items of at least one kind: Kind A and Kind B, from an imported file, and Kind P, which only System P supplies, through Protocol P. Making Kind P a plain option would pull a whole protocol into the core.

The answer is a core variation point ([Requirements, *Options*](requirements.md#options)). An option whose own statement says everything is a plain option, as Kind A and Kind B are. An option that needs a counterpart, or that brings requirements of its own, is met by claiming an extension, which holds those requirements.

Use an extension for an option when one of the reasons in the table above holds for that option. Otherwise use a plain option. If the reasons hold for every option, every option is met by claiming an extension, and the core needs at least `min` of them.

#### Requirements that look conditional

Some requirements seem to bind only software solutions that made a certain choice: "When the Example Building Block accepts items of Kind B, it checks their signature". The framework has no way to mark a requirement as conditional, and a condition in the statement cannot be read by the compiler or the test harness. Write such a requirement in an extension, and make the choice an option met by claiming that extension. The requirement then states no condition: "The Example Building Block checks the signature of an item of Kind B before storing it".

If a requirement looks conditional and cannot be written in an extension, bring it to the Architecture Working Group, which will judge whether conditions are needed. ARCH-ADR-9 (`ADR/ARCH-ADR-9.md`) records a mechanism that was proposed for this and has not been adopted.

#### Other mechanisms, and when to use them instead

| The need | Use | Not an extension because |
|---|---|---|
| Every software solution does something, but may do it in one of several ways | A variation point with options (ARCH-ADR-6) | The software solution cannot skip it |
| As above, but one or more of the ways need a domain's protocol or infrastructure, or bring requirements of their own | A variation point with those options met by claiming an extension | The choice cannot be skipped; only the ways of meeting it are extensions |
| A behaviour improves quality and a software solution may skip it | A `RECOMMENDED` requirement | Nothing is claimed; GovMarket reports the share met |
| A whole specification is narrowed for one context, such as a country | A profile: a separate specification that extends this one | The narrowing is decided by someone other than the Working Group, for one context |
| The part can be assessed as a software component on its own | A separate Building Block specification | It does not need this Building Block's core |

#### Warning signs

- **Every product would claim the extension.** It is core in disguise. Move its functionalities to the core's folder.
- **The extension has no `REQUIRED` requirement.** Claiming it guarantees nothing. Write its requirements as `RECOMMENDED` requirements in the core instead.
- **The core depends on one particular extension.** Every software solution has to claim it. A functionality the core needs has been placed in an extension: move it to the core.
- **The extension can be assessed without the core.** It may be a separate Building Block.
- **Extensions multiply with each combination.** Two extensions that differ only in how they do the same thing are usually a variation point. If each way needs its own protocol, or brings requirements of its own, keep them as extensions and make them options of one variation point; otherwise make them plain options inside one functionality or extension.
- **The core needs at least one extension, and nothing says why.** This is allowed, but a reader will expect to find in the core what sits in the extensions. Explain it in the *Technical Overview* or the *Scope*.
- **The Building Block works only with another Building Block.** It is not autonomous, whichever way its core and extensions are divided.
- **An extension's introduction repeats the core.** The extension holds only what it adds. Refer to the core's introduction instead.

### Conformance

- Every conformant software solution meets the core. When a core variation point can be met only by claiming extensions, that includes claiming at least `min` of them.
- A software solution declares the extensions it claims and the options it meets, in its conformance declaration. For each claimed extension, and each extension it requires, the software solution meets every `REQUIRED` requirement. Declaring an option met by an extension also claims the extension.
- The requirements of an extension that is not claimed are **not applicable**, neither passed nor failed. A `RECOMMENDED` requirement in an unclaimed extension is left out of the share GovMarket reports.
- GovMarket shows the claimed extensions and declared options as facts about the software solution, not as a score: "Example 1.0: core (kind-a, kind-b)" or "Example 1.0: core (kind-p), Extension X". A buyer can filter on them, and cite them in a procurement.
- A software solution can claim only a `PUBLISHED` extension, and is judged on the extension's `PUBLISHED` requirements (ARCH-ADR-5). An extension can be released before it is published, so that implementations can experiment with it before it binds anything.
- A `DEPRECATED` extension is not accepted in a new conformance declaration. GovMarket keeps the claims made while it was published, marked as deprecated.

### Terms that sound alike

| Term | Means | Unit |
|---|---|---|
| **extends** | One specification inherits another, and may tighten it. Every Building Block specification extends the cross-functional requirements | A whole specification |
| **Profile** | A separate specification that extends a Building Block specification and narrows it for one context, such as a national profile | A whole specification |
| **Extension** | A named set of functionalities inside one Building Block specification, which a software solution may claim in addition to the core | Functionalities |
| **Variation point** | A requirement a software solution meets by meeting at least `min` of its options (ARCH-ADR-6) | A requirement |
| **Option** | One of the choices a variation point permits, with level `OPTION` and an id such as 30.2. A software solution must meet at least `min` options, unlike an extension that no core variation point asks for, which it may leave unclaimed. An option may be met by claiming an extension (ARCH-ADR-6) | A requirement |

Do not use "optional" for an extension or for an option. In GovStack usage, "optional" already means `RECOMMENDED`.

### Example

The abstract example in `resources/abstract_example.md` shows the rules for the core and extensions on one fictional Building Block:

| Module | Conformance | Functionalities | Realises | Requires |
|---|---|---|---|---|
| `modules/core/` | `CORE` | Functionality A, Functionality B, Functionality C | `capability-a`, `capability-b` | |
| `modules/extensions/extension-x/` | `EXTENSION` | Functionality X | `capability-c` | |
| `modules/extensions/extension-y/` | `EXTENSION` | Functionality Y | `capability-b` | `extension-x` |

- Capabilities A and B are realised by core functionalities, so every conformant software solution provides them. Capability C is realised only by Extension X, so the *Purpose* says that only software solutions that claim Extension X provide it.
- Capability B spans the core and Extension Y, so the *Technical Overview* says what Functionality Y adds to what Functionality B and Functionality C provide.
- Extensions X and Y are extensions because they are obligations towards Role P and Role Q, which not every deployment has. Extension Y also depends on Registry R.
- A software solution that claims Extension Y also claims Extension X. One that does only what Functionality C does fails the core.

### References

- ARCH-ADR-5, *Separate a requirement's obligation level from its lifecycle status*
- ARCH-ADR-6, *Model options*
- ARCH-ADR-7, *Organise a specification's functionalities into a core and extensions*
- ARCH-ADR-9 (proposed, not adopted for now), *Model conditional requirements*
- ARCH-TDR-1, *Declare capabilities and link functionalities to them*
- ISO/IEC/IEEE 29148:2018, *Systems and software engineering — Life cycle processes — Requirements engineering*
- OGC 08-131r3, *The Specification Model — A Standard for Modular Specifications*, Open Geospatial Consortium, 2009
