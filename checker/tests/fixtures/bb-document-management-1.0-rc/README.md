# Document Management Building Block: specification 1.0-rc

This repository holds the GovStack Document Management Building Block specification (`govstack:spec:bb:dms`). Version 1.0-rc is a release candidate for public review. It is at specification maturity 1 (functional scope): it says what conformant software does, and has no API contract yet.

Start with the [Purpose](introduction/purpose.md), the [Scope](introduction/scope.md) and the [Release Notes](RELEASE_NOTES.md). To comment, open an [issue](https://github.com/GovStackWorkingGroup/bb-document-management/issues) by 20 January 2027.

## Conventions

- **Requirement numbers.** Every requirement has a number in its `id` field, from 1 to 134, in one sequence for the whole specification. Inside the specification it is cited as `req-1`, from outside as `govstack:spec:bb:dms#req-1`. A new requirement takes the next free number. From version 1.0 on, a number is never changed or reused.
- **Status.** All requirements and both extensions are `ACCEPTED`. They become `PUBLISHED` with version 1.0.
- **Classifiers.** Every requirement carries `level`, `observability` and `mutability`, each written explicitly. An `AUDITABLE` requirement lists in its `documentation` the evidence a software provider produces. The optional `interaction` field is not used.
- **Functionality files.** The front matter holds `title`, `description`, `realises`, `conformance`, `extension` (in an extension only) and `requirements`. The body has an *Introduction* and, where they help the reader, *Workflows*.
- **Cross-functional requirements** are cited by the identifiers they carry in the GovStack Architecture, for example `govstack-cfr-data#req-7`.
- **No software product names** anywhere in the specification.
- **Not yet written.** The Service API contract (`resources/api.yml`), with the `api_operation_id` fields, belongs to specification maturity 2; test scenarios and the `test` fields to maturity 3.

The specification follows the [Specification Framework](https://github.com/GovStackWorkingGroup/specification-framework) and the [Building Block template](https://github.com/GovStackWorkingGroup/bb-template).
