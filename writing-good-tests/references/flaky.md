# Intermittent tests

Treat a flaky test as a defect in the test or product. Find the cause: shared state, ordering, timing, uncontrolled randomness, wall-clock dependence, or skipped dependencies. Isolate data, wait for a condition or completion signal with a timeout, inject clocks, and seed or bound randomness as appropriate.

Do not rerun CI merely to obtain a pass. Repetition can help reproduce a suspected race, but report the failures and the condition tested; a later pass does not erase the failure.
