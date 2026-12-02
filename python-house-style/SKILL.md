---
name: python-house-style
description: "Use when writing, modifying, or reviewing Python. Covers uv, typed domain models, expected failures as values, functional architecture, and property-based tests."
---

# Writing Python

Follow the project's established contracts. Apply these defaults to new code; don't turn an unrelated change into a style or tooling migration.

## Toolchain and dependencies

- Start with the standard library. Prefer a maintained dependency or existing service to hand-rolled infrastructure when it already solves the problem.
- Use `uv` for projects and standalone scripts. Use Ruff, strict mypy, and pytest; enforce intentional package boundaries with import-linter. See [dependencies and build checks](references/dependencies.md) when choosing tooling or adding dependencies.

## Types and errors

- Design the domain types before the functions. Use frozen, slotted dataclasses by default and prefer immutable containers for their fields. Use `NewType` for identities or units that shouldn't be mixed, `Literal` or `StrEnum` for fixed vocabularies, and a union of records for workflow states with different data.
- Type function signatures and record fields. Avoid `Any` in the core. Use PEP 695 aliases and generics when the project's minimum Python version supports them.
- Parse and validate at the boundary, then trust typed values in the core. Keep domain types separate from database rows and wire formats. Use Pydantic for boundary models, not as the default domain record.
- Return expected failures as typed values. Use plain unions of the success type and small error records; handle them with `match` and `assert_never`. Use `None` for ordinary absence when no reason is needed. Let startup errors and infrastructure faults raise; translate expected outcomes into HTTP responses or exit codes at the outer edge.

## Structure and effects

- Put decisions in pure functions over explicit inputs. Keep I/O, time, randomness, and persistence at the edges. Derive status from authoritative data rather than storing another flag; cache derived values only when useful.
- Default to free functions and records. Use `Protocol` for structural interfaces, plain parameters for dependency injection, and a class when it has state or a lifecycle to own. Don't add a class, mode flag, or framework without a concrete need.
- See [design patterns](references/design-patterns.md) for workflow unions, Protocol ownership, feature boundaries, and reconcilers. Prefer comprehensions and local assignment expressions when they make the code easier to read.

## Tests and changes

- Start with Hypothesis for invariants, round trips, and operation sequences. Use named examples for specific behavior and regressions. Use real database engines for claims about database semantics; use hand-written fakes and builders for controlled failures and inputs.
- Generate data the real producer can emit. Cross-check with an independent oracle or real producer output when two views could share the same bug. Compare whole values and name tests for the behavior they protect.
- Treat flakiness as a bug; don't skip or retry a flaky check to make CI green. Report blocked or unrun tests separately.
- Prefer clear names and interfaces. When a comment is warranted, state the invariant or why it exists. Fix the cause within scope; split unrelated concerns and whitespace changes from behavior changes.
