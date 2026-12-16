---
name: testing-deletions
description: "Check whether a specific edit or existing code path is necessary by comparing behavior with and without it. Use for a targeted removal experiment when inspection alone is inconclusive, not for routine reviews, test deletion, or automatic pruning."
---

# Testing deletions

Ask one question: **what would break if we left this out?** Pick a candidate where the answer could change a decision. If a caller or contract already settles it, skip the experiment.

## Choose the comparison

- **Does this edit matter?** Start with the complete patch. Restore just the candidate edit to its pre-change state. That can mean putting deleted lines back. Keep the rest of the patch, including the regression tests.
- **Do we still need this code?** Start with the current implementation. Remove one coherent behavior or bypass a wrapper with a direct call. If you also need a replacement algorithm, you're comparing designs, not isolating a deletion.

Name the exact change, the behavior it might protect and an example that should expose its absence. Check indirect obligations such as old file formats, permissions, timing and public callers. If you can't observe the relevant difference, propose a better check instead of running an unrelated suite.

## Run a paired experiment

Only experiment when authorized to make temporary edits and run checks. A read-only reviewer should hand the coordinator the candidate and proposed check. Never modify the reviewed checkout. Use an isolated disposable copy of the exact reviewed state, including relevant uncommitted changes. If you can't reproduce or isolate it, stop and say why.

1. Run the focused check on the unchanged version. Confirm the intended case ran and passed. If you need a new probe, use it unchanged on both versions.
2. Make only the proposed removal. Inspect the resulting diff. Run the same check with the same inputs and fresh equivalent state. Verify the build used the modified source. Don't share mutable build outputs between versions.
3. If the result changes, restore the baseline in the disposable copy and confirm the difference is reproducible. For races, control the event order. For performance claims, compare repeated measurements under similar load.

A relevant failure shows what the edit protects. A build failure may show only that two edits are coupled. A passing check means it didn't distinguish the versions. Before recommending deletion, explain why the check would have caught the suspected regression. If doubtful, try a deliberately broken variant as a positive control.

For example, removing either of two input checks may leave all tests green because the other still rejects invalid input. Removing both may let it through. Test each candidate from the same baseline, then test the combined removal separately. Check whether any caller bypasses the remaining check.

Report the candidate, versions, check, observed difference and remaining uncertainty. Recommend keeping, removing or investigating further. Clean up only the temporary resources you created. Applying a deletion to the actual change requires separate authorization.

This borrows the one-edit-at-a-time comparison from [Delta Residue Attribution](https://arxiv.org/abs/2611.34875). It skips trajectory replay and attribution to individual agent steps.
