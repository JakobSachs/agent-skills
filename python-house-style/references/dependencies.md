# Python dependencies and build checks

These are defaults by need, not a starter manifest. Keep an existing project's toolchain unless changing it is part of the task. Check package versions and the supported Python range before making changes.

| Need | Default |
|---|---|
| Environments, dependencies, lockfile, tool execution | `uv`; manage projects through `pyproject.toml` and commit `uv.lock`. |
| HTTP server | FastAPI. |
| HTTP client | HTTPX. |
| SQL | SQLAlchemy Core; keep SQL and transactions explicit rather than mapping domain objects with an ORM. |
| External input and settings | Pydantic at the boundary. |
| Typed data conversion | `cattrs` when structuring and unstructuring records pays for itself. |
| Immutable mappings | `frozendict` when an immutable mapping is useful. |
| Structured logging | `structlog`. |
| CLI | `argparse` for smaller CLIs, Typer when it reduces command wiring. |
| Tests and properties | `pytest`, `hypothesis`. |

## Standalone tools

Use PEP 723 inline metadata for scripts that need dependencies. Run a script with `uv run --script script.py`, or add `#!/usr/bin/env -S uv run --script` when executable scripts are appropriate for the target platform. Keep project dependencies and tool groups in `pyproject.toml` rather than duplicating them in scripts.

## Checks for new projects

- Use Ruff to format and lint, with a broad rule selection tailored to the project. Run `ruff format --check` and `ruff check` through `uv run`.
- Run `mypy --strict` against the project's source targets and run `pytest`. PEP 695 syntax requires Python 3.12 or newer; follow the declared minimum version.
- Use import-linter (`lint-imports`) to enforce layer direction and public feature interfaces. Gate coverage on changed lines in CI using the project's coverage tooling; don't substitute a global percentage for that gate.
