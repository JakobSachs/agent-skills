---
name: testing-deletions
description: "Check whether a specific edit or code path is necessary when inspection is inconclusive. Compare the same behavior with and without the candidate in isolation. Not for routine reviews, deleting redundant tests or automatic pruning."
---

# Testing deletions

Ask one question: **what would break if we left this out?** Pick a candidate where the answer could change a decision. If a caller or contract already settles it, skip the experiment.

## Choose the comparison

- **Does this edit matter?** Start with the complete patch. Restore just the candidate edit to its pre-change state. That can mean putting deleted lines back. Keep the rest of the patch, including the regression tests.
- **Do we still need this code?** Start with the current implementation. Remove one coherent behavior or bypass a wrapper with a direct call. If you also need a replacement algorithm, you're comparing designs, not isolating a deletion.

Name the exact change, the behavior it might protect and an example that should expose its absence. Check indirect obligations such as old file formats, permissions, timing and public callers. If you can't observe the relevant difference, propose a better check instead of running an unrelated suite.

## Run a paired experiment

When the user asked for this experiment, temporary edits and checks in a disposable copy are in scope. Otherwise propose the comparison and stop. Record the base revision and the diff under review, including uncommitted changes. Reproduce that state in a disposable copy. Leave the reviewed checkout untouched. If you can't isolate the code or its effects, stop and say why.

1. Run the focused check on the baseline, either the complete patch or the current implementation. Confirm the intended case actually ran with the expected inputs and passed. A green exit with zero cases or an empty fixture doesn't count. If the baseline is missing, failing or unstable, report it and stop before editing.
2. Undo only the selected edit, which can restore deleted lines, or remove only the selected behavior. Inspect the diff. Repeat the check with the same inputs, fresh equivalent state and separate build outputs. Verify each run exercised the intended source. If either loaded the wrong version, fix isolation and rerun both.
3. If the result changes, restore the baseline in the disposable copy and confirm the difference is reproducible. For races, control the event order. For performance claims, compare repeated measurements under similar load.

A relevant failure shows what the edit protects. A build failure may show only that two edits are coupled. A passing check means it didn't distinguish the versions. Before recommending deletion, explain why the check would have caught the suspected regression. If doubtful, try a deliberately broken variant as a positive control.

For example, removing either of two input checks may leave all tests green because the other still rejects invalid input. Removing both may let it through. Test each candidate from the same baseline, then test the combined removal separately. Check whether any caller bypasses the remaining check.

Report the candidate, versions, check, observed difference and remaining uncertainty. Recommend keeping, removing or investigating further.

```markdown
**[Keep, Remove or Investigate]** [candidate]: [what it protects, why the check would have caught a loss, or why the experiment stopped]
- Check: `[command]` on [base revision and diff], [inputs]
- With it: [result, cases run]
- Without it: [result, cases run, or not run and why]
- Uncertain: [callers, formats or timing the check can't see]
```

On every exit, clean up only the temporary resources you created.
