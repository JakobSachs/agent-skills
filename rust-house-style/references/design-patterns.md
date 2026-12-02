# Rust design patterns

Use these when they remove a real ownership, access, or state invariant from the caller. Start with ordinary ownership and borrowing; don't add a registry, actor, or type-state API without a problem it solves.

## Typed IDs and generational handles

Use distinct types such as `RunId` and `SessionId` where the wrong ID would otherwise compile. When many parts of the program need to refer to mutable objects, let one store own them and pass IDs instead of distributing mutable shared pointers. Resolve IDs through the store and handle missing entries explicitly.

An ID and a handle serve different purposes. An ID names an entity; a generational handle refers to a particular occupancy of a reusable slot. If a stale handle could otherwise resolve to a different object, store both slot and generation and validate both on lookup. Test that removing an object and reusing its slot does not revive its old handle. An ordinary borrow or a non-reused ID doesn't need a generation.

## State enums and typestate

Use an enum when an object's current state is determined at runtime. Put state-specific data on the variants: `Queued`, `Running { started_at }`, and `Finished { outcome }` are clearer than a status plus several optional fields. Put legal transitions behind methods or a coordinator, and match exhaustively. An enum describes which states can exist; it doesn't by itself enforce which transitions are legal.

Use typestate when one caller can follow a compile-time sequence. A consuming `Prepared::start(self) -> Result<Running, StartError>` makes starting twice impossible with the same value and reserves running-only methods for `Running`. Separate structs are often enough; add generic state markers only when they earn their keep. Prefer a runtime enum across persistence, heterogeneous collections, or external events unless typestate buys a meaningful guarantee at a narrower boundary.

Combine the two when a legal call can end in different states. A `settle(self)` method available only on `Run<Running>` can return an enum carrying either `Run<Ready>` or `Run<Held>`. Only `Ready` can start new work. Don't erase an unresolved effect by returning the ready type on every path.

## Admission, execution, and settlement

Separate accepting work from running it and recording its outcome. For work that must survive restart, persist its identity and intent before dispatch, and its outcome after settlement. An accepted receipt is not a completion receipt. If dispatch or settlement is uncertain, reconcile under the original identity where possible; don't treat a recorded intent as permission to replay. Test interruption at the boundaries where a restart would otherwise have to guess.

## Narrow borrows and views

Pass the field a function needs rather than passing all of `&mut self`. Split disjoint borrows when one operation needs independent parts of the same owner. Bundle a narrow view when multiple fields form a stable interface. Use the extra type to limit what callers can inspect or change, not just to shorten a parameter list.

## Resource-owning tasks

Let one task own a resource when ordering, backpressure, or shutdown needs a single authority. Give callers a narrow command interface with bounded capacity and explicit replies. Separate losing interest in a reply from cancelling the work. On shutdown, distinguish requesting a drain from observing that the work is actually quiescent. Use a direct call or a simple lock when no task lifecycle is needed.
