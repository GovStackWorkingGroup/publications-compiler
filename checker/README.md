# govstack-compiler

Checks a GovStack publication repository. What it checks is set in [`requirements/`](../requirements/), and every message names the requirement it comes from.

## Run it on a publication

With [uv](https://docs.astral.sh/uv/) installed, from this folder:

```sh
uv run govstack-compiler ../../bb-wallet
```

| Option | Meaning |
|---|---|
| `--event pull_request` or `release` | What started the run. `pull_request` is the default |
| `--tag v1.2.0` | The release tag, with `--event release` |
| `--format text` or `json` | How to print the report. `text` is the default |
| `--offline` | Accepted for later versions. This version never uses the network |

It exits with 0 when no check failed, 1 when at least one error was found, and 2 when the compiler itself failed. Only files tracked by git are checked: run `git add` on a new file first.

## What this version does

It checks the layout, `metadata.yml`, `authors.yml`, `toc.yml` and the pages of any publication. It does not check functionalities, requirements, term entries or anything that needs GovStack Records, and lists those checks as skipped. It does not render.

## Develop

```sh
uv sync
uv run ruff check . && uv run ruff format --check . && uv run pytest
```

- The severity of every check is in `src/govstack_compiler/severity.py`, and nowhere else.
- Namespaces, profiles and publication paths are in `src/govstack_compiler/namespaces.py`.
- `tests/test_checks.py` has a failing publication for every check. A check without one fails the tests.
- `tests/fixtures/` holds snapshots of two real publications. Do not edit them.
