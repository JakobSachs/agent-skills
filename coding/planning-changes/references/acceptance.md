# Can the work establish the promise?

Ask these when planning and reviewing. For a small change, one example can answer them all. For a handoff, use stable criterion IDs across plan, tests and review.

1. **Outcome.** Which caller observes what, including on failure, and what must stay unchanged? Compare with the user's request to catch missing work.
2. **Responsibility.** Which component can guarantee it, and which task establishes that before consumers rely on it? Trace a real caller when a successful example could conceal the wrong owner.
3. **Replace or patch.** Plan an explicit replacement if the work would rewrite most of a function, add a special case to code already full of them, patch callers of a changed contract one at a time with no plan for the rest, or work around code whose assumptions no longer hold. Scattered edits tend to miss a caller. State what to replace, how each caller moves and which old path disappears. If this exceeds the requested change, bring the trade-off to the user before planning it in.
4. **Counterexample.** What plausible wrong implementation passes the easy path? Name a check and observable result that expose it.
5. **Feasibility.** Can the actual test harness create the precondition, reach the failure and inspect the effect at the right boundary? For human judgment, give the steps, observable difference and limits.
6. **Evidence.** When planning, state the expected result. When reviewing an implementation, inspect the assertions and actual result at that revision. Distinguish a missing check, an unrun check and an observed failure.

## Example

**AC1.** If the eighth database write fails, importing a valid file leaves existing records unchanged and adds none.

The service owns the transaction. An adapter that prevalidates every row could pass a malformed-file test and still commit seven records. In `rollback_on_write_error`, seed an unrelated record, force a storage error after seven successful writes and confirm the fault fired. Afterwards, a fresh connection must see exactly the original records. Asserting only the returned error leaves AC1 open.

A fixture that wraps the test in a transaction can hide leaked writes during cleanup. Use the project's isolated database fixture or add a way to observe committed state before cleanup.
