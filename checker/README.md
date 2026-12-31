# govstack-compiler

Checks a GovStack publication repository. The rules are requirements of the [Specification Framework](https://github.com/GovStackWorkingGroup/specification-framework), and [`requirements/`](../requirements/) describes how each is checked. Every message names both.

## Run it on a publication

With [uv](https://docs.astral.sh/uv/) installed, from this folder:

```sh
uv run govstack-compiler ../../bb-wallet
```

| Option | Meaning |
|---|---|
| `--event pull_request` or `release` | What started the run. `pull_request` is the default |
| `--tag v1.2.0` | The release tag, with `--event release` |
| `--strict` | Treat draft rules as if they were published, to see which failures will become errors |
| `--format text` or `json` | How to print the report. `text` is the default |
| `--offline` | Accepted for later versions. This version never uses the network |

It exits with 0 when no check failed, 1 when at least one error was found, and 2 when the compiler itself failed. Only files tracked by git are checked: run `git add` on a new file first.

## What this version does

Every rule of the Specification Framework is still a draft, so every failure is a warning. They become errors when the framework publishes them.

It checks the layout, `metadata.yml`, `authors.yml`, `toc.yml` and the pages of any publication. It does not check functionalities, requirements, term entries or anything that needs the GovStack Index, and lists those checks as skipped. It does not render.

## Develop

```sh
uv sync
uv run ruff check . && uv run ruff format --check . && uv run pytest
```

- The rules are in `src/govstack_compiler/framework/`, a copy of the modules of the Specification Framework. Do not edit it. Run `python tools/update_framework.py <checkout> <tag>` to update it.
- Which rules apply, and how severe a failure is, follows from that copy, in `src/govstack_compiler/ruleset.py`.
- The names of the checks are in `src/govstack_compiler/checks.py`. The tests fail if a rule names a check that does not exist, or no rule names a check.
- Namespaces, extensions and publication paths are in `src/govstack_compiler/namespaces.py`.
- `tests/test_checks.py` has a failing publication for every check. A check without one fails the tests.
- `tests/fixtures/` holds snapshots of two real publications. Do not edit them.
