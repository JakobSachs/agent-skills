---
name: writing-tests
description: "Write or review tests and properties, check acceptance coverage and identify redundant tests. Choose inputs and assertions that expose a plausible mistake."
---

# Writing tests

For review alone, report findings and leave fixes to the implementer. Start with a bug the test should catch. Choose an input where the bug would change the result, then assert the expected outcome through the public interface.

- For a bug, add a named regression that fails on the old behavior and passes with the fix.
- At a [producer-consumer boundary](references/fixtures.md), test with real producer output when practical. Use an independent oracle where both sides could share a bug. Keep fakes faithful to the contract.
- Use [properties](references/properties.md) for invariants across many inputs and focused examples for specific behavior. Generate valid and invalid inputs according to what the property checks. Include known edge cases.
- Assert the outcome that matters, including what stays unchanged on failure. For example, after a repeated import, read the stored records and assert there's one record with the expected values. Counting calls to a mock won't catch a duplicate write inside the storage layer.
- Isolate test data and wait for conditions with a timeout. Investigate [intermittent failures](references/flaky.md). A successful rerun alone leaves their cause open.

## Coverage review

For a coverage review, compare the [promised outcomes](../planning-changes/references/acceptance.md) and any test map with the actual assertions and run results at the reviewed revision. Inspect the failure path and distinguish a missing requirement, a missing test and an unrun check. If a fixture bypasses production wiring, report which guarantee remains unverified.

Report which criterion the evidence supports, disproves or leaves open. For more than two or three criteria, use a table with the gaps first:

| Criterion | Evidence at [revision] | Verdict | Gap |
|---|---|---|---|
| AC1: a failed import changes nothing | `rollback_on_write_error` ran and passed, but its fixture rolls back every test | Open | Test bypasses the production commit |

Before recommending [removal of duplicate tests](../reviewing-changes/references/deletion.md), identify the distinct failure each test catches. For a bounded search or generator calibration, see [proptest-praxis](../proptest-praxis/SKILL.md).
