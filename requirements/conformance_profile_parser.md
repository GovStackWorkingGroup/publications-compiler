# Conformance profile parser

This file is replaced by `modules_parser.md`. It was written for an earlier draft of ARCH-ADR-7, in which a specification's functionalities sat in `conformance-profiles/<profile>/` and each profile declared its `type` in its introduction. The Architecture Working Group adopted ARCH-ADR-7 with the layout `modules/core/` and `modules/extensions/<id>/`, and kept the `conformance` and `extension` fields of functionality files. Its requirements are kept here, deprecated, so that their numbers are never reused (`index#req-4`).

- ~~conformance_profile_parser#req-1~~: `DEPRECATED`. Moved to `modules_parser#req-1`.
- ~~conformance_profile_parser#req-2~~: `DEPRECATED`. `conformance-profiles/` is replaced by `modules/`, see `modules_parser#req-2` and `req-3`.
- ~~conformance_profile_parser#req-3~~: `DEPRECATED`. Moved to `modules_parser#req-4`, for extension folders.
- ~~conformance_profile_parser#req-4~~: `DEPRECATED`. See `modules_parser#req-5` and `req-6`: a missing `introduction.md` is a warning.
- ~~conformance_profile_parser#req-5~~: `DEPRECATED`. See `modules_parser#req-7`.
- ~~conformance_profile_parser#req-6~~: `DEPRECATED`. Extensions have no `type`, see `modules_parser#req-8` and `req-9`.
- ~~conformance_profile_parser#req-7~~: `DEPRECATED`. Whether a module is the core or an extension is given by its folder, see `modules_parser#req-2` and `req-17`.
- ~~conformance_profile_parser#req-8~~: `DEPRECATED`. The core is `modules/core/`, see `modules_parser#req-2`.
- ~~conformance_profile_parser#req-9~~: `DEPRECATED`. Moved to `modules_parser#req-10`.
- ~~conformance_profile_parser#req-10~~: `DEPRECATED`. Moved to `modules_parser#req-11`.
- ~~conformance_profile_parser#req-11~~: `DEPRECATED`. Moved to `modules_parser#req-12`.
- ~~conformance_profile_parser#req-12~~: `DEPRECATED`. Moved to `modules_parser#req-13`.
- ~~conformance_profile_parser#req-13~~: `DEPRECATED`. The Specification Framework does not set the headings of a module's introduction.
- ~~conformance_profile_parser#req-14~~: `DEPRECATED`. See *Open* in `modules_parser.md`.
- ~~conformance_profile_parser#req-15~~: `DEPRECATED`. As req-14.
- ~~conformance_profile_parser#req-16~~: `DEPRECATED`. Moved to `modules_parser#req-16`.
- ~~conformance_profile_parser#req-17~~: `DEPRECATED`. `conformance` and `extension` are read again (ARCH-ADR-7, as adopted), see `requirements_parser#req-67` to `req-69`, and must agree with the folder, see `modules_parser#req-14` and `req-15`.
- ~~conformance_profile_parser#req-18~~: `DEPRECATED`. Moved to `modules_parser#req-18`.
