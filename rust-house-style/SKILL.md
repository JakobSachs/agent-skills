---
name: rust-house-style
description: "Apply the Rust house style when writing or reviewing Rust code. Covers Cargo, ownership, typed errors, async I/O and property tests."
---

# Writing Rust in the house style

Use these defaults for new code where the project has no established convention. When making a local fix, follow the surrounding code, and don't turn it into a migration. In review, don't report an established project convention as a deviation.

## Toolchain and dependencies

- Use stable Rust, edition 2024, and resolver 3. Share metadata and versions at the workspace root.
- Forbid `unsafe` in first-party code. Use `nix` or another safe syscall wrapper.
- Commit `Cargo.lock`. Specify full versions: `"1.4.2"` is a caret requirement. Use `=` only for a deliberate compatibility pin.
- Keep features narrow. Prefer Rust-native dependencies when practical. See [dependencies and build checks](references/dependencies.md) when adding crates or changing CI or release settings.

## Types and errors

- Parse input at the boundary. Use newtypes for IDs or units that must not mix, and enums for mutually exclusive states.
- Redact secrets in `Debug`. Require an explicit call to access the raw value.
- Use `thiserror` when callers need to distinguish failures. Match variants or codes, not message text.
- Use `anyhow` at the application boundary. Name the failed operation and preserve the source error.
- Code that times out on a write should check, by the original operation ID, whether the write committed. If it can't tell, return an explicit unknown outcome. Retry only when the contract makes it safe.
- Reserve `unwrap` and `expect` for tests and provably infallible cases.

## Structure and ownership

- Prefer borrowing. Check `.clone()`, `.to_owned()`, `.to_string()`, `String::from`, and `.to_vec()` for needless copies.
- Watch for hidden allocations in `.into()`, `format!`, `str::replace`, `join`, and `collect()`.
- Keep `main.rs` thin and visibility narrow. Use specific module names. Split crates to enforce a dependency or ownership boundary.
- Give mutable state and long-lived work an owner. Keep locks and transactions short. Make durable commits explicit and fallible.
- Keep decisions synchronous. Use async at I/O or coordination boundaries. Pass a timestamp when a decision only needs the current time. Inject clocks or transports when tests need to control them.
- For identity, access, or lifecycle decisions, see [design patterns](references/design-patterns.md).
- An explicit request for a [code comment](../writing-comments/SKILL.md) settles whether to add it. Otherwise discuss new comments before adding them.

## Tests

- Use `proptest` for invariants, round trips, and operation sequences. Keep named regressions. Use fuzzing for parsers and untrusted input paths where it fits the risk.
- Use real components for their semantics. To test persistence, reopen a temporary store; to test retries and cancellation, control time and inject faults.
- Use seeded simulation when separate concurrency tests miss important interleavings. Check important integrations end to end where authorized.
- Follow the project's test layout. Otherwise use a child `tests.rs` for substantial unit suites (`src/parser/tests.rs` for `src/parser.rs`, declared with `#[cfg(test)] mod tests;`), `tests/` for integration tests, and `tests/common/` for helpers shared across suites.
- For assertions, fixtures, or regression design, see [writing-tests](../writing-tests/SKILL.md).
