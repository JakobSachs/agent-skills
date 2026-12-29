---
name: writing-good-tests
description: Use to design or review tests, choose assertions or check acceptance coverage.
---

# Writing good tests

Start with a bug the test should catch. Choose an input where the bug would change the result, then assert the expected outcome through the public interface.

- For a bug, add a named regression that fails on the old behavior and passes with the fix.
- At a producer-consumer boundary, test with real producer output when practical. Use an independent oracle where both sides could share a bug. Use fakes to control failures or replace costly dependencies; keep them faithful to the contract.
- Use properties for invariants across many inputs and focused examples for specific behavior. Generate valid and invalid inputs according to what the property checks. Include known edge cases.
- Assert the outcome that matters, including what stays unchanged on failure. For example, after a repeated import, read the stored records and assert there's one record with the expected values. Counting calls to a mock won't catch a duplicate write inside the storage layer.
- Isolate test data and wait for conditions with a timeout instead of using fixed sleeps. Treat intermittent failures as defects; investigate and fix their cause rather than retrying for a green result.

## Coverage review

When assigned the final coverage check, compare the original criteria and [test map](../planning-changes/references/implementation-plan.md) with the actual assertions and run results at the reviewed revision. Inspect the failure path and distinguish a missing requirement, a missing test and an unrun check. If a fixture bypasses production wiring, report which guarantee remains unverified.

Return the criterion, evidence or counterexample and status to the [coordinator](../workflow/references/routes.md). Leave fixes to the implementer. For an explicitly requested campaign across many operation sequences, use [proptest-praxis](../proptest-praxis/SKILL.md).

## References

Read a reference only when needed.

- [Fixtures and boundaries](references/fixtures.md)
- [Properties](references/properties.md)
- [Flaky tests](references/flaky.md)
