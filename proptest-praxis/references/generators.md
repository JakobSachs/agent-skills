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

Build related values with proptest's `prop_map` or `prop_flat_map`, Hypothesis's `map`, `flatmap` or `@composite`, or fast-check's `map` or `chain` instead of filtering most cases away. When shrinking deletes an operation, later references to what it created must still resolve. Keep generation deterministic. Preserve the initial state, configuration and trace because a strategy change can alter what a seed produces. Use only authorized storage for persistence, or return the reproduction inline.

## Is the harness able to fail?

To detect a latent state error, generate a history that reaches the faulty code, corrupts state and lets an assertion observe the effect. Reading after each step can warm the cache and conceal a bug that requires a cold read. Include histories with late reads.

- **Measure behaviour.** Count successful mutations, overwrites, stale-handle attempts, cache hits after mutation, depth reached, and rejection rate. Look for mostly empty states and no-ops. Use code coverage to find missed branches. More cases won't help a generator that rarely builds the interaction.
- **Calibrate with mutations.** Only in an authorized disposable copy, skip an index update or remove a cache invalidation. If the harness misses it, inspect the generator, activation, propagation and oracle. Discard the mutation whether the test passes, fails or stops early. Check the original version before continuing.
- **Keep the oracle independent.** Write the model from the contract, docs, and existing tests before reading the implementation. A shared helper or copied algorithm lets both sides agree on the same wrong answer.
