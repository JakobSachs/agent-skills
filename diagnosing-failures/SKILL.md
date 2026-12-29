---
name: diagnosing-failures
description: "Investigate a bug, failing test or unexpected behavior whose cause is unknown, or retry a failed or interrupted operation. Check whether it already succeeded and whether replay is safe. For a fix, continue with workflow."
---

# Diagnosing failures

For an interrupted operation, check whether it already took effect before reproducing or retrying it. A timeout can follow a successful commit. If the user asked for a retry, carry it out once you've established that it's safe. Report an existing success instead of repeating it. If the outcome is unknown and replay could duplicate an effect, explain what evidence would settle it.

For a diagnosis, reproduce the failure safely or use existing evidence. Unless the user asked for changes, keep reproductions and instrumentation in a disposable copy or scratch location, or remove them before reporting, and give the reproduction in the reply. Compare with a working path and locate the first divergence from expected behavior.

For duplicate records, follow the idempotency key from the caller to storage. A tracing ID can change on each attempt. If both attempts supplied the same key, check where duplicate protection failed. If the keys differ, find out why the retry acquired a new one.

## Evidence

- Read relevant design records and local code first. Search history, remote refs, running systems, or external sources only when they can resolve a live uncertainty.
- State what you checked and distinguish observation from inference. A local checkout does not establish what is on a remote default branch; identify the ref before making that claim.
- For a failure, test one falsifiable hypothesis at a time. Discard disproven causes. If attempts show your model of the system is wrong, return to the symptom and gather new evidence instead of stacking fixes. Repairs count toward workflow's [stopping rule](../workflow/SKILL.md#finish-the-work).

If the same test passes and fails under the same conditions, see [intermittent tests](../writing-tests/references/flaky.md). A rerun that passes does not settle the cause.

Respect access restrictions even for read-only inspection. Keep secrets and restricted customer content out of the report. Return the smallest reproduction, first divergence and disproven explanations. If the cause remains open, give the next observation that would distinguish the remaining explanations. Stop at diagnosis unless the user asked for more. For a fix, continue with [workflow](../workflow/SKILL.md).
