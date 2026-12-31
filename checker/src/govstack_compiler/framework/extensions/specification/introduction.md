---
id: specification
status: DRAFT
title: Specification
description: "What every publication that states requirements has in common: modules, functionalities, requirements and their identifiers"
requires: []
role:
reference_architecture:
---

# Which publications follow this extension?

A publication never claims this extension on its own. The extensions of the types that state requirements require it, so that the rules they share are written once.

# Functionalities

| Functionality | Realises | Description |
|---|---|---|
| [Modules](functionalities/modules.md) | Requirement Verifiability, Publication Compilation | The body of a specification is its core and its extensions, one folder each. |
| [Extension Declarations](functionalities/extension-declarations.md) | Requirement Verifiability | Every extension is declared once, in its introduction, so that it can be cited and claimed. |
| [Functionalities](functionalities/functionalities.md) | Requirement Verifiability, Reader Orientation | Requirements are grouped by what they provide, and each group says which capability it realises. |
| [Requirements](functionalities/requirements.md) | Requirement Verifiability | Every requirement can be read, classified and verified on its own. |
| [Options](functionalities/options.md) | Requirement Verifiability | A choice between ways of meeting a requirement is written so that a tool can count what was chosen. |
| [Requirement Identifiers](functionalities/requirement-identifiers.md) | Requirement Verifiability | A citation of a requirement still resolves years later, because its number never changes. |
