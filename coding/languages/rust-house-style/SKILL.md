---
name: rust-house-style
description: "Apply the Rust house style when writing or reviewing Rust: Cargo, ownership, typed errors, async I/O, property tests."
---

# Writing Rust in the house style

Defaults for new code where the project has no established convention. In a local fix, follow the surrounding code; don't migrate it. In review, an established project convention is not a deviation.

## Toolchain and dependencies

- Stable Rust, edition 2024, resolver 3. Share metadata and versions at the workspace root.
- Forbid `unsafe` in first-party code. Use `nix` or another safe syscall wrapper.
- Commit `Cargo.lock`. Specify full versions: `"1.4.2"` is a caret requirement. Use `=` only for a deliberate compatibility pin.
- Keep features narrow. Prefer Rust-native dependencies when practical. See [dependencies and build checks](references/dependencies.md) when adding crates or changing CI or release settings.

## Types and errors

- Parse input at the boundary. Use newtypes for IDs or units that must not mix, enums for mutually exclusive states.
- Redact secrets in `Debug`. Require an explicit call for the raw value.
- Use `thiserror` when callers need to distinguish failures. Match variants or codes, not message text.
- Use `anyhow` at the application boundary. Name the failed operation and preserve the source error.
- After a write times out, check by the original operation ID whether it committed. If you can't tell, return an explicit unknown outcome. Retry only when the contract makes it safe.
- Reserve `unwrap` and `expect` for tests and provably infallible cases.

## Structure and ownership

- Prefer borrowing. Check `.clone()`, `.to_owned()`, `.to_string()`, `String::from` and `.to_vec()` for needless copies, and `.into()`, `format!`, `str::replace`, `join` and `collect()` for hidden allocations.
- Keep `main.rs` thin, visibility narrow and module names specific. Split crates to enforce a dependency or ownership boundary.
- Give mutable state and long-lived work an owner. Keep locks and transactions short, and durable commits explicit and fallible.
- Keep decisions synchronous, with async at I/O or coordination boundaries. Pass a timestamp when a decision only needs the current time. Inject clocks or transports when tests must control them.
- For identity, access or lifecycle decisions, see [design patterns](references/design-patterns.md).
- Discuss new comments before adding them, unless explicitly asked for one (`writing-comments` skill).

## Tests

- Use `proptest` for invariants, round trips and operation sequences. Keep named regressions. Fuzz parsers and untrusted input paths where it fits the risk.
- Use real components for their semantics. Test persistence by reopening a temporary store, retries and cancellation by controlling time and injecting faults.
- Use seeded simulation when separate concurrency tests miss important interleavings. Check important integrations end to end where authorized.
- Follow the project's test layout. Otherwise: a child `tests.rs` for substantial unit suites (`src/parser/tests.rs` for `src/parser.rs`, declared with `#[cfg(test)] mod tests;`), `tests/` for integration tests, `tests/common/` for shared helpers.
- For assertions, fixtures or regression design, see the `writing-tests` skill.
