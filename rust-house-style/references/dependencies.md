# Rust dependencies and build gates

These are defaults by need, not a starter manifest. On established projects, use the existing dependency and CI setup. Apply these defaults when choosing new dependencies or setting up new projects, not as a reason to migrate unrelated code. Check the selected release's features before adding a dependency. Document unusual choices where they can be found during the next update.

| Need | Default |
|---|---|
| Async I/O | `tokio`; add `tokio-stream` for stream adapters. Use `std` for synchronous code. |
| Errors | `thiserror` in libraries; `anyhow` at the application boundary. |
| Data formats | `serde`, `serde_json`. |
| Diagnostics | `tracing`, `tracing-subscriber`; enable JSON output for deployed services that consume it. |
| Telemetry export | `opentelemetry`, `opentelemetry-otlp` when an exporter is needed. |
| HTTP and TLS | `reqwest` with defaults off and Rustls enabled. Add `rustls` directly only to configure TLS yourself. |
| Async SQL | `sqlx` with defaults off, the required backend, and the Tokio runtime. Add TLS for network database connections when needed, and macros for checked queries when useful. SQLite needs no TLS feature. |
| Synchronous SQLite | `rusqlite`, also useful for direct SQLite APIs. Prefer FTS5 for local text search before adding a separate index. |
| gRPC | `tonic`, `prost`. |
| In-process async cache | `moka` with `future`. |
| IDs | `uuid`: v7 where time-ordered stored IDs help; v4 for random IDs. |
| URLs, IP networks, HTTP types | `url`, `ipnet`, `http`. |
| Unix and filesystem | `nix` for syscalls; `ignore` and `globset` for walking and matching. |
| Git reads | `gix`. |
| Tests | `proptest`, `tempfile`, `wiremock`; Tokio `test-util` for paused async time. |

## Defaults for new workspaces and CI

- Share edition, license, and publish policy through `[workspace.package]`. Declare shared versions in `[workspace.dependencies]` and inherit them in member crates. Set resolver 3 explicitly for virtual workspaces.
- Run `cargo fmt --all -- --check`, `cargo clippy --workspace --all-targets --all-features -- -D warnings`, `cargo test --workspace`, and `cargo deny check`. If features conflict, use the project's supported feature matrix.
- Allowlist licenses and registries; deny unknown sources and yanked dependencies. Record a reason and recheck date for every advisory exception.
- Use `cargo-fuzz` on nightly for parsers and untrusted-input paths. Keep fuzz tooling separate from the stable build.
- Use `strip = "symbols"` for shipped release binaries when diagnostics don't require them, or retain an unstripped artifact separately.
