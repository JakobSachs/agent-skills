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

Omit comments that only name an obvious type or restate a value. Put a field's meaning by the field, and a method's contract by the method.
