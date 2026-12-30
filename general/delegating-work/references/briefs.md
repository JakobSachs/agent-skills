# Briefs and report files

These add to the [rules for every brief](../SKILL.md#give-the-worker-a-bounded-outcome).

## Example implementation brief

> Implement the CSV adapter, starting from `csv-import` at `a13ef20` in your own worktree. You may edit the adapter and its tests, not the service. ADR-17 gives the import service ownership of atomicity. Show which production call passes a whole batch. Seed an unrelated record, fail write 8 and verify that a fresh connection sees exactly the original data. Leave JSON untouched. Return the diff, checks and any conflict with the service contract.

## Brief and report files

Put a brief in a file when it's too long for a comfortable reply, shared by several workers or needed after this exchange. If an assignment changes after dispatch, tell the worker and save a new version instead of editing the file, so you know what each worker was told.

For a long report, name a separate path for each worker. The worker writes the full report there and returns the path, status and main findings. If it can't write files, it returns the full report in its reply.
