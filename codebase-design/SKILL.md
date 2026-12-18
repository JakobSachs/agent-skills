---
name: codebase-design
description: "Design or change a module interface, including during implementation or handoff. Use when deciding what callers should know, where a responsibility belongs, or whether to introduce an abstraction. Skip for local changes that leave the interface and responsibilities alone."
---

# Designing a module interface

Start with a caller's task. Before designing the internals, sketch the smallest realistic call site that does the job. Include the failure or second call that exposes a consequential choice. If an existing example or test already shows the intended use, use it.

For example, two callers edit the same document. The second must detect a stale edit. What should the editor have to know?

```rust
let draft = documents.get(id)?;
documents.put_if(id, edited, draft.revision())?;
```

The caller handles a conflict. It doesn't choose a codec, format a storage key or assemble a transaction. If a batch must also update an index atomically, sketch that caller too before settling on `put_if`.

Find the existing module that comes closest. Trace a real caller and check what the module guarantees. If a new abstraction is warranted, name the concrete gap that reuse or an extension would leave. Existing code is evidence about constraints, not a requirement to keep its shape.

Carry the sketch and the reuse decision into the implementation brief. Before accepting the result, trace a real caller to the module that now owns the behavior. Check for a second implementation behind a matching interface. Compare the caller with the sketch. What extra knowledge, ordering or error handling does the caller need? Account for each difference against the goal. Keep the example as a test when it captures the contract. Don't require identical syntax.

## Comparing designs

A deep module hides substantial behavior behind a small interface. Its interface includes every rule callers have to remember. Use the shared [glossary and design principles](../improve-codebase-architecture/references/language.md) for depth, seams, adapters, leverage and locality.

Compare competing designs on the same caller. For each design, ask what would spread back into callers if you deleted the module, and whether a test can exercise the behavior through the same interface.

For a broader exploration with the user, see [alternative interfaces](../improve-codebase-architecture/references/interface-design.md). If a decision exceeds your brief, return the competing call sites and trade-off to the coordinator.
