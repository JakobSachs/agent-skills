# Can the work establish the promise?

Use these questions while planning and reviewing. For a small change a single example can answer them all. For a handoff, use stable criterion IDs so the plan, tests and review can refer to the same promise.

1. **Outcome.** Which caller observes what? Include the failure case and anything that must stay unchanged. Compare the promises with the user's request to catch missing work.
2. **Responsibility.** Which component can guarantee it? Which task establishes that behavior before consumers rely on it? Trace a real caller when a successful example could conceal the wrong owner.
3. **Replace or patch.** Would the work rewrite most of a function, add another special case to code already full of them, patch callers of a changed contract one at a time with no plan for the rest, or work around code built on assumptions that no longer hold? Then plan the replacement explicitly: what to replace, how each caller moves and which old path disappears. Scattered edits through the wrong structure tend to miss a caller. If the replacement goes beyond the requested change, bring the trade-off to the user before planning it in.
4. **Counterexample.** What plausible implementation would look correct on the easy path? Name a check and the observable result that separates the two implementations.
5. **Feasibility.** Look at the actual test harness. Can it create the precondition, reach the failure and inspect the effect at the right boundary? If a human must judge the result, give the steps, observable difference and limits.
6. **Evidence.** During planning, say what should happen. During implementation review, inspect the assertions and the actual result on the revision in question. Distinguish a missing check, a check that never ran and an observed failure.

## Example

**AC1.** If the eighth database write fails, importing a valid file leaves existing records unchanged and adds none.

The service owns the transaction. An adapter that prevalidates every row could pass a malformed-file test and still commit seven records. In `rollback_on_write_error`, seed an unrelated record, force a storage error after seven successful writes and confirm the fault fired. After the operation returns, a fresh connection must see exactly the original records.

If the fixture wraps the entire test in a transaction, its own cleanup can hide leaked writes. Use the project's isolated database fixture or add a way to observe committed state before cleanup. An assertion about the returned error alone leaves AC1 open.
