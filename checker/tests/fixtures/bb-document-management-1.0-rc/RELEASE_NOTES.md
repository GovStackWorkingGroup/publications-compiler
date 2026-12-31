---
title: Release Notes
---

# Release Notes

## Version 1.0-rc

*Release candidate for public review*

### Overview

This is the first release candidate of the Document Management Building Block specification. The Document Management Working Group prepared it in 2026. It is released for public review on 5 January 2027 and becomes version 1.0 when the Working Group has worked in the feedback.

The specification describes what software must do to keep the documents of government services and administrations under control through their whole life, from a citizen's upload to the archive. It has 14 functionalities and 134 requirements in three modules:

| Module | Conformance | REQUIRED | RECOMMENDED |
|---|---|---|---|
| File Management | Core, met by every conformant software solution | 20 | 41 |
| Working Document Collaboration | Extension, claimed in addition to the core | 7 | 7 |
| Records Management | Extension, claimed in addition to the core | 26 | 33 |

### What this version does not contain

- **No common API contract.** The specification is at specification maturity 1: it says what the software does, not yet through which API operations. Two conformant software solutions can therefore not be exchanged without adapting the services that use them.
- **No test scenarios.** They follow at specification maturity 3.
- **No envelope for exchanging documents between administrations.** Administrations that exchange records agree on one.
- **No conformance claims yet.** Software solutions can claim conformance once version 1.0 is published. Until then, requirements can still change, and requirement numbers are not final.

### How to comment

The public review runs from 5 January to **20 January 2027**.

Open an issue at <https://github.com/GovStackWorkingGroup/bb-document-management/issues>. Name the requirement or section you comment on, for example "req-9", and say what you would change and why.

Comments on these questions help the Working Group most:

1. Does the core hold what every file and document management system needs, and nothing that a suitable product legitimately lacks?
2. Is each requirement clear enough that two assessors would reach the same result?
3. Are the REQUIRED requirements achievable for the products you build, run or buy?
4. Do the two extensions match the way you would procure document management software?
