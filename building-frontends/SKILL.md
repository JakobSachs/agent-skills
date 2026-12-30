---
name: building-frontends
description: "Design, build or review a web UI: state and data flow, browser behavior, and whether a new user can tell what happened and what to do next. Not for visual scoring (ui-council)."
---

# Building frontends

For each screen, ask: could a reasonably competent new user tell what this is, what happened and what they can do next, without documentation? Apply the [code decisions](references/code.md) when touching state, data or components, and the [interface decisions](references/ui.md) when touching anything a user reads or operates. Where these conflict with the project's conventions or the user's constraints, follow the project or user.

When building or reviewing, never stop a shared service or write to real data to exercise a state. Use a development instance with disposable data. If there isn't one, only look, and list what you didn't exercise.

## Design

Name what the user is trying to do on each screen and the action that matters most. Settle the empty, loading, failed and success states before writing components. Decide which state belongs in the URL and who owns the rest. For flows people leave and return to, see [designing-for-interrupted-attention](../designing-for-interrupted-attention/SKILL.md).

## Build

Keep a small edit small. Apply the decisions to what you touch and mention nearby problems without fixing them.

Exercise what the edit could affect in a browser. A label change that can't affect layout or behavior needs only a read of the diff.

- For changed data flows, simulate slow requests and failures with HTML or empty bodies in a development instance. Then let requests succeed again and check that the user can carry on without reloading.
- For layout changes, try the longest realistic content at the supported screen sizes, including a phone. Check that the user can reach all of it, not just that the page fits.

Say which states you didn't exercise. Reading source doesn't show that layout, focus or keyboard use work. Without a browser, run the other checks and list what remains unobserved.

## Review

If a disposable instance is available, try long, missing and malformed content before reading the source, which rarely reveals layout faults. If you can't run the app, review from source, say so first and list what remains unobserved. Read for state ownership, effects that sync state, async races and failures, component boundaries and use of browser features. Walk the main user tasks, including starting work on one item and switching to another to check that the second is unaffected.

Search hits such as `any`, `ts-ignore`, `!important`, `z-index`, `setTimeout`, `localStorage` or effect hooks are leads. Read the surrounding code before reporting one.

Rank the main findings by user impact. Give each a location, a reachable example and the smallest useful correction. Then list minor defects briefly. Don't return a filled-in checklist. Label what you observed running and what you inferred from source. For a diff against a request, [reviewing-changes](../reviewing-changes/SKILL.md) sets the process and report.
