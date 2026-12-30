# Rust dependencies and build gates

Defaults by need for new dependencies and projects, not a starter manifest. Keep an established project's dependency and CI setup; don't migrate unrelated code. Check the selected release's features before adding a dependency. Document unusual choices where the next update will find them.

- Stable Rust, edition 2024, resolver 3. Share metadata and versions at the workspace root.
- Commit `Cargo.lock`. Specify full versions: `"1.4.2"` is a caret requirement. Use `=` only for a deliberate compatibility pin.
- Keep features narrow. Prefer Rust-native dependencies when practical.

| Need | Default |
|---|---|
| Async I/O | `tokio`, plus `tokio-stream` for stream adapters; `std` for synchronous code |
| Errors | `thiserror` in libraries, `anyhow` at the application boundary |
| Data formats | `serde`, `serde_json` |
| Diagnostics | `tracing`, `tracing-subscriber`; JSON output for deployed services that consume it |
| Telemetry export | `opentelemetry`, `opentelemetry-otlp`, when needed |
| HTTP and TLS | `reqwest`, defaults off, Rustls enabled. Add `rustls` directly only to configure TLS yourself. |
| Async SQL | `sqlx`, defaults off, required backend, Tokio runtime. Add TLS when a network database needs it (SQLite doesn't), macros when checked queries are useful. |
| Synchronous SQLite | `rusqlite`, also for direct SQLite APIs. For local text search, prefer FTS5 before a separate index. |
| gRPC | `tonic`, `prost` |
| In-process async cache | `moka` with `future` |
| IDs | `uuid`: v7 where time-ordered stored IDs help, v4 for random IDs |
| URLs, IP networks, HTTP types | `url`, `ipnet`, `http` |
| Unix and filesystem | `nix` for syscalls; `ignore`, `globset` for walking and matching |
| Git reads | `gix` |
| Tests | `proptest`, `tempfile`, `wiremock`; Tokio `test-util` for paused async time |

## Defaults for new workspaces and CI

- Share edition, license and publish policy in `[workspace.package]` and versions in `[workspace.dependencies]`; member crates inherit them. Virtual workspaces must set resolver 3 explicitly.
- Run `cargo fmt --all -- --check`, `cargo clippy --workspace --all-targets --all-features -- -D warnings`, `cargo test --workspace` and `cargo deny check`. If features conflict, use the project's supported feature matrix.
- Allowlist licenses and registries. Deny unknown sources and yanked dependencies. Give every advisory exception a reason and recheck date.
- Run `cargo-fuzz` on nightly for parsers and untrusted-input paths, separate from the stable build.
- Use `strip = "symbols"` for shipped release binaries when diagnostics don't need them, or keep an unstripped artifact separately.
