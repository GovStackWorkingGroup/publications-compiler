# Requirements parser

Reads the functionality files of a specification (spec profile). A functionality file describes one functionality. Its requirements are in the YAML front matter, and its body describes the functionality, its workflows and its data structures. A functionality file is a Markdown file in the `functionalities/` folder of a module, the core or an extension (`modules_parser.md`), or, in the legacy layout, under `requirements/` (`repository_layout#req-19`).

The rules are set in the Specification Framework:

| Chapter | Sets |
|---|---|
| *Structure of Specifications*, *Functionality files* | The file format |
| *Requirements* | What a requirement is, how its statement is written, its identifier, its classifiers, its interaction type, and options |
| *Functionalities and Extensions* | Capabilities, and the core and extensions functionalities belong to |

Some checks follow architecture decisions, and each such check names its decision. The Architecture Working Group has adopted ARCH-ADR-5 (requirement status and numbering), ARCH-ADR-6 (options), ARCH-ADR-7 (core and extensions) and ARCH-TDR-1 (capabilities). ARCH-ADR-8 (verification inferred from `interaction`) and ARCH-ADR-9 (conditional requirements, which ARCH-ADR-6 no longer covers) are proposed and not yet taken.

```yaml
---
title: <functionality name>
description: |
   <description from the business point of view>
realises: [] # ids of capabilities declared in metadata.yml
conformance: CORE # CORE, EXTENSION; must agree with the folder of the file
extension: # id of the extension, the name of its folder; only when conformance is EXTENSION
applies_when: [] # optional (ARCH-ADR-9, proposed): keys of options or ids of extensions; applies to every requirement in the file
requirements:
  - id: '1'
    status: ACCEPTED # DRAFT, WITHDRAWN, CANDIDATE, ACCEPTED, PUBLISHED, DEPRECATED
    level: RECOMMENDED # RECOMMENDED, REQUIRED; OPTION on options only
    mutability: # IMMUTABLE, EXTENSIBLE, REPLACEABLE, INAPPLICABLE
    interaction: # SERVICE_API, CONSUMED_API, PROTOCOL, EVENT, USER_INTERFACE, DEVICE, FILE, INTERNAL
    contract: # where the contract is defined, when it is defined elsewhere
    applies_when: [] # optional (ARCH-ADR-9, proposed): the requirement applies if the solution meets any of these
    applies_when_all: [] # optional (ARCH-ADR-9, proposed): the requirement applies only if the solution meets all of these
    statement: <one sentence>
    documentation: <Markdown; for an INTERNAL requirement, the evidence a vendor produces>
    api_operation_id:
    test:
  - id: '30' # a variation point: no interaction, api_operation_id or test
    status: ACCEPTED
    level: REQUIRED
    mutability: EXTENSIBLE
    statement: <one sentence naming the choice>
    select:
      min: 1 # default 1
    options:
      - id: '30.1'
        key: pass # optional: only when the option is named elsewhere, such as in a conformance declaration or an extending specification
        status: ACCEPTED
        level: OPTION
        interaction: FILE
        statement: <one sentence>
        test:
      - id: '30.2'
        key: vc
        status: ACCEPTED
        level: OPTION
        extension: verifiable-credentials # met by claiming this extension: no interaction or test
        statement: <one sentence>
---
```

## Functionality fields

- requirements_parser#req-1: fail if a functionality file has no front matter, no `title`, or no `requirements` list.
- ~~requirements_parser#req-2~~: `DEPRECATED`. `capability` is renamed `description`, see req-22.
- ~~requirements_parser#req-3~~: `DEPRECATED`. `cardinality` is replaced by `select` on a variation point (ARCH-ADR-6), see req-41.
- requirements_parser#req-4: fail if two functionality files have the same `title`, in the same module or in different ones.
- requirements_parser#req-5: accept a `requirements` list with no entries only if the body is not empty, and warn.
- requirements_parser#req-22: warn if `description` is missing or empty. If the file has `capability` and no `description`, read `capability` as `description`, and warn that the field is renamed (ARCH-TDR-1).
- ~~requirements_parser#req-41~~: `DEPRECATED`. `select` has no `max` (ARCH-ADR-6), see req-71.
- requirements_parser#req-71: warn if a functionality file has `cardinality`, and do not read it. The message says that a choice between requirements is a variation point with `select` (ARCH-ADR-6), that `ONE_OF` and `ONE_OR_MORE` both become `min: 1`, and that `ONE_OF` loses its limit of one, because a variation point has no maximum.

### Capabilities

A functionality names the capabilities it realises. Capabilities are declared in `metadata.yml` (`metadata_parser#req-24`). *Functionalities and Extensions*, *Capabilities and functionalities*, rules 1 and 2.

- requirements_parser#req-23: fail if `realises` is missing, empty, or not a list of strings.
- requirements_parser#req-24: fail for every id in `realises` that is not declared under `capabilities` in `metadata.yml`.
- requirements_parser#req-25: fail for every capability declared in `metadata.yml` that no functionality realises.
- requirements_parser#req-26: if `metadata.yml` declares no capabilities, skip req-23 to req-25 and warn once, so that specifications written before ARCH-TDR-1 stay valid.

### Core and extensions

A functionality is in the core or in one extension (ARCH-ADR-7). Its `conformance` and `extension` fields say which, and the folder its file sits in says it again: `modules/core/functionalities/` or `modules/extensions/<id>/functionalities/`. The modules are read by `modules_parser.md`, which also fails when the fields and the folder disagree (`modules_parser#req-14` and `req-15`).

- ~~requirements_parser#req-27~~: `DEPRECATED`. `conformance` is no longer read (ARCH-ADR-7), see `conformance_profile_parser#req-17`.
- ~~requirements_parser#req-28~~: `DEPRECATED`. As req-27.
- ~~requirements_parser#req-29~~: `DEPRECATED`. `extension` on a functionality is no longer read (ARCH-ADR-7), see `conformance_profile_parser#req-17`.
- ~~requirements_parser#req-30~~: `DEPRECATED`. The core is a profile folder with at least one functionality, see `conformance_profile_parser#req-4` and `req-8`.
- ~~requirements_parser#req-31~~: `DEPRECATED`. An extension is a profile folder with at least one functionality, see `conformance_profile_parser#req-4`.
- requirements_parser#req-67: fail if `conformance` is set and is not `CORE` or `EXTENSION`. Compare without regard to case, and warn if the value is not in capitals. Treat a missing or empty `conformance` as `CORE`, so that specifications written before ARCH-ADR-7 stay valid.
- requirements_parser#req-68: fail if `extension` is set and `conformance` is not `EXTENSION`, and if `conformance` is `EXTENSION` and `extension` is missing or empty.
- requirements_parser#req-69: fail if `extension` is not the `id` of an extension, declared in `modules/extensions/<id>/introduction.md` (`modules_parser#req-19`). In the legacy layout, see `modules_parser#req-1`.
- requirements_parser#req-32: warn for every extension none of whose requirements is `REQUIRED`. Claiming it guarantees nothing, and its requirements may be better written as `RECOMMENDED` requirements in the core.

## Requirement fields

- ~~requirements_parser#req-6~~: `DEPRECATED`. A requirement may have no `id` while it is unnumbered, see req-33 and req-34.
- requirements_parser#req-33: fail if a requirement has no `statement`.
- requirements_parser#req-34: check `id` against `status` (*Requirements*, *Requirement status*; ARCH-ADR-5). Fail if a `DRAFT` or `CANDIDATE` requirement has an `id`, and if an `ACCEPTED`, `PUBLISHED` or `DEPRECATED` requirement has none. A `WITHDRAWN` requirement may have either. This applies to options, each with its own `status`.
- requirements_parser#req-7: when `id` is set on a requirement that is not an option, fail if it is not a string of decimal digits without a leading zero. Accept an unquoted YAML integer and warn that it should be quoted. The `id` of an option is checked by req-48.
- requirements_parser#req-8: fail if a classifier has a value outside its list. The lists and defaults are set in *Requirements*, *Classifiers*:

  | Field | Values | Default when missing or empty |
  |---|---|---|
  | `status` | `DRAFT`, `WITHDRAWN`, `CANDIDATE`, `ACCEPTED`, `PUBLISHED`, `DEPRECATED` | `DRAFT` |
  | `level` | `REQUIRED`, `RECOMMENDED`, `OPTION` (ARCH-ADR-6, options only, see req-46) | `RECOMMENDED`; `OPTION` for an option |
  | `observability` | `OBSERVABLE`, `AUDITABLE`; read only under req-63 (ARCH-ADR-8) | `AUDITABLE` |
  | `mutability` | `IMMUTABLE`, `EXTENSIBLE`, `REPLACEABLE`, `INAPPLICABLE` | `REPLACEABLE` |
  | `interaction` | `SERVICE_API`, `CONSUMED_API`, `PROTOCOL`, `EVENT`, `USER_INTERFACE`, `DEVICE`, `FILE`, `INTERNAL` | none, see req-35 |

- requirements_parser#req-9: apply the defaults in req-8 to a missing or empty classifier, and report each default applied as a warning, so that the Working Group sees the classifier it did not choose.
- requirements_parser#req-10: compare classifier values without regard to case, and warn if a value is not in capitals.
- requirements_parser#req-11: fail if `mutability` is `INAPPLICABLE` in a specification that does not extend another. *Requirements*, *Mutability*: it is "used only in an extending specification".
- requirements_parser#req-35: warn if `interaction` is missing or empty. Apply no default: the interaction type says where a tester has to stand, and a guessed one would mislead. Skip this check for a variation point (req-45) and for an option met by claiming an extension (req-50).
- requirements_parser#req-36: if a requirement has the field `type`, warn that it is replaced by `interaction`, and do not read it as `interaction`. The message suggests `SERVICE_API` for `WEBSERVICE`, `INTERNAL` for `FUNCTIONAL`, and one of the other boundary types for `INTERFACE`.
- ~~requirements_parser#req-12~~: `DEPRECATED`. `type` is replaced by `interaction`, see req-37.
- requirements_parser#req-37: fail if `interaction` is `SERVICE_API` and `api_operation_id` is empty. *Requirements*, *Interaction types*, rule 2.
- requirements_parser#req-38: warn if `api_operation_id` is set and `interaction` is not `SERVICE_API`.
- requirements_parser#req-39: warn if `interaction` is `CONSUMED_API`, `PROTOCOL`, `DEVICE` or `FILE` and `contract` is empty. The message says to name the contract, or to ignore the warning if this specification defines it. *Requirements*, *Interaction types*, rule 3.
- requirements_parser#req-13: fail if `api_operation_id` is not the `operationId` of an operation in an OpenAPI file under `resources/`.
- ~~requirements_parser#req-14~~: `DEPRECATED`. Whether a requirement needs a test follows from `interaction` (ARCH-ADR-8), see req-60; for a specification without `interaction`, req-63.
- requirements_parser#req-15: fail if `test` is not empty and is not a path to a file that exists under `resources/`.
- requirements_parser#req-16: warn for every key of a requirement not listed in req-8 or in the template above.

## Verification

How a requirement is verified follows from its `interaction` (ARCH-ADR-8). A requirement whose `interaction` crosses a boundary is observed at that boundary. An `INTERNAL` requirement cannot be seen at any boundary and is audited against the evidence its `documentation` lists. Building Block specifications no longer set `observability`. The cross-functional requirements (`govstack:spec:cfr`) carry no `interaction` and keep it.

- requirements_parser#req-61: derive the verification method of every requirement: `observable` if `interaction` is any type other than `INTERNAL`, `auditable` if it is `INTERNAL`, and `unclassified` if it is missing. A variation point is verified by `options`, by counting the options that pass (ARCH-ADR-6, rule 2). An option met by claiming an extension is verified by `extension`, through the extension's tests. Apply no default to an unclassified requirement: it is reported as unclassified, not as auditable.
- requirements_parser#req-60: warn if the verification method is `observable` and `test` is empty.
- requirements_parser#req-64: warn if `interaction` is `INTERNAL` and `documentation` is empty. The message says that `documentation` lists the evidence a vendor produces for an audit.
- requirements_parser#req-62: warn for every requirement that has `observability`, and do not read it. The message says that the verification method follows from `interaction`. When `observability` disagrees with the derived method (`OBSERVABLE` on an `INTERNAL` requirement, or `AUDITABLE` on any other type), name both, and say that the Working Group corrects the `interaction` if it is the `observability` that was right.
- requirements_parser#req-63: if no requirement of the specification has `interaction`, as in the cross-functional requirements, read `observability` as req-8 and req-9 say, take the verification method from it, skip req-60 to req-62, and warn if `observability` is `OBSERVABLE` and `test` is empty.

## Variation points and options

A variation point is a requirement that a solution meets by meeting at least a number of its options. It cannot be skipped. Its options are listed beneath it, each a requirement of level `OPTION` (ARCH-ADR-6; *Requirements*, *Options*). The rule numbers below are those of ARCH-ADR-6, *Rules*.

- requirements_parser#req-42: read a requirement that has `select` as a variation point, and every entry of its `options` list as a requirement nested in it, checked by every rule of this file. Fail if a requirement has `options` and no `select`, or `select` and no `options`.
- requirements_parser#req-43: fail if a variation point has fewer than two options. A choice that a solution may skip entirely is not a variation point: it is a set of `RECOMMENDED` requirements or an extension (rule 1).
- ~~requirements_parser#req-44~~: `DEPRECATED`. `select` has no `max` (ARCH-ADR-6), see req-72.
- requirements_parser#req-72: fail if `select` is not a map, or if `min` is set and is not an integer of at least 1 and at most the number of options (rule 1). Treat a missing `min` as 1. Warn for any other key of `select`; for `max`, the message says that a variation point has no maximum.
- requirements_parser#req-45: fail if a variation point has `interaction`, `api_operation_id` or `test`. It states the choice and nothing else, and is verified by counting the options that pass (rule 2).
- requirements_parser#req-46: fail if a requirement that is not in the `options` list of a variation point has level `OPTION`, and if an option has a level other than `OPTION`.
- requirements_parser#req-47: fail if an option has `select` or `options`. A choice that follows from an option is a separate variation point, placed where it applies, such as in the extension that meets the option (rules 3 and 6).
- requirements_parser#req-48: when an option has an `id`, fail unless its variation point has an `id` and the option's `id` is that `id`, a full stop and a decimal number without a leading zero, such as `30.2`. Fail if two options of one variation point have the same number.
- requirements_parser#req-49: when an option has a `key`, fail if the key uses anything but lowercase letters, digits and hyphens, or if it is the key of another option or the id of an extension of the specification.
- requirements_parser#req-50: when an option has `extension`, fail if it is not the id of an extension (`modules_parser.md`), and fail if the option has `interaction`, `api_operation_id` or `test`: the extension's tests are its test. An option without `extension` is checked by req-35 and req-60 like any other requirement.
- requirements_parser#req-51: fail for every variation point in a functionality of the core of which fewer than `min` options have no `extension`. The core must be met without any extension (rule 5). ARCH-ADR-9 decides this rule, and prevails where it differs.
- requirements_parser#req-52: warn for every `PUBLISHED` `REQUIRED` variation point with fewer than `min` `PUBLISHED` options. Only published options count towards `min`, so no solution can conform. A variation point that is not yet published takes no part in conformance and is not checked.
- requirements_parser#req-65: skip req-19 for options. An option does not bind on its own, so an obligation word in its statement cannot be compared with its level.
- requirements_parser#req-58: warn if a requirement or a functionality has `option_of`, and do not read it. The message says that an option is listed under `options` of its variation point.

## Conditions

A conditional requirement applies only when the solution meets a given option or claims a given extension. It is reported as not applicable otherwise (ARCH-ADR-9, proposed; ARCH-ADR-7, rule 6). ARCH-ADR-6 no longer covers conditions, so the checks in this section may change when ARCH-ADR-9 is decided.

- requirements_parser#req-53: fail if `applies_when` or `applies_when_all`, on a requirement or in the front matter of a functionality, is not a list of strings, and for every entry that is neither the `key` of an option nor the id of an extension of the specification. The core cannot be a condition: every solution meets it.
- requirements_parser#req-54: apply the `applies_when` and `applies_when_all` of a functionality to every requirement in its file. A requirement with conditions of its own applies only when both its own conditions and the functionality's hold.
- requirements_parser#req-55: fail if a requirement is conditional on itself: on the key of one of its own options, or, through the variation points the condition names and their own conditions, on a key that leads back to it.
- requirements_parser#req-56: warn if `statement` begins with "When" or "If" and the requirement has no condition, of its own or from its functionality. The message says to move the condition into `applies_when` and write the statement without it (ARCH-ADR-9, rule 1).
- ~~requirements_parser#req-57~~: `DEPRECATED`. An option's key is also used in conformance declarations, in GovMarket and in extending specifications (ARCH-ADR-6), which the compiler does not read, so it cannot tell that a key is unused.

## Statement

The machine-checkable parts of a well-formed requirement statement (*Requirements*, *Writing the statement*). They apply to variation points and options as to any requirement.

- requirements_parser#req-17: fail if `statement` spans more than one line or more than one sentence.
- requirements_parser#req-18: warn if `statement` holds a term from the list of vague and unverifiable terms: `and/or`, `etc.`, `TBD`, `as appropriate`, `if possible`, `user-friendly`, `user friendly`, `fast`, `easy`, `sufficient`, `minimal`, `adequate`, `some`, `several`, `should be able to`, `as a minimum`, `provide support for`, `best`, `better than`. Keep the list in one file of the compiler. *Requirements*, *Words to avoid*.
- requirements_parser#req-19: warn if `statement` uses a word from the GovStack obligation vocabulary (`MUST`, `SHALL`, `SHOULD`, `MAY`, `REQUIRED`, `OPTIONAL`) whose obligation contradicts `level`, for example `MUST` with `level: RECOMMENDED`. *Requirements*, *Obligation*: the classifier is authoritative.
- requirements_parser#req-20: warn if `statement` uses a term that `terminology.yml` lists as deprecated.
- requirements_parser#req-40: warn if the subject of `statement` is not the Building Block: if the statement, after an optional leading condition that ends in a comma, does not begin with "The" followed by `name` from `metadata.yml`, compared without regard to case. *Requirements*, *Writing the statement*, rule 1, and *Common mistakes*, "The wrong subject".

## Output

- ~~requirements_parser#req-21~~: `DEPRECATED`. Functionalities no longer carry `conformance` and `extension`, see req-66.
- ~~requirements_parser#req-66~~: `DEPRECATED`. Functionalities carry `conformance` and `extension` again, and belong to a module (ARCH-ADR-7, as adopted), see req-70.
- requirements_parser#req-70: pass to the later stages the list of every functionality, with its `title`, `description`, `realises`, `conformance` and `extension` after defaults, its module, the core or the `id` of its extension (`modules_parser#req-18`), and its `applies_when` and `applies_when_all`; and the list of every requirement of the specification, each with its `id` if it has one, every classifier after defaults, `interaction`, its verification method (req-61), `contract`, `applies_when` and `applies_when_all` as written and as they apply after req-54, `statement`, the title of its functionality, and the file and line it is written in. A variation point also carries `select` and its options in order. An option also carries the `id` of its variation point, its `key` and its `extension`.

## Open

- [ ] *Structure of Specifications* and `bb-template` list `mutability` as `IMMUTABLE`, `EXTENSIBLE`. *Requirements*, *Mutability*, adds `REPLACEABLE` and `INAPPLICABLE`. req-8 follows *Requirements*.
- [ ] How does a specification declare that it extends another, which req-11 needs? *Requirements*, *Mutability*, writes `govstack:spec:bb:wallet#req-1 extends govstack:spec:cfr:data#req-3`, but no field carries it.
- [ ] *Requirements* asks whether `interaction` becomes required on every requirement. If it does, req-35 becomes an error. ARCH-ADR-8 makes the case stronger: without `interaction`, a requirement has no verification method.
- [ ] The format of `contract` is open (*Requirements*, question 4). Once it is a publication identifier with a defined anchor syntax, the compiler can check it.
- [ ] *Introductory Chapters*, *Interfaces*: every interface is realised by a requirement of the matching `interaction`, and every requirement that is not `INTERNAL` realises a listed interface. Checking this needs the compiler to read the *Interfaces* table of the Technical Overview, which is free Markdown today.
- [ ] req-40 assumes the Building Block is named by `name` in `metadata.yml`, such as "Wallet". A specification whose statements use another form, such as "The Wallet Building Block", gets no warning; one that uses an abbreviation gets one.
- [x] ARCH-ADR-6 wrote `observability` in its examples and declared extensions in `metadata.yml`. Settled: as adopted, it does neither, and an option's `extension` is the `id` in the front matter of the extension's `introduction.md` (ARCH-ADR-7).
- [x] How a variation point is verified. Settled: by counting the options that pass (ARCH-ADR-6, rule 2), which req-61 calls `options`. Whether GovMarket accepts that value is open in `renderer.md`.
- [x] Whether an option takes its `n.m` number when it is added or when it is accepted. Settled: when it is accepted, like any requirement (ARCH-ADR-6), as req-34 and req-48 check.
- [x] Whether an option may name the options of another variation point it works with (`presented_by`). Settled: not for now. ARCH-ADR-6 leaves it for a later decision, and req-16 warns about the field.
- [x] Whether `select` keeps `max`. Settled: it does not (ARCH-ADR-6), see req-72.
- [ ] An extending specification may narrow a variation point by raising `min` or listing the options it accepts (ARCH-ADR-6, *Extending specifications*). No field carries the accepted options yet, so the compiler cannot check that at least `min` remain or that no option is added.
- [ ] An option met by claiming an extension cannot be met before that extension is `PUBLISHED` (ARCH-ADR-6). req-52 counts the option by its own `status` only. Should it also leave out an option whose extension is not published?
- [ ] Conditions wait for ARCH-ADR-9. As proposed, it says that the conditions of a functionality and of one of its requirements must both hold, as req-54 does.
- [ ] Whether the statement of an option uses an obligation word. ARCH-ADR-6 writes options without one ("The Wallet adds a pass…"), and req-65 does not check it.
- [ ] req-56 recognises a condition in prose by its first word only. "Where", "Once" and "Unless" are not caught.
