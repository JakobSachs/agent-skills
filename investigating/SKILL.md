---
name: investigating
description: Use when a bug, failing test or unexpected behavior has an unknown cause.
---

# Investigating

Reproduce the failure or observe it in existing evidence. If a write may already have succeeded, check what happened before retrying. Compare the failing path with a working one when there’s a close match. Trace where actual behavior first diverges from expected behavior before proposing a fix.

## Evidence

- Read relevant design records and local code first; search history, remote refs, running systems, or external sources only when they can resolve a live uncertainty.
- State what you checked and distinguish observation from inference. A local checkout does not establish what is on a remote default branch; identify the ref before making that claim.
- For a failure, test one falsifiable hypothesis at a time. Discard disproven causes. If repeated attempts show your understanding of the system is wrong, return to the symptom and gather new evidence rather than stacking fixes.

If the same test passes and fails under the same conditions, see [intermittent tests](../writing-good-tests/references/flaky.md). A rerun that passes does not settle the cause.

Respect access restrictions even for read-only inspection. Don't print secrets or copy restricted customer content into the report. For a failure found during [a change](../workflow/SKILL.md), return the smallest reproduction, first divergence and disproven explanations. Let the coordinator choose the correction. A standalone investigation ends with the diagnosis unless implementation was requested.
