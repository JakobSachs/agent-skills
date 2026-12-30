# Python dependencies and build checks

Defaults by need, not a starter manifest. Keep an existing project's toolchain unless changing it is part of the task. Check package versions and the supported Python range before making changes.

| Need | Default |
|---|---|
| Environments, dependencies, lockfile, tool execution | `uv`, `pyproject.toml`, committed `uv.lock` |
| HTTP server | FastAPI |
| HTTP client | HTTPX |
| SQL | SQLAlchemy Core with explicit SQL and transactions; no ORM-mapped domain objects |
| External input and settings | Pydantic at the boundary |
| Typed data conversion | `cattrs` when structuring and unstructuring records pays for itself |
| Immutable mappings | `frozendict` when useful |
| Structured logging | `structlog` |
| CLI | `argparse` if small, Typer when it reduces command wiring |
| Tests and properties | `pytest`, `hypothesis` |

## Standalone tools

Scripts with dependencies use PEP 723 inline metadata. Run them with `uv run --script script.py`, or add `#!/usr/bin/env -S uv run --script` where the target platform suits executable scripts. Keep project dependencies and tool groups in `pyproject.toml`, not duplicated in scripts.

## Checks for new projects

- `ruff format --check` and `ruff check` through `uv run`, with a broad rule selection tailored to the project.
- `requires-python` at `>=3.12`, or newer if needed. `mypy --strict` on the project's source targets, and `pytest`.
- import-linter (`lint-imports`) for layer direction and public feature interfaces.
- A CI coverage gate on changed lines, using the project's coverage tooling, not a global percentage.
