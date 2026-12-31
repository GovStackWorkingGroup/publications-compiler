---
title: Core
description: What every GovStack publication has in common, whatever its type
---

# What the core guarantees

A publication that meets the core can be checked, rendered and cited by the same tools as every other GovStack publication. It says what it is, who owns it, who wrote it, which pages it has and in which order, and none of its links is broken.

The core applies to every publication. The extension of its type adds to it.

# Functionalities

| Functionality | Realises | Description |
|---|---|---|
| [Repository Layout](functionalities/repository-layout.md) | Publication Compilation | Every publication repository has the same files and folders, so that people and tools find them in the same place. |
| [Publication Identifier](functionalities/publication-identifier.md) | Publication Compilation | A publication has one identifier, which decides its type, the rules it follows and the URL it is served at. |
| [Publication Metadata](functionalities/publication-metadata.md) | Publication Compilation, Reader Orientation | `metadata.yml` says what a publication is, who owns it and which versions it has. |
| [Publication Versions](functionalities/publication-versions.md) | Publication Compilation | Every version of a publication is listed once, and exactly one is the latest. |
| [Authors](functionalities/authors.md) | Publication Compilation, Reader Orientation | The people who made a version of a publication are credited, each under one permanent identifier. |
| [Table of Contents](functionalities/table-of-contents.md) | Publication Compilation, Reader Orientation | `toc.yml` decides which pages of a publication are rendered, and in which order. |
| [Pages](functionalities/pages.md) | Publication Compilation, Reader Orientation | Every page renders the same everywhere, and none of its links or images is broken. |
| [Tags](functionalities/tags.md) | Publication Compilation | Pages use a small set of tags for what Markdown cannot express, and every tag is well formed. |
| [Terms](functionalities/terms.md) | Reader Orientation | Terms a publication uses in a particular sense are defined, in a form tools can read. |
