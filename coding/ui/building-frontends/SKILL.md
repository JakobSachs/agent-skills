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

Exercise what the edit could affect in a browser, or run the other checks if you have none. A label change that can't affect layout or behavior needs only a read of the diff.

- **Data flows:** in a development instance, simulate slow requests and failures with HTML or empty bodies. Then let requests succeed and check that the user can carry on without reloading.
- **Layout:** try the longest realistic content at the supported screen sizes, including a phone. Check that the user can reach all of it, not just that the page fits.

## Review

With a disposable instance, try long, missing and malformed content before reading the source, which rarely reveals layout faults. If you can't run the app, say so first and review from source. Read for state ownership, effects that sync state, async races and failures, component boundaries and use of browser features. Walk the main user tasks, and check that starting work on one item doesn't affect another you switch to.

Search hits such as `any`, `ts-ignore`, `!important`, `z-index`, `setTimeout`, `localStorage` or effect hooks are leads. Read the surrounding code before reporting one.

Rank the main findings by user impact, each with a location, a reachable example and the smallest useful correction. Then list minor defects briefly, not as a filled-in checklist. Label what you observed running and what you inferred from source. For a diff against a request, the `reviewing-changes` skill sets the process and report.
