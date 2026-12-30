# Reviewing a UI

With a disposable instance, try long, missing and malformed content before reading the source, which rarely reveals layout faults. If you can't run the app, say so first and review from source. Read for state ownership, effects that sync state, async races and failures, component boundaries and use of browser features. Walk the main user tasks, and check that starting work on one item doesn't affect another you switch to.

Search hits such as `any`, `ts-ignore`, `!important`, `z-index`, `setTimeout`, `localStorage` or effect hooks are leads. Read the surrounding code before reporting one.

Rank the main findings by user impact, each with a location, a reachable example and the smallest useful correction. Then list minor defects briefly, not as a filled-in checklist. Label what you observed running and what you inferred from source. For a diff against a request, the `reviewing-changes` skill sets the process and report.
