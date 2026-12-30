# Targets and techniques

## Choosing targets

Prefer complex implementations with simple correctness models: an indexed store modelled by a Vec and linear scans, incremental metadata by full recomputation, a planner by a small interpreter or exhaustive search over small instances. Judge by behaviour, not names: derived state, cache invalidation, secondary indexes, reachability, state transitions, aliasing, ordering across module boundaries. Weigh the user's concerns, complexity, suspicious assumptions and how strong a check is feasible.

## Choosing checks

Pick the strongest check that fits the code's responsibility. Combine checks, since each catches different failures.

**Partial oracles.** Some outputs are cheaper to validate than to compute: path edges, dependency order, preserved fields, index consistency. Keep soundness and completeness apart: every emitted node being reachable doesn't mean every reachable node was emitted.

| Code | Check |
|---|---|
| Collections, indexes, arenas, interning, deduplication | Compare with a Vec, map, or set model. Exercise overwrite, delete, reinsert, collisions, index reuse, duplicates, and empty and singleton states. Check contents, lookups, multiplicity, and agreement between primary and secondary indexes. |
| Caches, incremental summaries, derived metadata | Compare with a full recomputation. Warm the cache, mutate through every API, query again. Include transitive dependencies and changes that keep the size but alter contents. |
| Graphs, traversals, dependency analysis | Compare with a plain traversal or small-instance enumeration. Generate cycles, diamonds, shared descendants, disconnected parts, several roots, redundant edges, and deletion holes. Check paths, order, and payloads under rewrites. |
| Planners, optimisers, AST rewrites | Evaluate the original and rewritten forms with a small interpreter. Enumerate small instances to check feasibility or optimality where promised. Equivalent plans need not look alike. |
| State machines, transactions, staged builders | Model transitions and results. Generate failure schedules with the operations, such as a dependency that fails on call k. Exercise rollback, retry, partial progress, and use after an error; check atomicity only where promised. |
| Parsers, printers, serialisers, encoders | Round-trip structured values. Separately generate malformed, truncated, and boundary-sized input to find panics and wrong acceptance. Don't normalise away meaningful differences. |
| Representation boundaries | Empty and singleton input, integer extremes, narrowing, signedness, overflow, sentinels, inclusive and exclusive ranges. Model size arithmetic with wider integers. For text, keep bytes, scalar values, and graphemes apart; generate multibyte and combining sequences. |
| Equality, hashing, ordering, normalisation | Build equal values through different histories. Equal values hash equally, order matches the promise, repeated canonicalisation is stable. Generate equivalent pairs on purpose; random pairs are rarely equal. |
| Bulk APIs, alternate paths, execution modes | Metamorphic checks: batch against single operations, incremental against rebuild, two APIs that promise the same result. Vary insertion order, chunk boundaries, and settings that shouldn't matter. |
| Clone, snapshot, copy-on-write | Branch from shared state, mutate each branch, check isolation or propagation as promised, including after reads that initialised lazy state. |
| Validators and invariant auditors | Check that valid objects pass and that one targeted defect planted in a valid object is caught. Test the checker itself when other properties rely on it. |

Alongside random generation, use bounded exhaustive enumeration where small domains allow it. Keep checks cheap enough to run a lot, and expensive small-instance oracles apart from large stress runs.
