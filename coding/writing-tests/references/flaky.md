# Intermittent tests

A flaky test is a defect in the test or product. Find the cause: shared state, ordering, timing, uncontrolled randomness, wall-clock dependence or skipped dependencies. As appropriate, isolate data, wait for a condition or completion signal with a timeout, inject clocks, and seed or bound randomness.

Don't rerun CI merely to get a pass. Repetition can help reproduce a suspected race, but report the failures and condition tested even if a later run passes.
