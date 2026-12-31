# Tests of the Specification Framework

These are the tests of the requirements in `modules/`. A tool that checks GovStack publications, such as the GovStack compiler, runs them to show that it applies the rules as they are meant.

## Layout

| Path | Holds |
|---|---|
| `<functionality>/<name>.feature` | The test of one requirement, which names this file in its `test` field |
| `publications/<type>/` | A small valid publication of that type, which the tests start from |

## Writing a test

Tests are written in [Gherkin](https://cucumber.io/docs/gherkin/reference/). A feature has the statement of its requirement as its title. Each scenario takes a valid publication, changes one thing, and says whether the requirement is still met. "The requirement" is always the one that names the file.

A test says nothing about how a tool reports a failure. Whether it is an error or a warning follows from the `level` and `status` of the requirement.

| Step | Meaning |
|---|---|
| `Given a valid Building Block Specification` | Start from `publications/building-block/` |
| `Given a valid guide` | Start from `publications/guide/` |
| `And the file "<path>" is added` | Add an empty file |
| `And the file "<path>" is removed` | |
| `And the folder "<path>" is removed` | Remove it with everything in it |
| `And the file "<path>" is the only file in "<folder>"` | |
| `And the file "<path>" contains:` | Replace the content of the file with the text that follows |
| `And "<new>" is listed after "<line>" in "toc.yml"` | Insert a line, indented like the lines beneath or beside the one it follows |
| `And the GovStack Index says that the publication is obsolete` | |
| `When the publication is checked` | As for a pull request |
| `When the publication is released with the tag "<tag>"` | |
| `Then the requirement is met` | |
| `Then the requirement is not met` | |
