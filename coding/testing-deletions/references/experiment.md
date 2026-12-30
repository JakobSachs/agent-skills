# Paired experiment

Work in the isolated copy.

1. Run the focused check on the baseline. Confirm the intended case ran with the expected inputs and passed; a green exit with zero cases or an empty fixture doesn't count.
2. Make only the selected change and inspect the diff. Repeat the check with the same inputs, fresh equivalent state and separate build outputs. Verify each run exercised the intended source. If either didn't, fix isolation and rerun both.
3. If the result changes, restore the baseline in the copy and confirm the difference is reproducible. For races, control the event order. For performance claims, compare repeated measurements under similar load.

## Reading the result

A relevant failure shows what the edit protects. A build failure may show only that two edits are coupled. If you doubt that the check would have caught the suspected regression, try a deliberately broken variant as a positive control.

## Overlapping checks

Removing either of two input checks may leave all tests green because the other still rejects invalid input, while removing both lets it through. Test each candidate from the same baseline, then the combined removal separately. Check whether any caller bypasses the remaining check.
