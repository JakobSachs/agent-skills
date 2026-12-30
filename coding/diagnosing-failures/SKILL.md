---
name: diagnosing-failures
description: "Investigate a bug, failing test or unexpected behavior whose cause is unknown, or retry a failed or interrupted operation. Check whether it already succeeded and whether replay is safe. For a fix, continue with workflow."
---

# Diagnosing failures

## Interrupted operation

Check whether it took effect before reproducing or retrying: a timeout can follow a successful commit.

- Already succeeded → report it; don't repeat it.
- Retry requested → carry it out once you've established it's safe.
- Outcome unknown ∧ replay could duplicate an effect → say what evidence would settle it.

**Duplicate records:** follow the idempotency key from caller to storage (not a tracing ID, which can change per attempt). Same key on both attempts → find where duplicate protection failed. Different keys → find why the retry got a new one.

## Find the cause

1. Reproduce the failure safely, or use existing evidence.
2. Compare with a working path to locate the first divergence from expected behavior.
3. Test one falsifiable hypothesis at a time and discard disproven causes. Your model of the system proves wrong → return to the symptom for new evidence; don't stack fixes. Repairs count toward workflow's [stopping rule](../workflow/SKILL.md#finish-the-work).

Unless the user asked for changes, keep reproductions and instrumentation in a disposable copy or scratch location, or remove them before reporting, and give the reproduction in the reply.

- Read relevant design records and local code first. Search history, remote refs, running systems or external sources only to resolve a live uncertainty.
- State what you checked; separate observation from inference. A local checkout ≠ the remote default branch: identify the ref before claiming what's on it.
- Same conditions, both pass and fail → intermittent tests (`references/flaky.md` in the `writing-tests` skill). Passing rerun ≠ settled cause.
- Access restrictions apply to read-only inspection too. Keep secrets and restricted customer content out of the report.

## Report

Stop at diagnosis unless asked for more; for a fix, continue with [workflow](../workflow/SKILL.md). Use these labels, dropping empty ones. A sentence or two suffices (a typo, a retry that had already succeeded) → skip the labels.

```md
- **Cause:** <the first divergence, where it happens and how it produces the symptom. If unproven, "Open", then what the evidence supports so far>
- **Reproduction:** <smallest command or steps, revision, expected and actual result. If not reproduced, say so and name the evidence used>
- **Ruled out:** <explanation, and the observation that disproved it>
- **Next:** <only if the cause is open: the observation to make, and what each result would mean>
```
