# Generators and calibration

## Operation sequences

Represent the API as an operation enum and replay the same history against the implementation and an independent model. Include mutations, reads, iteration, bulk operations, clear, and clone or snapshot. Generate the configuration and initial state too. Use the framework's state-machine support (`proptest-state-machine`, Hypothesis `RuleBasedStateMachine`) when transitions depend on state.

- **Small domains make interactions.** Few keys and values produce overwrites, repeated access, and shared dependencies. Mix existing, absent, removed, and fresh identifiers. Make replacement values differ so stale results stay visible. Run larger domains separately for growth and capacity.
- **Handles.** Map logical identities to each side's handles. Reuse earlier results, keep stale handles where the API allows them, and pick operands from the model, so a broken implementation can't choose which cases get tested.
- **Targeted patterns inside random histories:** warm, mutate, query; remove, reinsert; allocate, free, reuse; populate, clear, repopulate; snapshot, mutate a branch, inspect both; fail, continue. The same contents reached by different histories can expose different bugs.
- **Vary the mix.** Change which operations are enabled and their weights between cases: growth-heavy, mutation-heavy, read-heavy, reuse-heavy. Frequent clears stop growth; frequent reads stop lazy state from staying cold.
- **Cross the classes that matter**, for example overwrite × warm cache × shared snapshot × at capacity, and hit values just below, at, and above each threshold.
- **Valid first, then near-valid.** Build valid trees, graphs, and requests to reach deep code, then break one constraint at a time: a dangling reference, a wrong length, a duplicate id, a truncated encoding. Keep unconstrained input tests as well. Don't restrict input to what today's callers send unless the API forbids it.

## Shrinking and reproduction

Build related values with `prop_map`, `prop_flat_map`, or `flatmap` instead of filtering most cases away. When shrinking deletes an operation, later references to what it created must still resolve, not turn into silent no-ops. Keep generation deterministic, with no hidden randomness in the test body. Keep failure persistence on, and save the full reproduction (initial state, configuration, trace), not only the seed: a strategy change changes what a seed produces.

## Is the harness able to fail?

A defect is found only if the history reaches the faulty code, corrupts state, the corruption reaches an observable result, and an assertion checks it. Design for the whole chain. Reads are operations too: checking after every step can warm every cache and hide bugs that need a cold read, so include histories with late reads.

- **Measure behaviour.** Count successful mutations, overwrites, stale-handle attempts, cache hits after mutation, depth reached, and rejection rate. Look for mostly empty states and no-ops. Use code coverage to find missed branches. More cases won't help a generator that rarely builds the interaction.
- **Calibrate with mutations.** Remove a cache invalidation, skip an index update, or mishandle an overwrite, and check the harness fails. If it doesn't, find the missing link (generator, activation, propagation, or oracle), fix the harness, and revert the mutation.
- **Keep the oracle independent.** Write the model from the contract, docs, and existing tests before reading the implementation. A shared helper or copied algorithm lets both sides agree on the same wrong answer.
