---
name: designing-module-interfaces
description: "Design a module boundary from a realistic call and its failure case. Decide who owns each rule and what callers should have to remember."
---

# Designing module interfaces

Before designing internals, sketch the smallest realistic call site for the caller's task, including the failure or second call that exposes a consequential choice. Reuse an existing example or test that shows the intended use.

Two editors read revision 7 of a document. The first saves revision 8. The second must submit the revision its edit was based on.

```rust
let draft = documents.get(id)?;
let edited = edit(draft.contents());
match documents.put_if(id, edited, draft.revision()) {
    Ok(saved) => show_saved(saved),
    Err(PutError::Conflict { latest }) => show_conflict(draft, latest),
    Err(error) => return Err(error.into()),
}
```

The second submits 7 and gets a conflict; fetching the latest revision just before saving could overwrite the first edit. The caller handles the conflict; the module owns encoding, keys and transactions. If a batch must also update an index atomically, sketch that caller too.

Use current [research](../investigating-a-codebase/SKILL.md) to find applicable decisions and the closest existing module. Trace a real caller and check the module's guarantees. Justify a new abstraction by the concrete gap that reuse or extension would leave. Existing code is evidence about constraints, not a shape to keep.

For [planning](../planning-changes/SKILL.md) or review, carry forward the sketch, owning module, reuse decision and rejected shortcut.

## Comparing designs

An interface includes every rule callers must remember. A deep module hides substantial behavior behind a small one. The [glossary and design principles](../improving-codebase-architecture/references/language.md) define depth, seams, adapters, leverage and locality.

Compare designs on the same caller. For each, ask what would spread back into callers if you deleted the module, and whether a test can exercise the behavior through the same interface.

To explore more broadly with the user, see [alternative interfaces](../improving-codebase-architecture/references/interface-design.md). If a decision exceeds your brief, show its owner the competing call sites and trade-off. The [decision rule](references/decisions.md) identifies choices that need the user and how to preserve the answer.

## Check the implemented interface

When implementation is in scope, trace a real caller to the module that now owns the behavior. Check for a second implementation behind a matching interface. Compare the caller with the sketch and account for every difference against the goal, including knowledge, ordering and error handling; syntax may differ. Keep the example as a test when it captures the contract.
