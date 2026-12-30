# Rust design patterns

Use these when they take a real ownership, access or state invariant off the caller. Start with ordinary ownership and borrowing; add no registry, actor or type-state API without a problem it solves.

## Typed IDs and generational handles

Newtypes stop unrelated identifiers from mixing. A generation stops a stale handle from resolving to a different object after slot reuse.

```rust
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
struct RunId(u64);

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
struct SessionId(u64);

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
struct Handle {
    slot: usize,
    generation: u64,
}

struct Entry<T> {
    generation: u64,
    value: Option<T>,
}

struct Store<T> {
    entries: Vec<Entry<T>>,
}

impl<T> Store<T> {
    fn get(&self, handle: Handle) -> Option<&T> {
        let entry = self.entries.get(handle.slot)?;
        if entry.generation != handle.generation {
            return None;
        }
        entry.value.as_ref()
    }
}
```

Use a store and handles when many parts of the program refer to mutable objects without owning them. Include a generation only if slots are reused and stale references could name a new object; a never-reused ID or ordinary borrow needs none. Advance the generation before reusing a slot, and test that the previous handle no longer resolves.

## Runtime state and typestate

Represent runtime-varying state with an enum, each variant holding its valid fields:

```rust
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
struct UnixMillis(u64);

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum Outcome {
    Succeeded,
    Failed,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum RunState {
    Queued,
    Running { started_at: UnixMillis },
    Finished { outcome: Outcome },
}

fn can_start(state: &RunState) -> bool {
    matches!(state, RunState::Queued)
}
```

An enum rules out impossible field combinations, not illegal transitions. Put transitions behind methods or a coordinator and match exhaustively.

Use typestate when one caller follows a compile-time sequence:

```rust
use std::marker::PhantomData;

#[derive(Debug)]
struct Ready;

#[derive(Debug)]
struct Held;

#[derive(Debug)]
struct Lock<State> {
    state: PhantomData<State>,
}

impl Lock<Ready> {
    fn acquire(self) -> Lock<Held> {
        Lock { state: PhantomData }
    }
}

impl Lock<Held> {
    fn release<E>(
        self,
        unlock: impl FnOnce() -> Result<(), E>,
    ) -> Result<Lock<Ready>, (Lock<Held>, E)> {
        match unlock() {
            Ok(()) => Ok(Lock { state: PhantomData }),
            Err(error) => Err((self, error)),
        }
    }
}
```

Consuming `self` prevents acquiring the same value twice, and release is unavailable before acquire. A failed release returns the held lock with its error, not a claim that the resource is ready. Separate state-specific structs are often enough without generic markers. Prefer runtime enums across persistence, heterogeneous collections or external events. Combine both when a transition has several valid outcomes, and don't map an unresolved effect to a ready state.

## Narrow borrows

Pass only the data an operation needs, not all of `&mut self`:

```rust
struct Worker {
    attempts: u32,
    last_error: Option<String>,
    name: String,
}

fn record_attempt(attempts: &mut u32, last_error: &mut Option<String>) {
    *attempts += 1;
    *last_error = None;
}

impl Worker {
    fn retry(&mut self) {
        record_attempt(&mut self.attempts, &mut self.last_error);
    }
}
```

Split disjoint borrows when one operation needs independent parts of an owner. Bundle a narrow view when several fields form a stable interface, to limit what callers can inspect or change, not only to shorten a parameter list.

## Admission, execution, and settlement

When accepted work must survive restart, persist intent before dispatch and outcome after settlement. An accepted receipt is not a completion receipt. Reconcile uncertain execution under its original identity; never replay it blindly.

```rust
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
struct OperationId(u64);

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum Outcome {
    Succeeded,
    Failed,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, thiserror::Error)]
enum JournalError {
    #[error("journal unavailable")]
    Unavailable,
}

trait Journal {
    fn record_intent(&mut self, id: OperationId) -> Result<(), JournalError>;
    fn record_outcome(&mut self, id: OperationId, outcome: Outcome) -> Result<(), JournalError>;
}

#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum Execution {
    Settled(Outcome),
    Unknown,
}

#[derive(Debug, Clone, Copy, PartialEq, Eq, thiserror::Error)]
enum ExecuteError {
    #[error("could not record intent")]
    IntentRecordingFailed(#[source] JournalError),
    #[error("could not record outcome {outcome:?}")]
    OutcomeRecordingFailed {
        outcome: Outcome,
        #[source]
        error: JournalError,
    },
}

fn execute(
    journal: &mut impl Journal,
    id: OperationId,
    perform: impl FnOnce(OperationId) -> Execution,
) -> Result<Execution, ExecuteError> {
    journal
        .record_intent(id)
        .map_err(ExecuteError::IntentRecordingFailed)?;

    match perform(id) {
        Execution::Unknown => Ok(Execution::Unknown),
        Execution::Settled(outcome) => {
            journal
                .record_outcome(id, outcome)
                .map_err(|error| ExecuteError::OutcomeRecordingFailed { outcome, error })?;
            Ok(Execution::Settled(outcome))
        }
    }
}
```

A known operation failure is a settled `Outcome::Failed`, not `Execution::Unknown`. An intent-recording error means this function did not attempt dispatch; an outcome-recording error preserves the known result. In both, the journal write may still have taken effect, so reconcile by operation ID. Test these paths with a journal that can fail each write.

## Resource-owning tasks

Give one task ownership of a resource when ordering, backpressure or shutdown needs a single authority; without a task lifecycle, use a direct call or simple lock. Callers use a bounded command channel and receive explicit replies. Losing interest in a reply should not silently cancel the work. On shutdown, distinguish requesting a drain from observing that work is quiescent.
