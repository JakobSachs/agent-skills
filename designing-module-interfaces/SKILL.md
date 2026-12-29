---
name: designing-module-interfaces
description: "Design a module boundary from a realistic call and its failure case. Decide who owns each rule and what callers should have to remember."
---

# Designing module interfaces

Start with a caller's task. Before designing the internals, sketch the smallest realistic call site that does the job. Include the failure or second call that exposes a consequential choice. If an existing example or test already shows the intended use, use it.

Two editors read revision 7 of the same document. The first saves revision 8. The second must submit the revision its edit was based on.

```rust
let draft = documents.get(id)?;
let edited = edit(draft.contents());
match documents.put_if(id, edited, draft.revision()) {
    Ok(saved) => show_saved(saved),
    Err(PutError::Conflict { latest }) => show_conflict(draft, latest),
    Err(error) => return Err(error.into()),
}
```

The second editor submits 7 and gets a conflict. Fetching the latest revision just before saving could overwrite the first edit. The caller handles the conflict while the module owns encoding, keys and transactions. If a batch must also update an index atomically, sketch that caller too.

Use current [research](../investigating-a-codebase/SKILL.md) to identify the applicable decisions and the closest existing module. Trace a real caller and check what the module guarantees. If a new abstraction is warranted, name the concrete gap that reuse or an extension would leave. Existing code is evidence about constraints, not a requirement to keep its shape.

For [planning](../planning-changes/SKILL.md) or review, carry forward the sketch, owning module, reuse decision and rejected shortcut.

## Comparing designs

A deep module hides substantial behavior behind a small interface. Its interface includes every rule callers have to remember. Use the shared [glossary and design principles](../improving-codebase-architecture/references/language.md) for depth, seams, adapters, leverage and locality.

Compare competing designs on the same caller. For each design, ask what would spread back into callers if you deleted the module, and whether a test can exercise the behavior through the same interface.

For a broader exploration with the user, see [alternative interfaces](../improving-codebase-architecture/references/interface-design.md). If a decision exceeds your brief, show the competing call sites and trade-off to whoever owns that decision. Use the [decision rule](references/decisions.md) to identify choices that need the user and to preserve the answer.

## Check the implemented interface

When implementation is in scope, trace a real caller to the module that now owns the behavior. Check for a second implementation behind a matching interface. Compare the caller with the sketch. What extra knowledge, ordering or error handling does the caller need? Account for each difference against the goal. Keep the example as a test when it captures the contract. Don't require identical syntax.
