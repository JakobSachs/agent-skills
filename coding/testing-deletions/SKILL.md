---
name: testing-deletions
description: "Check whether a specific edit or code path is necessary when inspection is inconclusive. Compare the same behavior with and without the candidate in isolation. Not for routine reviews, deleting redundant tests or automatic pruning."
---

# Testing deletions

Ask **what would break if we left this out?** Pick a candidate where the answer could change a decision. If a caller or contract already settles it, skip the experiment.

## Choose the comparison

- **Does this edit matter?** Start with the complete patch. Restore only the candidate edit to its pre-change state, which can mean putting deleted lines back. Keep the rest, including the regression tests.
- **Do we still need this code?** Start with the current implementation. Remove one coherent behavior or bypass a wrapper with a direct call. If that needs a replacement algorithm, you're comparing designs, not isolating a deletion.

Name the exact change, the behavior it might protect and an example that should expose its absence. Check indirect obligations such as old file formats, permissions, timing and public callers. If you can't observe the difference, propose a better check rather than run an unrelated suite.

## Run a paired experiment

If the user asked for this experiment, temporary edits and checks in a disposable copy are in scope. Otherwise propose the comparison and stop. Record the base revision and the diff under review, including uncommitted changes, and reproduce that state in the copy. Leave the reviewed checkout untouched. If you can't isolate the code or its effects, stop and say why.

Before the first run, read [the paired procedure](references/experiment.md): validating the baseline, keeping the two runs comparable, and what a failure or pass proves. If the baseline is missing, failing or unstable, report it and stop before editing.

A pass means only that the check didn't distinguish the versions. Before recommending deletion, explain why the check would have caught the suspected regression.

Report the candidate, versions, check, observed difference and remaining uncertainty. Recommend keeping, removing or investigating further. On every exit, clean up only the temporary resources you created.
