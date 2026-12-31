---
title: Repository and Compilation
description: |
  Every publication repository has the same files in the same places, and is checked, rendered and released by the same compiler.
realises: [publication-compilation, reader-orientation]
conformance: CORE
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has `metadata.yml`, `authors.yml` and `toc.yml` at the root of its repository."
    documentation:
    test: resources/tests/repository-and-compilation/required-files.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has the folders `ADR/`, `assets/`, `introduction/` and `resources/`."
    documentation: "A folder that holds only a `.keep` file counts as present and empty."
    test: resources/tests/repository-and-compilation/required-folders.feature
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication keeps no file at the root of its repository that is not in the repository layout."
    documentation:
    test: resources/tests/repository-and-compilation/no-other-files-at-the-root.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication keeps no folder at the root of its repository that is not in the repository layout."
    documentation: "Folders whose name starts with a full stop are not checked."
    test: resources/tests/repository-and-compilation/no-other-folders-at-the-root.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication names every file listed in `toc.yml` in `snake_case`, except functionality files."
    documentation: "Files that `toc.yml` does not list, such as those under `resources/` and `assets/`, can have any name."
    test: resources/tests/repository-and-compilation/names-of-listed-files.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has a `toc.yml` with a `toc` key that holds a map of sections."
    documentation:
    test: resources/tests/repository-and-compilation/table-of-contents-file.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists only the sections of its type, in their order."
    documentation:
    test: resources/tests/repository-and-compilation/sections-of-the-type.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists at least one page under `introduction`."
    documentation:
    test: resources/tests/repository-and-compilation/introduction-has-a-page.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists at least one page in its body."
    documentation:
    test: resources/tests/repository-and-compilation/body-has-a-page.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists only files and folders that exist."
    documentation:
    test: resources/tests/repository-and-compilation/listed-pages-exist.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists every page once."
    documentation:
    test: resources/tests/repository-and-compilation/pages-listed-once.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists only paths inside the folder of their section."
    documentation:
    test: resources/tests/repository-and-compilation/paths-inside-their-section.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists as pages only Markdown files, folders, and `terminology.yml` and `references.yml` under `introduction`."
    documentation:
    test: resources/tests/repository-and-compilation/formats-of-pages.feature
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication lists every file of its `introduction/`, its body and `resources/`, one by one or by folder."
    documentation:
    test: resources/tests/repository-and-compilation/every-file-is-listed.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication groups pages into subsections only in its body, one level deep."
    documentation:
    test: resources/tests/repository-and-compilation/subsections-in-the-body.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives every subsection a title and at least one page."
    documentation:
    test: resources/tests/repository-and-compilation/subsections-have-a-title-and-a-page.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication gives no two subsections of `chapters` the same title."
    documentation:
    test: resources/tests/repository-and-compilation/titles-of-subsections.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication names the Editorial Committee as the owner of `metadata.yml` in `.github/CODEOWNERS`."
    documentation:
    test: resources/tests/repository-and-compilation/owner-of-the-metadata.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication calls the GovStack compiler from `.github/workflows/compile.yml` on every pull request and on every published release."
    documentation:
    test: resources/tests/repository-and-compilation/compile-workflow.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication is released with a tag that names a version in `metadata.yml`."
    documentation:
    test: resources/tests/repository-and-compilation/release-tag.feature
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication is not obsolete in the GovStack Index when a version is released."
    documentation:
    test: resources/tests/repository-and-compilation/not-obsolete.feature
---

This page says what the repository of a publication contains, which of its files are rendered, and how the compiler checks and releases it.

## Repository Layout

Every publication repository has these files and folders at its root:

```text
.
├── .github/        CODEOWNERS and the compile workflow
├── ADR/            decision records of the Working Group
├── assets/         images and other files the pages use
├── introduction/   overview, scope, references and terminology
├── chapters/       the body of the publication; or modules/ if it is a specification
├── resources/      supporting material: APIs, tests, skills, scripts
├── LICENSE         the license to the publication
├── README.md       a readme file for orientation to people viewing the repository
├── CHANGELOG.md
├── RELEASE_NOTES.md
├── metadata.yml    what the publication is
├── authors.yml     who wrote this version
└── toc.yml         which pages are rendered, and in which order
```

A folder can be empty. The three `.yml` files are required.

A specification has requirements rather than chapters. Its body is in `modules/`, one folder for the
core and one for each extension, and it has no `chapters/` folder. The layout of a specification is
described in [Modules and Functionalities, *Repository outline*](../../extensions/normative/functionalities/modules-and-functionalities.md#repository-outline).

Files listed in `toc.yml` are named using `snake_case`, except for functionality files, which are named using `kebab-case`. Other files, such as those under `resources/` and `assets/`, can have any name.

## Table of Contents

`toc.yml` is the table of contents. It decides which pages are rendered and in which order.

```yaml
---
toc:
  introduction:
    - overview.md
    - scope.md
    - references.md
    - terminology.yml
  chapters:
    - first_chapter.md
    - second_chapter.md
  resources:
    - skills.md
```

- The keys are the folders `introduction`, `chapters` and `resources`, in that order. A
  specification has `modules` in place of `chapters`, with one subsection per module (see
  [Modules and Functionalities, *Table of contents*](../../extensions/normative/functionalities/modules-and-functionalities.md#table-of-contents)).
- Each entry is a path relative to its folder.
- Pages are rendered in the order they are listed.
- Every listed file must exist.
- A file that is not listed is not rendered. The compiler reports it as a warning.

### Subsections

The pages under `chapters` can be grouped into subsections. A subsection is an entry with a single
key, its title, whose value is the list of its pages:

```yaml
  chapters:
    - Publication types:
        - first_type.md
        - second_type.md
    - Publication process:
        - first_step.md
    - closing_chapter.md
```

- These subsections are allowed under `chapters` only. `introduction` and `resources` list pages
  only, and the subsections of `modules` are its modules.
- Subsections are one level deep. A subsection lists pages, not further subsections.
- A subsection has a title and at least one page. Titles are unique within `chapters`.
- Subsections and pages can be mixed, and are rendered in the order they are listed.
- A subsection groups pages in the table of contents only. It does not change where the files are
  kept: each page is still a path relative to `chapters/`.

## Compilation and Release

Every GovStack publication is compiled from its repository. Compiling a publication does three
things:

1. **It checks the publication.** The compiler checks that the repository has the files every
   publication needs, that they are well formed, and that the publication follows the rules of its
   type.
2. **It renders the book.** The compiler produces a static website of the publication, served at
   the publication's URL.
3. **It writes to the GovStack Index.** When a version is released, the compiler records that
   the version exists and where it is published, and records the people credited in it.

Three chapters of the GovStack Process (`govstack:process`) are used here: *GovStack Namespaces* lists the identifiers and the URL of each publication, *Writing Pages* describes what a page may contain, and *GovStack Index* describes the records.

### When the compiler runs

| Event | The compiler |
|---|---|
| A pull request is opened or updated | Checks the publication and reports the result on the pull request. It renders nothing and writes nothing. |
| A version is released | Checks the publication, renders the book and writes to the GovStack Index. |

**Drafts and release candidates are checked, not published.** A version whose number carries a
pre-release suffix, such as `1.0-draft` or `2.0.0-rc`, is checked like any other. It is not
rendered and not written to the GovStack Index.

**One compiler for every publication.** The compiler runs as a GitHub Action. Its code is kept in
one place, the `publications-compiler` repository, so that a change to a rule applies to every
publication at once. Which failures are errors and which are warnings follows from the requirements
of this publication (see *Rulesets*).

Each publication repository has a short workflow, `.github/workflows/compile.yml`, that calls the
central one:

```yaml
name: Compile
on:
  pull_request:
  release:
    types: [published]
jobs:
  compile:
    uses: GovStackWorkingGroup/publications-compiler/.github/workflows/compile.yml@v1
```

The repository's own pull requests and releases start the compiler, and the compiler's code comes
from `publications-compiler`. The reference `@v1` names the compiler's version. Moving the `v1` tag
in `publications-compiler` updates the compiler for every publication at once.

### Releasing a version

The Working Group decides that a version is ready, and the Editorial Committee releases it. The
Editorial Committee approves at two points:

1. **The Working Group opens a release pull request.** It adds the version to `metadata.yml` with
   `latest: true`, a `release_date` and a `short_description`, removes `latest` from the previous
   version, and adds the release notes. The compiler checks the pull request like any other.
2. **The Editorial Committee approves the pull request.** The repository's `.github/CODEOWNERS`
   file makes the Editorial Committee the owner of `metadata.yml`, and a branch rule requires the
   owner's approval. No version reaches the default branch without it.

   ```text
   /metadata.yml @GovStackWorkingGroup/editorial-committee
   ```

3. **The Editorial Committee publishes the release.** After the merge, a member of the Technical
   Committee publishes a GitHub Release whose tag is the version number preceded by `v`, for
   example `v1.2.0`. A tag rule allows only the Editorial Committee to create tags that start with
   `v`.
4. **The release starts the compiler.** Before it checks the publication, the compiler confirms
   that:
   - the tag matches a version in `metadata.yml`;
   - that version carries `latest: true`;
   - the version number has no pre-release suffix.

   It then checks the publication, renders the book, and opens a pull request to
   `govstack-index` with the release record. If any step fails, nothing is published and the
   Editorial Committee is told why.
5. **The Editorial Committee merges the release record.** The version is registered once the
   record is merged (see *GovStack Index*, *Records*).

In the publication track, step 1 follows the Working Group's verdict on the release candidate, and
step 3 is the move to *Published* (see the GovStack Process, *Publication Tracks*).

#### Repository settings

The Editorial Committee sets up every publication repository with:

- a `.github/CODEOWNERS` file that names the Editorial Committee as owner of `metadata.yml`;
- a branch rule on the default branch that requires a code owner's approval;
- a tag rule that allows only the Editorial Committee to create tags matching `v*`;
- the compile workflow, `.github/workflows/compile.yml`.

`bb-template` includes the `CODEOWNERS` file and the compile workflow, so a repository created from
it starts with both. Every file the compiler requires is present in `bb-template`.

### Outputs

When every check passes, the compiler:

1. **Renders the book.** It produces a static website of the version, served at its
   version URL. The version marked `latest` is also served at the publication URL. Both are derived
   from `urn` (see *GovStack Namespaces*, *Publication URLs*). For a specification, the book
   includes the requirement index.
2. **Opens the records pull request.** It opens one pull request to `govstack-index` that:
   - adds the release record, which says that version *Y* of publication *X* is published at URL
     *Z*. Nothing else about the publication is written to the GovStack Index: its content and metadata
     stay in its repository;
   - updates the person records: for every person in `authors.yml`, that the person is credited in
     this version, and in which roles.

   The Editorial Committee merges the pull request.

When a check fails, the compiler renders nothing and writes nothing to the GovStack Index. It reports
every failed check.

### To be decided

- [ ] **Migrating existing specifications.** How specifications released before the compiler
  existed, with no requirement index, get a baseline.
