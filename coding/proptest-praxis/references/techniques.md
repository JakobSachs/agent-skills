# Targets and techniques

Start from what the code is responsible for, then pick the strongest check that fits. Combine checks: each catches a different kind of failure.

**Partial oracles.** Some outputs are cheaper to validate than to compute: path edges, dependency order, preserved fields, index consistency. Keep soundness and completeness apart: every emitted node being reachable doesn't mean every reachable node was emitted.

| Code | Check |
|---|---|
| Collections, indexes, arenas, interning, deduplication | Compare against a Vec, map, or set model. Exercise overwrite, delete, reinsert, collisions, index reuse, duplicates, and empty and singleton states. Check contents, lookups, multiplicity, and agreement between primary and secondary indexes. |
| Caches, incremental summaries, derived metadata | Compare with a full recomputation. Warm the cache, mutate through every API, query again. Include transitive dependencies and changes that keep the size but alter contents. |
| Graphs, traversals, dependency analysis | Compare with a plain traversal or small-instance enumeration. Generate cycles, diamonds, shared descendants, disconnected parts, several roots, redundant edges, and deletion holes. Check paths, order, and payloads under rewrites. |
| Planners, optimisers, AST rewrites | Evaluate the original and the rewritten form with a small interpreter. Enumerate small instances to check feasibility or optimality where promised. Equivalent plans need not look alike. |
| State machines, transactions, staged builders | Model transitions and results. Generate failure schedules with the operations, for example a dependency that fails on call k. Exercise rollback, retry, partial progress, and use after an error; check atomicity only where it is promised. |
| Parsers, printers, serialisers, encoders | Round-trip structured values. Generate malformed, truncated, and boundary-sized input separately to find panics and wrong acceptance. Don't normalise away meaningful differences. |
| Representation boundaries | Empty and singleton input, integer extremes, narrowing, signedness, overflow, sentinels, inclusive and exclusive ranges. Model size arithmetic with wider integers. For text, keep bytes, scalar values, and graphemes apart; generate multibyte and combining sequences. |
| Equality, hashing, ordering, normalisation | Build equal values through different histories. Equal values hash equally, order matches the promise, canonicalisation is stable when repeated. Generate equivalent pairs on purpose; random pairs are rarely equal. |
| Bulk APIs, alternate paths, execution modes | Metamorphic checks: batch against single operations, incremental against rebuild, two APIs that promise the same result. Vary insertion order, chunk boundaries, and settings that shouldn't matter. |
| Clone, snapshot, copy-on-write | Branch from shared state, mutate each branch, check isolation or propagation as promised, including after reads that initialised lazy state. |
| Validators and invariant auditors | Plant one targeted defect in a valid object and check it is caught; check valid objects pass. Test the checker itself when other properties rely on it. |

Use bounded exhaustive enumeration where small domains allow it, next to random generation. Keep checks cheap enough to run a lot, and keep expensive small-instance oracles apart from large stress runs.
