---
name: writing-tests
description: "Write or review tests and properties, check acceptance coverage and identify redundant tests. Choose inputs and assertions that expose a plausible mistake."
---

# Writing tests

For review alone, report findings and leave fixes to the implementer. Start with a bug the test should catch, pick an input where it changes the result, and assert the expected outcome through the public interface.

- For a bug, add a named regression that fails on the old behavior and passes with the fix.
- At a [producer-consumer boundary](references/fixtures.md), use real producer output when practical, and an independent oracle where both sides could share a bug. Keep fakes faithful to the contract.
- Use [properties](references/properties.md) for invariants across many inputs and focused examples for specific behavior. Generate valid and invalid inputs as the property requires. Include known edge cases.
- Assert the outcome that matters, including what stays unchanged on failure. After a repeated import, read storage and assert one record with the expected values; counting mock calls misses a duplicate write inside the storage layer.
- Isolate test data and wait for conditions with a timeout. Investigate [intermittent failures](references/flaky.md); a passing rerun leaves the cause open.

## Coverage review

Compare the promised outcomes (`references/acceptance.md` in the `planning-changes` skill) and any test map with the actual assertions and run results at the reviewed revision. Inspect the failure path. Distinguish a missing requirement, a missing test and an unrun check. Fixture bypasses production wiring → report which guarantee remains unverified.

Report which criteria the evidence supports, disproves or leaves open. Before recommending [removal of duplicate tests](../reviewing-changes/references/deletion.md), identify the distinct failure each catches. For a bounded search, generator calibration or a bug-hunting campaign, see [proptest-praxis](../proptest-praxis/SKILL.md).
