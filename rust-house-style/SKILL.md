---
name: rust-house-style
description: "Apply the Rust house style when writing or reviewing Rust code. Covers Cargo, safe Rust, typed errors, ownership, async I/O, and proptest."
---

# Writing Rust

Use these defaults for new code where the project has no established convention.

## Toolchain and dependencies

- Use stable Rust, edition 2024, and resolver 3. Share package metadata and dependency versions at the workspace root. Forbid `unsafe` in first-party code; use `nix` or an equivalent safe syscall wrapper.
- Specify full version requirements and commit `Cargo.lock`. `"1.4.2"` is a caret requirement, not an exact pin. Use `=` only for a deliberate compatibility constraint. Keep features narrow and prefer Rust-native dependencies when practical.
- Check [the crate list and build gates](references/dependencies.md) when changing dependencies, CI, or release settings. Add crates for work the project actually does, not because they're defaults.

## Types and errors

- Parse external input into valid values at the boundary. Use newtypes when mixing IDs or units would be a bug, and enums for mutually exclusive states. Redact secrets in `Debug` and require explicit access to the underlying value.
- Return structured `thiserror` errors where callers need to distinguish failures. Use `anyhow` at the application boundary and add operation context without losing the source. Keep diagnostics readable and free of secrets; match variants or error codes, not message text.
- Keep an unknown outcome distinct from a confirmed failure. Reconcile against the original operation when the protocol supports it; otherwise report the uncertainty. Don't retry a possibly completed effect unless the operation's contract makes that safe. Reserve `unwrap` and `expect` for tests and provably infallible cases.

## Structure and ownership

- Prefer borrowing. Check `.clone()`, `.to_owned()`, `.to_string()`, `String::from`, and `.to_vec()` for needless copies, and watch for hidden allocations in `.into()`, `format!`, `replace`, `join`, and `collect()`.
- Keep `main.rs` thin and the normal execution path easy to find. Keep visibility narrow. Use specific module names; split crates when there is a dependency or ownership boundary worth enforcing.
- Give mutable state and long-lived work an explicit owner. Keep locks and transactions short, and make durable commits explicit and fallible.
- When designing identity, access, or lifecycle, see [design patterns](references/design-patterns.md) for typed IDs and generational handles, state enums and typestate, narrow borrows, and resource-owning tasks.
- Separate decisions from effects. Keep pure work synchronous and keep async at the I/O and coordination boundaries. Pass a timestamp when all a decision needs is the current time. Inject clocks, transports, and other effects where tests need control over them, not by default.
- Discuss new code comments before adding them.

## Tests

- Use `proptest` for invariants, round trips, and operation sequences. Keep named examples and regressions for specific behavior. Fuzz parsers and untrusted input paths.
- Use real components when testing their semantics. Reopen a temporary SQLite store to prove persistence. Use fake time and injected faults to test ordering, retries, and cancellation; synchronize on conditions rather than sleeps. Consider seeded simulation when specific concurrency tests can't exercise enough interleavings.
- Verify important integrations with a focused end-to-end check where authorized.
- Follow the project's test layout. For new code, use sibling `tests.rs` for substantial unit suites, `tests/` for integration tests, and `tests/common/` only for helpers actually shared by multiple suites.
- When choosing assertions, fixtures, or a regression test, see [writing-good-tests](../writing-good-tests/SKILL.md).
