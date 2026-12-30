# TOC parser

Reads `toc.yml` and produces the ordered list of pages to render. The format is set in the GovStack Process, chapter *Compiling Publications*, section *toc.yml*. The `modules` section of a specification is set in the Specification Framework, *Structure of Specifications*, *Modules* (ARCH-ADR-7).

- toc_parser#req-1: read `toc.yml` and fail if it has no `toc` key.
- toc_parser#req-2: accept the keys `introduction`, a body section, and `resources`, in that order. The body section is `chapters`, or for a specification `modules`, or `requirements` in the legacy layout (`repository_layout#req-19`). Fail on any other key, or if more than one body section is present.
- toc_parser#req-3: resolve each page entry as a path relative to the folder named by its key, and fail if the file does not exist. The pages of a module are resolved by req-30.
- toc_parser#req-4: keep pages in the order they are listed.
- toc_parser#req-5: warn for every file in `introduction/`, `chapters/`, `modules/`, `requirements/` or `resources/` that is not listed.

## Subsections

- toc_parser#req-6: under `chapters`, accept an entry that is a map with a single key. The key is the subsection title and its value is the list of the subsection's pages.

  ```yaml
  chapters:
    - Publication types:
        - first_type.md
    - closing_chapter.md
  ```

- toc_parser#req-7: fail on a subsection under `introduction`, `requirements` or `resources`.
- toc_parser#req-8: fail if a subsection entry contains another subsection. Subsections are one level deep.
- toc_parser#req-9: fail if a subsection has an empty title, has no pages, or has more than one key.
- toc_parser#req-10: fail if two subsections in `chapters` have the same title.
- toc_parser#req-11: resolve the pages of a subsection under `chapters` relative to `chapters/`, as for any other chapter. The subsection title does not name a folder.
- toc_parser#req-12: keep subsections and pages in the order they are listed, and pass each subsection title to the renderer as a heading in the table of contents.

## Modules

Under `modules`, each entry is a module: a subsection whose key is the path of the module's folder under `modules/`, `core` or `extensions/<id>`, and whose pages are its introduction and its functionality files (ARCH-ADR-7). The core comes first. req-8 and req-9 apply to these subsections.

```yaml
modules:
  - core:
      - introduction.md
      - functionalities/secure-storage.md
      - functionalities/credential-acquisition.md
  - extensions/verifiable-credentials:
      - introduction.md
      - functionalities/vc-acquisition.md
```

- ~~toc_parser#req-23~~: `DEPRECATED`. `conformance-profiles` is replaced by `modules` (ARCH-ADR-7, as adopted), see req-28.
- ~~toc_parser#req-24~~: `DEPRECATED`. As req-23, see req-29.
- ~~toc_parser#req-25~~: `DEPRECATED`. As req-23, see req-30.
- ~~toc_parser#req-26~~: `DEPRECATED`. As req-23, see req-32.
- ~~toc_parser#req-27~~: `DEPRECATED`. As req-23, see req-33.
- toc_parser#req-28: fail on every entry under `modules` that is not a subsection.
- toc_parser#req-29: fail if the key of a subsection under `modules` is neither `core` nor `extensions/<id>`, where `<id>` is the name of a folder in `modules/extensions/`. The key names the folder, not a title: the renderer titles the subsection with the `title` of the module's introduction (`renderer#req-46`).
- toc_parser#req-30: resolve the pages of a module relative to its folder, `modules/<key>/`.
- toc_parser#req-31: fail if the first subsection under `modules` is not `core`.
- toc_parser#req-32: when a module has an `introduction.md`, fail if it is not the first page of the module, or if it is listed in any other place.
- toc_parser#req-33: fail if `modules/core/` or a folder in `modules/extensions/` is not listed as a module, and for every module listed more than once.

## Entries that are not Markdown pages

`bb-template` lists folders under `resources` (`api/`, `test/`) and YAML files under `introduction` (`terminology.yml`, `references.yml`).

- toc_parser#req-13: accept an entry that ends with `/` under `resources` only. It names a folder relative to `resources/`. Fail if the folder does not exist.
- toc_parser#req-14: treat a listed folder as one page, and count every file under it as listed for toc_parser#req-5. How a folder is rendered is set in `renderer.md`.
- toc_parser#req-15: accept an entry that ends with `.yml` or `.yaml` only where `page_parser.md` knows how to render it: `terminology.yml` and `references.yml` under `introduction`. Fail on any other YAML entry.
- toc_parser#req-16: fail on an entry that ends with neither `.md`, `.yml`, `.yaml` nor `/`.

## Required sections

- toc_parser#req-17: fail if `introduction` is missing or empty.
- toc_parser#req-18: fail if the body section (`chapters`, `modules` or `requirements`) is missing or empty.
- toc_parser#req-19: accept a missing or empty `resources`.
- toc_parser#req-20: fail if the same file is listed twice.
- toc_parser#req-21: fail if an entry is an absolute path or contains `..`.

## Output

- toc_parser#req-22: pass to the later stages an ordered tree: sections (`introduction`, the body section, `resources`), each a list of pages and subsections, each page with its path and kind (`markdown`, `terminology`, `references`, `folder`). A subsection of `modules` carries the path of its module folder instead of a title.

## Open

- [ ] *Compiling Publications* writes `terminology.yml` and `references.md`. The Specification Framework writes `terminology.md` and `references.md`. `bb-template` writes `terminology.yml` and `references.yml`. Which forms does the compiler accept?
- [ ] `bb-template/toc.yml` lists `purpose.md`, but *Structure of Specifications* does not have a `purpose.md` in `introduction/`.
- [ ] *Compiling Publications* describes `toc.yml` with `chapters` and `requirements`. It needs the `modules` section and its subsections, now that ARCH-ADR-7 is adopted.
