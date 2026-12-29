---
name: python-house-style
description: "Apply the Python house style when writing or reviewing Python code. Covers uv, typed domain records, expected failures and Hypothesis."
---

# Writing Python in the house style

Use these defaults for new code where the project has no established convention. In review, don't report an established project convention as a deviation.

## Toolchain and dependencies

- Start with the standard library. Prefer a maintained dependency or existing service to hand-rolled infrastructure when it already solves the problem.
- Target Python 3.12 or newer. Use `uv` for projects and standalone scripts. Use Ruff, strict mypy, and pytest; enforce intentional package boundaries with import-linter. See [dependencies and build checks](references/dependencies.md) when choosing tooling or adding dependencies.

## Types and errors

- Design the domain types before the functions. Use frozen, slotted dataclasses by default and prefer immutable containers for their fields. Use `NewType` for identities or units that shouldn't be mixed, `Literal` or `StrEnum` for fixed vocabularies, and a union of records for workflow states with different data.
- Type function signatures and record fields. Avoid `Any` in the core. Use PEP 695 syntax for type aliases and generics.
- Parse and validate at the boundary, then trust typed values in the core. Keep domain types separate from database rows and wire formats. Use Pydantic for boundary models, not as the default domain record.
- Return expected failures as typed values. The [reservation example](references/design-patterns.md) shows a union of success and error records handled with `match` and `assert_never`. Use `None` for ordinary absence when no reason is needed. Let startup errors and infrastructure faults raise. Translate expected outcomes into HTTP responses or exit codes at the outer edge.

## Structure and effects

- Put decisions in pure functions over explicit inputs. Keep I/O, time, randomness, and persistence at the edges. Derive status from authoritative data rather than storing another flag; cache derived values only when useful.
- Default to free functions and records. Use `Protocol` for structural interfaces, plain parameters for dependency injection, and a class when it has state or a lifecycle to own. Don't add a class, mode flag, or framework without a concrete need.
- Prefer comprehensions and local assignment expressions when they make the code easier to read.
- See [design patterns](references/design-patterns.md) for protocol ownership, feature boundaries and reconcilers.

## Tests and changes

- Start with Hypothesis for invariants, round trips, and operation sequences. Use named examples for specific behavior and regressions. Use real database engines for claims about database semantics; use hand-written fakes and builders for controlled failures and inputs.
- Compare whole values and name tests for the behavior they protect. For fixtures, oracles, and flaky checks, see [writing-tests](../writing-tests/SKILL.md).
