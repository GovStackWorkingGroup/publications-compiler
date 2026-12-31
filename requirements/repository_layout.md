# Repository layout

Checks the folders and files at the root of a publication repository. The layout is set in the GovStack Process, chapter *Compiling Publications*, section *Repository layout*. The `modules/` folder of a specification is set in the Specification Framework, *Structure of Specifications*, *Modules* (ARCH-ADR-7).

```text
.
├── .github/               CODEOWNERS and the compile workflow
├── ADR/                   decision records of the Working Group
├── assets/                images and other files the pages use
├── introduction/          overview, scope, references and terminology
├── chapters/              the body of the publication; modules/ if it is a specification
├── modules/               core/ and extensions/<id>/ (spec profile, see modules_parser.md)
├── resources/             supporting material: APIs, tests, skills, scripts
├── metadata.yml           what the publication is
├── authors.yml            who wrote this version
└── toc.yml                which pages are rendered, and in which order
```

- repository_layout#req-1: fail if `metadata.yml`, `authors.yml` or `toc.yml` is missing.
- repository_layout#req-2: fail if any of the folders `ADR/`, `assets/`, `introduction/` or `resources/` is missing. A folder that holds only a `.keep` file counts as present and empty.
- ~~repository_layout#req-3~~: `DEPRECATED`. `requirements/` is replaced by `conformance-profiles/` (ARCH-ADR-7), see req-15 and req-16.
- repository_layout#req-4: outside the spec profile, fail if `chapters/` is missing.
- repository_layout#req-5: fail if `chapters/` and the body folder of a specification (`modules/`, or `requirements/` in the legacy layout) both hold a file that `toc.yml` lists. (See *Deferred*: the Specification Framework has both.)
- repository_layout#req-6: fail if `.github/CODEOWNERS` is missing, or does not name `@GovStackWorkingGroup/editorial-committee` as owner of `/metadata.yml`.
- repository_layout#req-7: fail if `.github/workflows/compile.yml` is missing, or does not call `GovStackWorkingGroup/publications-compiler/.github/workflows/compile.yml` on `pull_request` and on `release` of type `published`.
- repository_layout#req-8: warn for every file or folder at the root that is not in the layout above, except `README.md`, `LICENSE`, `CHANGELOG.md`, `RELEASE_NOTES.md`, and files and folders whose name starts with `.`.
- repository_layout#req-9: run before every other stage, except req-10, which runs once `toc_parser.md` has read `toc.yml`. Choose `chapters/` or the body folder of a specification from the profile, which `metadata_parser.md` reads from the `urn`. If the profile cannot be read, check everything except req-4, req-18 and req-19.
- ~~repository_layout#req-15~~: `DEPRECATED`. `conformance-profiles/` is replaced by `modules/` (ARCH-ADR-7, as adopted), see req-18.
- ~~repository_layout#req-16~~: `DEPRECATED`. As req-15, see req-19.
- repository_layout#req-18: in the spec profile, fail if neither `modules/` nor `requirements/` exists, or if both do.
- repository_layout#req-19: in the spec profile, accept `requirements/` in place of `modules/` as the legacy layout, and warn once. The message says that `requirements/` is replaced by `modules/` (ARCH-ADR-7), and that moving its files into `modules/core/functionalities/`, with a `modules/core/introduction.md`, changes no requirement and is a patch release. The legacy layout has one module, the core (`modules_parser#req-1`).

## File and folder names

The naming rule is set in the GovStack Process, chapter *Compiling Publications*, section *Repository layout*: "Files listed in `toc.yml` are named using `snake_case`, except for requirement files, which are named using `kebab-case`. Other files, such as those under `resources/` and `assets/`, can have any name." Under ARCH-ADR-7, requirement files are functionality files, and the folders of extensions are named in `kebab-case` too. Other folder names do not follow it; a folder is allowed only if the layout above lists it.

A file name is checked without its extension. `snake_case` is lower-case letters and digits, separated by single underscores, starting with a letter, for example `data_model`. `kebab-case` is the same with single hyphens, for example `credential-intake`. The extension is lower case.

- repository_layout#req-10: fail for every file listed in `toc.yml` whose name is not `snake_case`, for example `Data Model.md`, `dataModel.md` or `data-model.md`. Give the `snake_case` name in the message. Do not check the name of any other file: a file that `toc.yml` does not list, such as an image under `assets/` or a `Dockerfile` under `resources/`, can have any name. A folder listed in `toc.yml` (`toc_parser#req-13`) does not list the files in it: neither its name nor theirs are checked. If `toc.yml` cannot be read, report this check as skipped (`index#req-6`).
- ~~repository_layout#req-11~~: `DEPRECATED`. Functionality files are under `conformance-profiles/` (ARCH-ADR-7), see req-17.
- ~~repository_layout#req-17~~: `DEPRECATED`. Functionality files are under `modules/` (ARCH-ADR-7, as adopted), see req-20.
- repository_layout#req-20: in the spec profile, fail for every functionality file whose name is not `kebab-case`, instead of req-10. A functionality file is a Markdown file in `modules/core/functionalities/` or `modules/extensions/<id>/functionalities/`, or under `requirements/` in the legacy layout. Give the `kebab-case` name in the message. The `introduction.md` of a module is checked by req-10, and the name of an extension folder by `modules_parser#req-4`.
- ~~repository_layout#req-12~~: `DEPRECATED`. It left out files at the root, under `ADR/` and with names starting with `.`. `toc.yml` lists none of them, so req-10 no longer reaches them.
- repository_layout#req-13: fail for every folder at the root that is not in the layout above, except folders whose name starts with `.`. Folder names are not checked against req-10. This replaces req-8 for folders; req-8 still warns for files. Folders inside the folders of the layout, such as `assets/diagrams/` or `resources/api/`, are free to name and are not checked, except the folders of `modules/` (`modules_parser.md`).
- repository_layout#req-14: check only the files and folders tracked by git, so that a folder kept out of the repository, such as a local `research/`, is not checked, and a local run reports what a run on GitHub reports.

## Open

- [ ] Repository settings (branch rule, tag rule) cannot be read from the files. Checking them needs the GitHub API and a token with admin read rights.
- [ ] *Compiling Publications* names `requirements/` and "requirement files" in its layout and naming rule. Both change once ARCH-ADR-7 is taken.
- [ ] How long the legacy layout of req-19 is accepted. A warning keeps published specifications compiling until they move; it could become an error for a new major version.

## Deferred

- The Specification Framework (`govstack:spec`, spec profile) has `chapters/` and `requirements/`, and its `toc.yml` lists `chapters`. Its `requirements/` holds the framework's own requirement files, and ARCH-ADR-7 does not say whether they move to `modules/`. Either the framework is a special case of the spec profile, or its requirement files move, or req-5 and req-18 change. Its layout is not final, so this waits until it is.
