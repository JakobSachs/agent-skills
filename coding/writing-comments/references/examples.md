# Comment examples

Explain the constraint, not the syntax or the event that revealed it.

```rust
// Bound retries so an unavailable upstream cannot hold a worker indefinitely.
const MAX_RETRIES: u32 = 3;
```

```rust
//! Lease expiry uses a monotonic deadline; wall time detects suspension that
//! may have frozen the monotonic clock.
```

Omit comments that only name an obvious type or restate a value. Document a field at the field and a method's contract at the method.
