# Rulesets

A ruleset is the set of rules a publication follows: requirements of the Specification Framework (`govstack:spec`). They are set there, in `modules/`, and described in its *Technical Overview*. The compiler implements the checks that verify them. This file keeps the prefix `profiles`, from when each type of publication had a compilation profile.

## Reading the rules

- profiles#req-17: read the rules from the copy of the modules of the Specification Framework that the compiler carries. Record the commit the copy was made from. Never read them from the publication being checked, not even when it is the Specification Framework itself, so that a change to a rule does not decide whether that change passes.
- profiles#req-18: apply the core to every publication, and the extension and the option for its type, found from the `urn`:

  | `urn` | Extension | Option |
  |---|---|---|
  | `govstack:process` | `publication` | `process` |
  | `govstack:ra:<name>` | `publication` | `reference-architecture` |
  | `govstack:guide:<name>` | `publication` | `guide` |
  | `govstack:terminology`, `govstack:terminology:<...>` | `publication` | `terminology` |
  | `govstack:spec` | `normative` | `specification-framework` |
  | `govstack:spec:cfr` | `normative` | `cross-functional-requirements` |
  | `govstack:spec:bb:<name>` | `normative` | `building-block` |
  | any other `govstack:spec:<...>` | `normative` | none |

  Keep this table in one place in the code, so that a new namespace is one entry. Where a file of this folder says "spec profile", it means every publication that follows the extension `normative`; "outside the spec profile" means every other.
- profiles#req-23: in a rule with `options`, apply the option for the type of the publication, and no other. Take its level from the rule it belongs to. A type is not declared: the `urn` gives it.
- profiles#req-19: apply also every extension that an applied extension `requires`.
- profiles#req-20: run a check only if a rule of the publication names it in its `test`. Take the severity of a failure from that rule: an error if its `level` is `REQUIRED`, its `status` is `PUBLISHED` and its extension, if it is in one, is `PUBLISHED`; a warning otherwise. Do not apply a rule that is `WITHDRAWN` or `DEPRECATED`, or that is in such an extension. If two rules name a check, a `REQUIRED` one applies. With `--strict`, treat every rule as published. Where a requirement of this folder says "fail" or "warn", it describes the level the rule has now, and the rule applies if they disagree.
- profiles#req-21: report every rule that no implemented check verifies as not checked, and say whether a person has to judge it (`AUDITABLE`) or the check is not implemented. Never report it as passed.
- profiles#req-22: fail the tests of the compiler if a rule names a check that this folder does not describe, or if no rule names an implemented check.
- ~~profiles#req-1~~: `DEPRECATED`. Compilation profiles are replaced by the extensions of the Specification Framework (ARCH-ADR-10, proposed), see req-18.
- profiles#req-2: fail if the Specification Framework has no extension for the `urn`. Check the publication against the core only.
- ~~profiles#req-3~~: `DEPRECATED`. See req-18.

## Checks against the GovStack Index

- profiles#req-4: fail if `records_client.md` finds no proposal record with `decision: approved`
  for the `urn`.
- profiles#req-5: fail if `owner_group` is not a Working Group or team in the GovStack Index. Warn if its
  `status` is `inactive`.
- profiles#req-6: on release, fail if the GovStack Index has an obsoletion record for the `urn`.
- profiles#req-7: skip req-4 to req-6 with `--offline`, and report them as skipped.

## Publications that state no requirements

- ~~profiles#req-8~~: `DEPRECATED`. See req-18.
- profiles#req-9: outside the spec profile, fail if a page has a `requirements` key in its front matter.
- ~~profiles#req-10~~: `DEPRECATED`. See req-9.
- profiles#req-11: in a reference architecture, warn if a sentence in a page uses `SHALL`, `MUST`, `REQUIRED` or `SHALL NOT` in
  capitals. A reference architecture is informative and states no requirements.

## Specifications

- ~~profiles#req-12~~: `DEPRECATED`. `conformance_profile_parser.md` is replaced by `modules_parser.md` (ARCH-ADR-7, as adopted), see req-16.
- profiles#req-16: read the modules with `modules_parser.md` (req-1 to req-13, req-19 and req-20), then parse every functionality file listed under `modules` in `toc.yml`, or under `requirements` in the legacy layout, with `requirements_parser.md`, then check that the folders and the `conformance` and `extension` fields agree (`modules_parser#req-14` and `req-15`), and the status of each extension against the status of its requirements (`modules_parser#req-21` to `req-24`).
- profiles#req-13: run `requirement_id_checker.md`.
- profiles#req-14: render the requirement index (`renderer.md`).

## Terminologies

- profiles#req-15: parse every term entry with `terminology_parser.md`, in the files of
  `chapters` and `introduction` that hold term entries.

## Open

- [ ] Check 3 needs proposal records, and the GovStack Index has none yet. Until they are backfilled
  (*GovStack Index*, *Open*), every publication fails check 3. Should check 3 be a warning
  until the backfill is done?
- [ ] req-11 (ra) and req-9 (guide) look for requirements by keyword. Is a keyword check wanted,
  or only the front matter check?
- [ ] Terminologies: where do shared terminologies keep their entries? The publication
  *Crafting GovStack Terminologies* has `chapters/requirements.yml` and `resources/template.yml`
  (empty).
