# Rust tests

- Use `proptest` for invariants, round trips and operation sequences. Keep named regressions. Fuzz parsers and untrusted input paths where it fits the risk.
- Use real components for their semantics. Test persistence by reopening a temporary store, retries and cancellation by controlling time and injecting faults.
- Use seeded simulation when separate concurrency tests miss important interleavings. Check important integrations end to end where authorized.
- Follow the project's test layout. Otherwise: a child `tests.rs` for substantial unit suites (`src/parser/tests.rs` for `src/parser.rs`, declared with `#[cfg(test)] mod tests;`), `tests/` for integration tests, `tests/common/` for shared helpers.
- For assertions, fixtures or regression design, see the `writing-tests` skill.
