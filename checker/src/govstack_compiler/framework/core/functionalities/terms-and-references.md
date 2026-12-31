---
title: Terms and References
description: |
  A reader can find what a term means in a publication, and every source the publication depends on.
realises: [reader-orientation]
conformance: CORE
requirements:
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication writes every term entry in the machine-readable form set by Crafting GovStack Terminologies."
    documentation:
    test:
      - terminology_parser#req-1
      - terminology_parser#req-2
      - terminology_parser#req-3
      - terminology_parser#req-4
      - terminology_parser#req-5
      - terminology_parser#req-6
      - terminology_parser#req-7
      - terminology_parser#req-11
  - id:
    status: DRAFT
    level: REQUIRED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication writes `references.yml` as a map from the names of groups to lists of references."
    documentation:
    test:
      - page_parser#req-15
  - id:
    status: DRAFT
    level: RECOMMENDED
    observability: OBSERVABLE
    mutability: EXTENSIBLE
    statement: "The publication has no empty group in `references.yml`."
    documentation:
    test:
      - page_parser#req-15/empty
---

This page describes two files of `introduction/`: `terminology.yml` and `references.md`.

## Terms

The `terminology.yml` file lists the terms a specification uses in a sense a reader might not assume, and the terms it shares with adjacent publications. It is not meant as a comprehensive glossary of the domain, but only as a reference for either key terms, or terms that a reader could misread due to competing definitions elsewhere.

How to choose terms, write definitions, take a definition from another publication or propose a term to the GovStack common terminology is covered in GovStack Terminologies `govstack:terminology`. You can find guidance on how to collect the candidate terms during the preparatory work ([Terminology](../../../resources/preparatory_work.md#8-terminology)). This page only describes the file.

The file holds one list, `terms`, with one entry for each term. The format is the one set in GovStack Terminologies, *Structure of a Term entry*, *Machine-readable form*, so that every GovStack publication writes its terms the same way and the compiler reads them all:

```yaml
terms:
  - term: role b
    definition: >-
      <definition, following the rules in GovStack Terminologies>
    urn:
    source: govstack:ra:example
    notes:
      - >-
        <a clarification, such as a concept it is not to be confused with>
```

| Field | Required | Holds |
|---|---|---|
| `term` | Yes | The preferred term, written exactly as the specification uses it |
| `abbreviation` | No | The abbreviated form, where the specification uses one |
| `definition` | Yes | The definition, following the rules in GovStack Terminologies |
| `urn` | Yes, may be empty | The identifier of the term. Leave it empty: the form of term identifiers is not yet defined |
| `origin` | No | `adopted` if the definition is quoted unchanged from `source`, `adapted` if it is based on `source` and modified, `govstack` if GovStack wrote it. Omitted, it is `govstack` |
| `source` | No; yes if `origin` is `adopted` or `adapted` | The identifier of the publication that defines the term, such as this specification or `govstack:ra:example`, or a citation of the document the definition is taken from |
| `notes` | No | Notes to entry: clarifications about the term, never a continuation of the definition |
| `related` | No | Other terms of the same file that a reader should look at too |

A note clarifies how the term is used: a concept it is not to be confused with, a synonym to avoid, or how an adapted definition differs from its source. It does not complete the definition. If a definition needs a second sentence to be understood, the second sentence belongs in the definition, or the definition should be rewritten. GovStack Terminologies, *Structure of a Term entry*, *Note to entry*, gives the rule.

Actor names, role names and functionality names are the terms most often shared with other publications. Where a Domain Reference Architecture or another specification already defines a term, point to it through `source` rather than defining it again.

How to write a term entry is set by Crafting GovStack Terminologies (`govstack:terminology`), *Structure of a Term entry*.

## References

The `references.md` file lists every external document the specification depends on, and the documents it points readers to. Its content comes from the *Groundwork reading* of the preparatory work ([Groundwork reading](../../../resources/preparatory_work.md#2-groundwork-reading)): list the sources marked **Adopt** or **Reference** there. Sources marked **Contrast** informed the work without being used, and belong in the *Market assessment* rather than here.

The file is plain Markdown: a `title` in the front matter, a second-level heading for each group of sources, and one bullet per source. Group the sources by topic when there are more than a few, and sort them alphabetically within each group. Write each entry as a bibliography entry in the style of the *Chicago Manual of Style*.

```markdown
---
title: References
---

## <Topic of the domain>

- GovStack. *<Title of a GovStack publication>*. Version <x.y>. govstack:<publication identifier>.
- <Standards body>. *<Title of the standard>*. <Reference and edition>. <Place>: <Publisher>, <year>.
- <Organisation>. *<Title of an online document>*. <Status>, <year>. <URL>.

## Requirements engineering

- International Organization for Standardization, International Electrotechnical Commission, and Institute of Electrical and Electronics Engineers. *Systems and Software Engineering — Life Cycle Processes — Requirements Engineering*. ISO/IEC/IEEE 29148:2018. Geneva: ISO, 2018.
```

Guidance:

- Cite a GovStack publication by its publication identifier, such as `govstack:spec:bb:example`, so that the reference resolves however the publication is hosted
- Give the version or edition of a document that changes over time. A requirement that depends on a standard depends on a particular edition of it
- Give a URL when the document is freely available online
- Do not list the cross-functional requirements or the GovStack Architecture only because every specification inherits them. List them when the text cites them
