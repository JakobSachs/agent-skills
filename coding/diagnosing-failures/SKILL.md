---
name: diagnosing-failures
description: "Investigate a bug, failing test or unexpected behavior whose cause is unknown, or retry a failed or interrupted operation. Check whether it already succeeded and whether replay is safe. For a fix, continue with workflow."
---

# Diagnosing failures

**Interrupted operation.** Before reproducing or retrying, check whether it took effect: a timeout can follow a successful commit. Report an existing success instead of repeating it. Carry out a requested retry once you've established it's safe. If the outcome is unknown and replay could duplicate an effect, say what evidence would settle it.

**Diagnosis.** Reproduce the failure safely or use existing evidence. Compare with a working path to locate the first divergence from expected behavior. Unless the user asked for changes, keep reproductions and instrumentation in a disposable copy or scratch location, or remove them before reporting, and give the reproduction in the reply.

**Duplicate records.** Follow the idempotency key from caller to storage, not a tracing ID, which can change per attempt. If both attempts used the same key, find where duplicate protection failed. If not, find why the retry got a new one.

## Evidence

- Read relevant design records and local code first. Search history, remote refs, running systems or external sources only to resolve a live uncertainty.
- State what you checked and separate observation from inference. A local checkout doesn't show what is on a remote default branch; identify the ref before claiming that.
- Test one falsifiable hypothesis at a time and discard disproven causes. If your model of the system proves wrong, return to the symptom for new evidence instead of stacking fixes. Repairs count toward workflow's [stopping rule](../workflow/SKILL.md#finish-the-work).
- If a test passes and fails under the same conditions, see [intermittent tests](../writing-tests/references/flaky.md). A passing rerun doesn't settle the cause.
- Respect access restrictions even for read-only inspection. Keep secrets and restricted customer content out of the report.

Stop at diagnosis unless asked for more. For a fix, continue with [workflow](../workflow/SKILL.md).

Report with these labels, dropping empty ones. Skip them when a sentence or two suffices, as for a typo or a retry that had already succeeded.

```md
- **Cause:** <the first divergence, where it happens and how it produces the symptom. If unproven, "Open", then what the evidence supports so far>
- **Reproduction:** <smallest command or steps, revision, expected and actual result. If not reproduced, say so and name the evidence used>
- **Ruled out:** <explanation, and the observation that disproved it>
- **Next:** <only if the cause is open: the observation to make, and what each result would mean>
```
