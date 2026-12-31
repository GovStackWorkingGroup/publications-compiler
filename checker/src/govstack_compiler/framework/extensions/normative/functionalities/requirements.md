---
title: Requirements
description: |
  Every requirement can be read, classified, cited and verified on its own.
realises: [requirement-verifiability]
conformance: EXTENSION
extension: normative
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every requirement a `statement` of one sentence."
    documentation:
    test:
      - requirements_parser#req-33
      - requirements_parser#req-17
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps every published requirement of an extension in an extension that is published or deprecated."
    documentation:
    test:
      - modules_parser#req-21
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names in `test` only tests that exist."
    documentation:
    test:
      - requirements_parser#req-15
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification uses no vague or unverifiable term in a statement."
    documentation:
    test:
      - requirements_parser#req-18
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification uses no obligation word in a statement that contradicts its `level`."
    documentation:
    test:
      - requirements_parser#req-19
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification writes a requirement that follows from a choice in an extension, not as a condition in a statement."
    documentation:
    test:
      - requirements_parser#req-79
  - id:
    status: DRAFT
    level: REQUIRED
    observability: AUDITABLE
    mutability: EXTENSIBLE
    statement: "The specification states only requirements that are necessary, unambiguous, feasible and verifiable."
    documentation: "Evidence: the review of the Working Group against the *Checklist* on this page."
    test:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every classifier of a requirement one of the values defined for it."
    documentation:
    test:
      - requirements_parser#req-8
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification writes every classifier explicitly."
    documentation:
    test:
      - requirements_parser#req-9
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification lists in `documentation` the evidence for every `AUDITABLE` requirement."
    documentation:
    test:
      - requirements_parser#req-76
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification numbers a requirement when it is accepted, and not before."
    documentation:
    test:
      - requirements_parser#req-34
      - requirements_parser#req-7
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every requirement an `id` of its own."
    documentation:
    test:
      - requirement_id_checker#req-7
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps every requirement of its last released version, whatever its status."
    documentation:
    test:
      - requirement_id_checker#req-8
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every new requirement a number higher than every earlier one."
    documentation:
    test:
      - requirement_id_checker#req-9
      - requirement_id_checker#req-14
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification returns no published requirement or extension to an unpublished status."
    documentation:
    test:
      - requirement_id_checker#req-17
      - requirement_id_checker#req-31
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification returns no withdrawn requirement that had a number to any other status."
    documentation:
    test:
      - requirement_id_checker#req-33
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps the `id` of every extension of its last released version."
    documentation:
    test:
      - requirement_id_checker#req-29
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification keeps the statement of every `IMMUTABLE` requirement."
    documentation:
    test:
      - requirement_id_checker#req-10
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification writes every choice as a requirement with `select` and at least two `options`."
    documentation:
    test:
      - requirements_parser#req-42
      - requirements_parser#req-43
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification asks in `select` for at least one option and at most the number of options."
    documentation:
    test:
      - requirements_parser#req-72
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives a requirement with options no `interaction`, `api_operation_id` or `test`."
    documentation:
    test:
      - requirements_parser#req-45
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives the level `OPTION` to every option and to nothing else."
    documentation:
    test:
      - requirements_parser#req-46
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification nests no options in an option."
    documentation:
    test:
      - requirements_parser#req-47
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification numbers every option from its requirement."
    documentation:
    test:
      - requirements_parser#req-48
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification gives every option a `key`, when it has one, that no other option or extension has."
    documentation:
    test:
      - requirements_parser#req-49
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names in the `extension` of an option only an extension it declares."
    documentation:
    test:
      - requirements_parser#req-50
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names an operation in `api_operation_id` for every requirement whose `interaction` is `SERVICE_API`."
    documentation:
    test:
      - requirements_parser#req-37
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification names in `api_operation_id` only operations of an OpenAPI file under `resources/`."
    documentation:
    test:
      - requirements_parser#req-13
  - id:
    status: DRAFT
    level: REQUIRED
    observability: AUDITABLE
    mutability: EXTENSIBLE
    statement: "The specification does not restate a requirement of a publication it extends."
    documentation: "Evidence: the review of the Working Group."
    test:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The specification states the requirements of its type, which its `urn` gives."
    documentation:
    select:
      min: 1
    options:
      - id:
        key: building-block
        status: DRAFT
        level: OPTION
        observability: OBSERVABLE
        mutability: EXTENSIBLE
        statement: "The specification states requirements whose subject is the Building Block software."
        documentation:
        test:
          - requirements_parser#req-40
      - id:
        key: cross-functional-requirements
        status: DRAFT
        level: OPTION
        observability: AUDITABLE
        mutability: EXTENSIBLE
        statement: "The specification states only requirements that every Building Block inherits."
        documentation: "Evidence: the review of the Working Group."
        test:
      - id:
        key: specification-framework
        status: DRAFT
        level: OPTION
        observability: AUDITABLE
        mutability: EXTENSIBLE
        statement: "The specification states requirements whose subject is a GovStack publication, with an option for every type of publication in *GovStack Namespaces*."
        documentation: "Evidence: the review of the Architecture Working Group."
        test:
references:
  - ISO/IEC/IEEE 29148:2018, Systems and software engineering — Life cycle processes — Requirements engineering
  - IEEE Std 1233-1998, IEEE Guide for Developing System Requirements Specifications
  - IEEE Std 830-1998, IEEE Recommended Practice for Software Requirements Specifications
---

{% hint style="info" %}
This page is a draft. *Requirement status* describes the model adopted in ARCH-ADR-5 (`ADR/ARCH-ADR-5.md`). *Observability* and *Interaction types* follow ARCH-ADR-8 (`ADR/ARCH-ADR-8.md`), which has been decided. *Options*, the `OPTION` level and option ids follow ARCH-ADR-6 (`ADR/ARCH-ADR-6.md`), which has been decided.
{% endhint %}

The requirements are the normative content of a Building Block specification. A software solution is assessed against them, and nothing else in the specification makes a software solution conformant or not. This page says what a requirement is, how its statement is written, which classifiers it carries, how it is identified, how to record a choice, and how to record, optionally, what kind of interaction it asks for.

## What a requirement is

A requirement is a single, verifiable statement of something the Building Block software does or is. Its subject is always the Building Block software, as delimited in *Subject and applicability* in the scope ([Purpose, Scope and Technical Overview, *Subject and applicability*](purpose-scope-and-technical-overview.md#subject-and-applicability)). A statement whose subject is a person, an organisation or another system is not a requirement of this specification, because nobody can submit that subject for assessment.

Each requirement belongs to exactly one functionality, and lives in that functionality's file in the `functionalities/` folder of its module, the core or an extension ([Modules and Functionalities, *Functionality files*](modules-and-functionalities.md#functionality-files)). Requirements every Building Block shares, such as transport security or structured logging, are cross-functional requirements. They live in `govstack:spec:cfr` and are inherited, not restated.

The requirements of this publication and of the Cross-Functional Requirements have other subjects. The subject of a requirement of the Specification Framework is a GovStack publication, which is submitted for assessment to the GovStack compiler and to its reviewers. The rest of this page applies to it in the same way ([Technical Overview](../../../../introduction/technical_overview.md)).

## Writing the statement

### Structure

A requirement states a **capability**: what the Building Block software does, without saying how. The capability may be qualified by a **condition**, a measurable attribute that only has meaning in relation to the capability, and bounded by a **constraint**, a limit imposed from outside, such as an existing interface, a law or a referenced standard (IEEE 1233, 6.1).

The statement follows the sentence pattern of ISO/IEC/IEEE 29148, 5.2.4:

> [Condition] [Subject] [Action] [Object] [Constraint of action]

*When System Q requests an item* [condition], *the Example Building Block* [subject] *shows the End User* [action] *every requested attribute* [object] *before any attribute is sent* [constraint].

Only the subject and the action are always present. Conditions and constraints that do not fit in one sentence go into the `documentation` field of the requirement, labelled "Condition:" or "Constraint:", so that the limits of the requirement are explicit when it is assessed.

### Obligation

The obligation of a requirement is carried by its `level` classifier, not by the verb in its statement. GovMarket and the compliance tooling read the classifier. Write the statement in the plain present tense, "The Example Building Block keeps …", or with an RFC 2119 keyword, but never rely on the keyword alone to say whether the requirement is mandatory. Where a sentence in the `documentation` needs its own obligation, such as "a software solution MAY additionally …", use the RFC 2119 keywords in capitals.

### Words to avoid

These break the requirement's meaning or make it impossible to verify (ISO/IEC/IEEE 29148, 5.2.7):

| Class | Examples | Instead |
|---|---|---|
| Superlatives and comparatives | best, most, better than | A measurable threshold |
| Subjective terms | user friendly, easy, efficient | The observable property that would make it so |
| Vague pronouns | it, this, that | Name the thing |
| Ambiguous combinations | and/or, almost always | Separate requirements, or a stated condition |
| Open-ended terms | provide support for, as a minimum, etc. | The complete list |
| Loopholes | if possible, as appropriate | A condition under which the requirement applies |
| Unqualified totality | all, always, never, every | Keep only if it is meant and testable |
| Incomplete references | "according to the standard" | The standard, its version and the clause |

### Checklist

A requirement is ready for review when it has every property in this table (ISO/IEC/IEEE 29148, 5.2.5; IEEE 830, 4.3).

| Property | Means | How a GovStack requirement shows it |
|---|---|---|
| Necessary | Removing it would leave a capability unfulfilled | It realises its functionality, and no other requirement covers it |
| Appropriate | Its detail matches the level of the Building Block | It names a contract, not a design or a technology |
| Unambiguous | It can be read in only one way | It uses the terms of `terminology.yml` and none of the words above |
| Complete | Nothing outside it is needed to understand it | Conditions and constraints are in the statement or in its `documentation` |
| Singular | It states one capability, characteristic or constraint | One subject, one action, one object |
| Feasible | It can be met within known technical limits | The Working Group has seen it met, or can say how it would be |
| Verifiable | A finite, repeatable procedure can show it is met | Its `observability` is set, and a test or a list of evidence follows from it |
| Correct | It is something the Building Block software must do | It does not contradict an `IMMUTABLE` requirement it inherits |
| Conforming | It follows this page | Fields, classifiers and sentence pattern as described here |
| Traceable | Its origin and its uses can be followed | It has an `id`, belongs to a functionality, and names its contract when the contract is defined elsewhere |

The requirements of a specification are also checked as a set. Together with the cross-functional requirements they inherit, they leave no functionality without requirements, contain no two requirements that contradict each other, and use one term for one concept throughout (ISO/IEC/IEEE 29148, 5.2.6).

### Common mistakes

- **The wrong subject.** "The End User MUST be able to add items" cannot be assessed, because its subject is a person. Write "The Example Building Block accepts items from …"
- **Two obligations in one.** "The Example Building Block stores and encrypts items" is two requirements, which may have different levels and different tests
- **A goal instead of a requirement.** "The Example Building Block is secure" has no pass or fail. Either state what makes it so, or leave it to the cross-functional requirements
- **Restating an inherited requirement.** A cross-functional requirement is inherited through `extends`. Restate it only to tighten an `EXTENSIBLE` one, and cite it when you do
- **Naming a product.** "The Example Building Block uses <product name>" binds every software solution to a vendor. Name the contract the product implements
- **A condition in the statement.** "When the Example Building Block accepts items of Kind B, it checks…" hides from the compiler and the test harness that the requirement binds only some software solutions. Write the requirement in an extension ([Modules and Functionalities, *Requirements that look conditional*](modules-and-functionalities.md#requirements-that-look-conditional))

## In the front matter

```yaml
requirements:
  - id: '4'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: IMMUTABLE
    interaction: CONSUMED_API
    contract: govstack:ra:example#status-lookup
    statement: The Example Building Block checks the status of an item with Registry R before sending it to System Q.
    documentation: |
      Condition: the item carries a status reference.
      Constraint: a status that cannot be retrieved is treated as unknown, and the item is not sent as valid.
    api_operation_id:
    test:
```

`test` is the path of a test under `resources/`. In the Specification Framework it is a list of the compiler checks that verify the requirement, such as `[toc_parser#req-3]`, because the compiler is what assesses a publication.

## Classifiers

Every requirement carries the following fields in the front matter of its functionality file, except `interaction`, which is optional.

| Field | Values | Default | Answers |
|---|---|---|---|
| `id` | A number, or `n.m` for an option | none until accepted | Which requirement, see *Requirement Identifiers* |
| `status` | DRAFT, CANDIDATE, ACCEPTED, WITHDRAWN, PUBLISHED, DEPRECATED | DRAFT | Where it stands in its life cycle |
| `level` | REQUIRED, RECOMMENDED, OPTION | RECOMMENDED | Whether a software solution fails without it, or, for an option, that its variation point decides |
| `observability` | OBSERVABLE, AUDITABLE | OBSERVABLE | Whether it is verified from outside the running system, or by inspecting evidence |
| `mutability` | IMMUTABLE, EXTENSIBLE, REPLACEABLE, INAPPLICABLE | REPLACEABLE | What an extending specification may do with it |
| `interaction` (optional) | SERVICE_API, CONSUMED_API, PROTOCOL, EVENT, USER_INTERFACE, DEVICE, FILE, INTERNAL | none, left empty | Where it is exercised: across which boundary, or at none |

`interaction` is metadata, not a classifier: it helps whoever writes the tests, and takes no part in compliance.

Each classifier takes exactly one value at a time. A requirement without an explicit value takes the default, and writing the default explicitly is not a change. Every other change of a classifier requires a new version of the specification; [Versions and Changes, *Classifier changes*](versions-and-changes.md#classifier-changes), says which one.

### Requirement level

The level says how strongly a conformant software solution is bound.

**REQUIRED** - every conformant software solution meets the requirement exactly as written. A software solution that fails a single published REQUIRED requirement is not GovStack compliant.

**RECOMMENDED** - the requirement improves a software solution, and a software solution may skip it. GovMarket reports the share of published RECOMMENDED requirements a software solution meets, as an additional signal for buyers.

**OPTION** - the requirement is one of the options of a variation point. It does not bind on its own: a software solution meets at least `min` of the options, and the variation point fails if it does not. An option that a software solution declares is assessed and reported like any requirement. Only options use this level, and every option uses it (see *Options*).

### Requirement status

The status says where the requirement stands in its approval life cycle. It is independent of the level: a draft already records the level it is intended to have, and approving it does not change that level.

Two events divide the life cycle. **Acceptance** gives the requirement its number. **Publication**, the first release that contains it, makes the record permanent.

| Status | Numbered | Takes part in compliance | Meaning |
|---|---|---|---|
| `DRAFT` | No | No | A proposal still being written. Statement and classifiers may change freely |
| `CANDIDATE` | No | No | A proposal the authors consider complete, submitted to the Working Group for review. Implementations may experiment against it |
| `ACCEPTED` | Yes | No | Approved by the Working Group as well formed and as stating what stakeholders need. Merged, but not yet in a released version |
| `WITHDRAWN` | If it was accepted | No | Abandoned before publication. If it had a number, the number is skipped for good |
| `PUBLISHED` | Yes | Yes | In a released version of the specification |
| `DEPRECATED` | Yes | No | Published once, and no longer applies. It keeps its number, statement and level, so that an audit of a past compliance claim can see what was demanded |

| From | To | When |
|---|---|---|
| `DRAFT` | `CANDIDATE` | the authors submit it for review |
| `DRAFT` | `WITHDRAWN` | the authors abandon it |
| `CANDIDATE` | `DRAFT` | the review returns it for rework |
| `CANDIDATE` | `WITHDRAWN` | the review rejects it |
| `CANDIDATE` | `ACCEPTED` | the review accepts it; the next free number is issued |
| `WITHDRAWN` | `DRAFT` | an unnumbered proposal is reopened |
| `ACCEPTED` | `PUBLISHED` | a version of the specification containing it is released |
| `ACCEPTED` | `WITHDRAWN` | it is abandoned, split, merged or rewritten in intent before release |
| `PUBLISHED` | `DEPRECATED` | it is retired |
| `DEPRECATED` | `PUBLISHED` | it is reinstated under its own number, in a released version |

No other transition is permitted. A numbered requirement never returns to `DRAFT` or `CANDIDATE`, and a published requirement is never withdrawn, only deprecated. A released specification may contain unnumbered requirements so that implementations can experiment with them; they are marked as not normative and have no compliance test.

### Observability

The observability says how compliance with the requirement is confirmed. Every requirement has one, because GovMarket and the assessor need to know whether to test the requirement or to ask for evidence. A Building Block is assessed as a black box wherever possible.

**OBSERVABLE** - compliance can be verified by interacting with the running system, without access to its source code, configuration or infrastructure: through API calls, protocol exchanges or behavioural tests. An observable requirement is verified in one of three ways, in order of preference:

- **Automatically testable.** A script or compliance tool checks it.
- **Manually testable.** A documented procedure with a clear pass or fail outcome, which anyone following the steps reproduces.
- **Operationally observable.** Evidence or behaviour observed at run time, where the outcome may not be binary or exactly reproducible.

**AUDITABLE** - compliance cannot be determined from external behaviour alone, and requires inspecting architecture documentation, source code, deployment configuration, access control policies or third-party audit reports. Each AUDITABLE requirement lists in its `documentation` the evidence a vendor produces, so that the assessment stays deterministic even when it is manual.

`OBSERVABLE` is the default. `AUDITABLE` is always written explicitly, because it asks the vendor for evidence.

Prefer an observable formulation where one exists. "The Example Building Block keeps items across a restart" is observable; "The Example Building Block stores items in a database" is not, and it also names a design.

### Mutability

Every Building Block specification extends the cross-functional requirements, and may itself be extended by a national or sectoral specification. The mutability says what an extending specification may do with an inherited requirement.

**IMMUTABLE** - the requirement is frozen. Later versions may clarify its wording but not change its intent, scope, inputs or outputs. Integrations built against it keep working across all minor and patch releases.

**EXTENSIBLE** - an extending specification may add constraints or features without changing the original text. An extension may tighten the requirement, never broaden it, and the tests of the extension still confirm the base behaviour.

**REPLACEABLE** - an extending specification may replace how the requirement is met, as long as its external contract, its inputs, outputs and behaviour, stays the same. This allows a technology to be substituted where policy or the local ecosystem demands it.

**INAPPLICABLE** - used only in an extending specification. It switches off an inherited `EXTENSIBLE` or `REPLACEABLE` requirement for that specification, without altering the parent text, and records why.

An extending requirement cites the requirement it extends, replaces or switches off, for example `govstack:spec:bb:example#req-1 extends govstack:spec:cfr:data#req-3`.

## Requirement Identifiers

Each requirement has an identification number, unique within its specification, in its `id` field. The number together with the identifier of the specification identifies the requirement wherever it is cited, for example `govstack:spec:bb:example#req-7`. Procurement documents and laws cite requirements this way, and the citation has to resolve to the same rule years later.

A requirement receives its number when it is accepted (see *Requirement status*). Working Groups follow these rules:

1. **A new requirement takes the next free number.** That is one higher than the highest number the specification has ever used, including deprecated and withdrawn requirements. Check the default branch of the repository, not only the last release, because another pull request may already have taken a number.
2. **A requirement is never removed.** A published requirement that no longer applies keeps its number and its text, and its status becomes `DEPRECATED`.
3. **A number is never reused.** If a deprecated rule becomes relevant again, it is reinstated under its own number.
4. **A requirement is never renumbered.** Moving a requirement to another file, or reordering requirements, keeps its number. Numbers do not have to follow the order of the text.
5. **The intent of an `IMMUTABLE` requirement does not change.** Its wording may be clarified.

The GovStack compiler checks rules 1 to 4 on every pull request and every release. A release that removes, reuses or renumbers a requirement fails to compile. For rule 5 the compiler reports every change of wording to an `IMMUTABLE` requirement, and the reviewers judge whether the intent changed.

An **option** of a variation point (see *Options*) is numbered from its variation point: the variation point's number, a full stop, and the option's own number. The options of requirement 30 are 30.1, 30.2 and 30.3, cited as `govstack:spec:bb:example#req-30.2`. Rules 2 to 5 apply to option numbers within their variation point: an option number is never removed, reused or renumbered.

Until the Architecture Working Group decides otherwise, a specification uses one sequence of numbers for all its requirements, and options do not take numbers from it.

### Requirement identifier checks

A requirement keeps its identifier for the life of a specification. It is never removed,
renumbered or reused (see *Requirement Identifiers*). The compiler enforces
this for every specification.

**The baseline.** The compiler compares a specification with its **last released version, as
published**. On every release it publishes an index of the version's requirements alongside the
book, at `<version url>/requirements.json`:

```json
{
  "urn": "govstack:spec:bb:wallet",
  "version": "1.2.0",
  "requirements": [
    { "id": "1", "status": "PUBLISHED", "level": "REQUIRED", "mutability": "IMMUTABLE",
      "statement": "..." },
    { "id": "2", "status": "DEPRECATED", "level": "RECOMMENDED", "mutability": "EXTENSIBLE",
      "statement": "..." }
  ]
}
```

To find the baseline, the compiler looks up the version marked `latest` in the GovStack Index
and fetches that version's requirement index from its URL. Release records in the GovStack Index are never changed, and a
published version does not change. The baseline therefore cannot be altered by editing the
repository or its history.

**The checks.** Compared with the baseline:

| # | Check | On failure |
|---|---|---|
| 1 | Every identifier is unique within the specification. | Error |
| 2 | Every identifier in the baseline is still present, whatever its status. A requirement that no longer applies is marked `DEPRECATED`, not removed. | Error |
| 3 | Every identifier not in the baseline is higher than the highest identifier in the baseline. | Error |
| 4 | A requirement that is `IMMUTABLE` in the baseline has the same statement. | Warning for the reviewers, who judge whether the intent changed |

**Pull requests.** On a pull request the compiler also runs checks 1 and 3 against the default
branch. Two pull requests that each take the next free number cannot both merge: the second one
fails and takes the next number.

**First release.** A specification with no released version has no baseline. The compiler runs
check 1 only, and the first release sets the baseline.

**Drafts and release candidates.** A draft or a release candidate does not set a baseline.
Requirements are not final until they are in a released version, so a Working Group can still
renumber or remove a requirement it introduced in a release candidate.

## Options

{% hint style="info" %}
This section describes the mechanism adopted in ARCH-ADR-6 (`ADR/ARCH-ADR-6.md`, Approach 1).
{% endhint %}

Some requirements let a software solution choose how to meet them: "the Example Building Block accepts items of at least one of these kinds". The software solution cannot skip the requirement, but it chooses which kinds.

| Term | Means | `level` | `interaction` and `test` |
|---|---|---|---|
| **Variation point** | A requirement a software solution meets by meeting at least `min` of its options. Its options are listed beneath it | `REQUIRED` or `RECOMMENDED` | None. It is verified by counting the options that pass |
| **Option** | One of the choices a variation point permits. A software solution chooses among the options, but cannot decline them all | `OPTION` | Its own, unless it is met by claiming an extension |

### Writing a variation point

A variation point has a `select` and an `options` list. Its options are indented beneath it, each with `level: OPTION` and an id made of the variation point's id and its own number (see *Requirement Identifiers*). An option that is named elsewhere, in a conformance declaration or an extending specification, has a `key`.

```yaml
  - id: '30'
    status: ACCEPTED
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: The Example Building Block accepts items of at least one of the kinds in requirements 30.1 to 30.3.
    select:
      min: 1
    options:
      - id: '30.1'
        key: kind-a
        status: ACCEPTED
        level: OPTION
        observability: OBSERVABLE
        interaction: FILE
        statement: The Example Building Block accepts an item of Kind A from an imported file.
        test: resources/tests/functionality-a/30.1-kind-a.feature
      - id: '30.2'
        key: kind-b
        status: ACCEPTED
        level: OPTION
        observability: OBSERVABLE
        interaction: FILE
        statement: The Example Building Block accepts an item of Kind B from an imported file.
        test: resources/tests/functionality-a/30.2-kind-b.feature
      - id: '30.3'
        key: kind-p
        status: ACCEPTED
        level: OPTION
        observability: OBSERVABLE
        extension: extension-x
        statement: The Example Building Block obtains items of Kind P from System P as Extension X specifies.
```

| Field | On | Content |
|---|---|---|
| `select` | a variation point | `min`, the number of options a software solution meets, default 1 |
| `options` | a variation point | Its options, indented beneath it |
| `key` | an option that is named elsewhere | A short lowercase identifier, unique across the options and extensions of the specification, never reused or changed once published |
| `extension` | an option | The id of an extension. The option is met by claiming the extension and passing its tests |

### Options met by claiming an extension

An option with `extension` is met when the software solution claims that extension and passes its `PUBLISHED` requirements. It has no `interaction` or `test` of its own, but its statement still says in one sentence what the software solution does, so that the variation point reads in full without opening the extension. Only a `PUBLISHED` extension can be claimed, so the option cannot be met before its extension is published.

Use an extension for an option when the option needs counterparts that follow a given protocol or trust infrastructure, or brings requirements, workflows, data structures or APIs of its own. Otherwise use a plain option: nothing has to be declared, documented or assessed separately. See [Modules and Functionalities, *Options met through an extension*](modules-and-functionalities.md#options-met-through-an-extension).

### Rules

1. A variation point has at least two options, and `select.min` is at least 1. A choice a software solution may skip entirely is a set of `RECOMMENDED` requirements, or an extension.
2. A variation point states the choice and nothing else. It has no `interaction`, `api_operation_id` or `test`.
3. An option has `level: OPTION`, sits in the `options` list of its variation point, and follows every rule of *Writing the statement*. It has no `select` and no `options` of its own: a choice that follows from an option is a separate variation point, placed where it applies.
4. Every option of a variation point in a core functionality may be met by claiming an extension. A software solution then claims at least `min` of those extensions to conform, and the specification says why ([Modules and Functionalities, *Autonomous Building Blocks*](modules-and-functionalities.md#autonomous-building-blocks)).
5. A software solution declares the options it meets in the same conformance declaration as its extensions. Only `PUBLISHED` options count towards `min`.
6. A variation point is an open set. A minor release may publish a new option, so a dependent relies on the options a software solution declares, not on the options listed today ([Versions and Changes, *Classifier changes*](versions-and-changes.md#classifier-changes)).

"Option" is a noun here, never the adjective "optional": an option is not something a software solution may skip, and it is not an extension, though it may be met by claiming one.

ARCH-ADR-6 gives the full rules, including narrowing a variation point in an extending specification, compiler checks, and how changes are versioned.

## Interaction Types

The interaction type says where a tester has to stand to see the requirement met. A requirement that asks the Building Block software to offer an endpoint is checked by calling it. One that asks it to call another system's API is checked by standing in for that system. One that concerns how the system keeps its data is checked at no boundary at all. Recording this tells the reader which contract the requirement depends on, tells the assessor what the test set-up needs, and lets a specification be checked for interfaces that no requirement realises.

**When to fill it in.** The field is optional, and a requirement without it is complete. Fill it in when someone will use it, for example when the Working Group plans to write test cases, and where the answer is known. Leave it empty when the information is not there: a guessed value misleads the test author, and an empty one does not. The same goes for AI tools, which must not invent it.

The list of types is not final. It comes from a requirements-engineering standard, and will be revised as writing tests shows which distinctions are needed (see question 1 at the end).

| Type | The Building Block software … | Contract usually lives in | A test needs |
|---|---|---|---|
| `SERVICE_API` | offers an API operation that others call | This specification, `resources/api.yml` | A client that calls the Building Block software |
| `CONSUMED_API` | calls an API operation of another Building Block or system | The counterpart's specification | A stand-in for the counterpart that records the calls |
| `PROTOCOL` | takes a role in a multi-party exchange defined for a domain | A Domain Reference Architecture or an external standard | A simulator of the other roles |
| `EVENT` | publishes or subscribes to a message | This specification, or the publishing Building Block's | A broker, or a stand-in publisher or subscriber |
| `USER_INTERFACE` | presents something to a person, or takes input from one | This specification, as far as it is specified at all | A documented manual procedure, or a scripted user |
| `DEVICE` | interacts with hardware, such as a card reader, a biometric sensor or a secure element | This specification, or an external standard | Reference hardware, or a device simulator |
| `FILE` | reads or writes a file or data package in a defined format | This specification, or an external standard for the format | Sample files, and a validator for the files produced |
| `INTERNAL` | has a characteristic that does not cross any boundary | This specification | Indirect observation, or evidence artefacts |

The first seven types are the interface types of the optional *Interfaces* table in the introduction of each module ([Modules and Functionalities, *The introduction of a module*](modules-and-functionalities.md#the-introduction-of-a-module)). When the table is present, a requirement of the module that carries any type except `INTERNAL` realises one of the interfaces listed there.

### Deciding the type

Ask in order, and stop at the first yes:

1. Is the requirement an obligation of a role in an exchange defined by a Domain Reference Architecture or an external standard? Then `PROTOCOL`, even if the exchange is carried over API calls. The protocol is the contract, and the calls are part of it.
2. Does another party call the Building Block software? Then `SERVICE_API`.
3. Does the Building Block software call another party? Then `CONSUMED_API`.
4. Does the exchange happen through published messages rather than calls? Then `EVENT`.
5. Is the other party a person? Then `USER_INTERFACE`.
6. Is the other party a piece of hardware? Then `DEVICE`.
7. Does the requirement concern a file or data package that the Building Block software reads or produces? Then `FILE`.
8. Otherwise, `INTERNAL`.

Rules, for the requirements that carry an interaction type:

1. A requirement has at most one interaction type. A variation point, and an option met by claiming an extension, have none (see *Options*). A requirement that seems to need two usually holds two requirements: one for the exchange, and one for what the Building Block software does with its result.
2. A requirement of type `SERVICE_API` names its operation in `api_operation_id`, and that operation exists in `resources/api.yml`.
3. A requirement of type `CONSUMED_API`, `PROTOCOL`, `DEVICE` or `FILE` whose contract is defined elsewhere names that contract in `contract`: a publication identifier with the operation, role or section, or a document listed in `references.md`.
4. When the introduction of a module has an *Interfaces* table, every interface in it is realised by at least one requirement of the module, of the matching type if the requirement carries one, and every requirement that carries a type other than `INTERNAL` realises an interface listed in it.
5. Interfaces inherited from the cross-functional requirements, such as logging and monitoring, are not given an interaction type here. They belong to the requirements of `govstack:spec:cfr`.

Guidance:

- A file exchanged over a network, for example uploaded through an API operation, is two requirements: one `SERVICE_API` or `CONSUMED_API` for the transfer, and one `FILE` for the format. The format can change without the operation changing, and the reverse
- `INTERNAL` does not mean `AUDITABLE`. Persistence across a restart is internal, but a tester can see it by restarting the system and reading the item back. Choose `observability` separately
- `USER_INTERFACE` requirements state what a person must be shown or asked, not how the screen looks. Layout, wording and accessibility of the screen belong to the cross-functional requirements or to the deployment
- `DEVICE` is for hardware the Building Block software interacts with. Hardware reached through an operating system service, such as a platform key store, is still `DEVICE` when the requirement depends on the hardware's properties, and `INTERNAL` when it does not
- When a protocol is realised by a functionality of an extension, its `PROTOCOL` requirements all sit in that extension ([Modules and Functionalities, *Extensions*](modules-and-functionalities.md#extensions))

### Examples

Requirements for the abstract Example Building Block (`resources/abstract_example.md`), one per type.

| Type | Statement | `contract` or `api_operation_id` |
|---|---|---|
| `SERVICE_API` | The Example Building Block returns the list of items it holds, with their identifier and creation time. | `api_operation_id: listItems` |
| `CONSUMED_API` | The Example Building Block checks the status of an item with Registry R before sending it to System Q. | `govstack:ra:example`, status lookup |
| `PROTOCOL` | The Example Building Block answers a request from System Q as defined in Protocol Q. | `govstack:ra:example`, Protocol Q, section <n> |
| `EVENT` | The Example Building Block publishes an event when an item is deleted. | `resources/events.yml`, `item.deleted` |
| `USER_INTERFACE` | The Example Building Block shows the End User every attribute System Q requests before the End User approves sending it. | |
| `DEVICE` | The Example Building Block generates and keeps its signing key in a hardware-backed key store, where the device has one. | |
| `FILE` | The Example Building Block exports the items it holds as a file in the format defined in *Data structures*. | |
| `INTERNAL` | The Example Building Block keeps every stored item across a restart. | |

### How the type is used elsewhere

| Where | Use |
|---|---|
| *Interfaces* in the introduction of a module, when present | Each interface is realised by at least one requirement, of the matching type if the requirement carries one. A row with none is missing its requirements |
| Compliance tests | Where it is filled in, the type tells the test author which harness the requirement needs: client, stand-in, simulator, reference hardware, sample files or evidence |
| Versioning | The rules in *Interface changes* ([Versions and Changes, *Interface changes*](versions-and-changes.md#interface-changes)) apply to every requirement that names an operation in `api_operation_id`, whether or not it carries a type. Changes to any other contract a requirement depends on are judged by the same question: does an existing software solution or counterpart break? |
| Extensions | A software solution that claims only the core never needs a harness for requirements that are only in extensions |
