---
name: python-house-style
description: "Apply the Python house style when writing or reviewing Python: uv, typed domain records, expected failures, Hypothesis."
---

# Writing Python in the house style

Defaults for new code where the project has no established convention. In review, an established project convention is not a deviation.

## Toolchain and dependencies

- Standard library first. Prefer a maintained dependency or existing service that already solves the problem over hand-rolled infrastructure.
- Python 3.12 or newer, `uv` for projects and standalone scripts, Ruff, strict mypy, pytest, and import-linter for intentional package boundaries. See [dependencies and build checks](references/dependencies.md) when choosing tooling or adding dependencies.

## Types and errors

- Design domain types before functions. Default to frozen, slotted dataclasses, preferably with immutable containers as fields. Use `NewType` for identities or units that shouldn't mix, `Literal` or `StrEnum` for fixed vocabularies, and a union of records for workflow states with different data.
- Type function signatures and record fields. Avoid `Any` in the core. Use PEP 695 type aliases and generics.
- Parse and validate at the boundary, then trust typed values in the core. Keep domain types separate from database rows and wire formats. Pydantic is for boundary models, not the default domain record.
- Return expected failures as typed values, handled with `match` and `assert_never` ([example](references/design-patterns.md)). Use `None` for ordinary absence that needs no reason. Let startup errors and infrastructure faults raise. Translate expected outcomes into HTTP responses or exit codes at the outer edge.

## Structure and effects

- Put decisions in pure functions over explicit inputs, and I/O, time, randomness and persistence at the edges. Derive status from authoritative data, not another stored flag; cache derived values only when useful.
- Default to free functions and records. Use `Protocol` for structural interfaces, plain parameters for dependency injection, and a class when it owns state or a lifecycle. Add no class, mode flag or framework without a concrete need.
- Prefer comprehensions and local assignment expressions when they read better.
- See [design patterns](references/design-patterns.md) for protocol ownership, feature boundaries and reconcilers.

## Tests

- Start with Hypothesis for invariants, round trips and operation sequences. Use named examples for specific behavior and regressions, real database engines for database semantics, and hand-written fakes and builders for controlled failures and inputs.
- Compare whole values. Name tests for the behavior they protect. For fixtures, oracles and flaky checks, see the `writing-tests` skill.
