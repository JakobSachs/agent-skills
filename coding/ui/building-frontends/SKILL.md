---
name: building-frontends
description: "Design, build or review a web UI: state and data flow, browser behavior, and whether a new user can tell what happened and what to do next. Not for visual scoring (ui-council)."
---

# Building frontends

On each screen, a reasonably competent new user should know what it is, what happened and what they can do next, without documentation. Apply the [code decisions](references/code.md) when touching state, data or components, and the [interface decisions](references/ui.md) when touching anything a user reads or operates. Project conventions and user constraints override both.

When building or reviewing, never stop a shared service or write to real data to exercise a state. Use a development instance with disposable data. Without one, only look.

When building or reviewing, list what you didn't exercise or observe. Reading source doesn't show that layout, focus or keyboard use work.

## Design

For each screen, name the user's goal and most important action. Settle the empty, loading, failed and success states before writing components. Decide which state belongs in the URL and who owns the rest. For flows people leave and return to, see [designing-for-interrupted-attention](../designing-for-interrupted-attention/SKILL.md).

## Build

Keep a small edit small. Apply the decisions to what you touch; mention nearby problems without fixing them.

Exercise what the edit could affect in a browser. Without a browser, run the other checks and list what remains unobserved. A label change that can't affect layout or behavior needs only a read of the diff.

- **Data flows:** in a development instance, simulate slow requests and failures with HTML or empty bodies. Then let requests succeed and check that the user can carry on without reloading.
- **Layout:** try the longest realistic content at the supported screen sizes, including a phone. Check that the user can reach all of it, not just that the page fits.

## Review

Before reviewing an existing UI or a UI diff, read [reviewing a UI](references/review.md): what to try before opening the source, what to look for in it and how to rank findings.
