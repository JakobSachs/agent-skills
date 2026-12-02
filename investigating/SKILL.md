---
name: investigating
description: "Trace unexpected behavior when the cause is unknown, such as a bug, failing test, or incident. A straightforward code lookup does not need this workflow."
---

# Investigating

Reproduce the failure or observe it in existing evidence. If a write may already have succeeded, check what happened before retrying. Compare the failing path with a working one when there’s a close match. Trace where actual behavior first diverges from expected behavior before proposing a fix.

## Evidence

- Read relevant design records and local code first; search history, remote refs, running systems, or external sources only when they can resolve a live uncertainty.
- State what you checked and distinguish observation from inference. A local checkout does not establish what is on a remote default branch; identify the ref before making that claim.
- For a failure, test one falsifiable hypothesis at a time. Discard disproven causes. If repeated attempts show the model is wrong, return to the symptom and gather new evidence rather than stacking fixes.
- Reuse an existing implementation when it answers the question; do not propose a new mechanism before checking.

If the same test passes and fails under the same conditions, see [intermittent tests](../writing-good-tests/references/flaky.md). A rerun that passes does not settle the cause.

Respect access restrictions even for read-only inspection. Don't print secrets or copy restricted customer content into the report. Stop at investigation unless implementation is requested.
