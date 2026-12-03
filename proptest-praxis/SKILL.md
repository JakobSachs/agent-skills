---
name: proptest-praxis
description: "Run a property-testing campaign to find correctness bugs across a codebase: reference models, operation-sequence generators, and failures reduced to regression tests and fixes. For a single test or property: writing-good-tests."
---

# Property-testing campaigns

Find correctness bugs by building property-testing machinery that explores many inputs and operation histories, so the search runs on the CPU rather than in your reasoning. Use the language's framework: proptest in Rust, Hypothesis in Python, fast-check in TypeScript.

## Deliverables

- **A discovery branch** with reference models, generators, operation enums, invariants, and investigative tests. It may be large and repetitive; its correctness matters, its polish doesn't. Keep runnable commands and reproducible failures on it.
- **One focused fix per confirmed bug**, on a fresh branch from the main branch: a deterministic regression test that fails before the fix, and the smallest complete fix. A reviewer must understand it without the discovery suite. Once it is filed, merge the fix into the discovery branch and keep searching past it.
- Keep ambiguous findings apart from contract violations and bring them to the user instead of inventing a specification. Report anything security-relevant privately, through the project's private channel, before anything is published.

## Choosing targets

Prefer complex implementations with simple correctness models: an indexed store modelled by a Vec and linear scans, incremental metadata by full recomputation, a planner by a small interpreter or exhaustive search over small instances. Judge by behaviour, not names: derived state, cache invalidation, secondary indexes, reachability, state transitions, aliasing, ordering across module boundaries. Weigh the user's concerns, the implementation's complexity, suspicious assumptions, and how strong a check is feasible. [Targets and techniques](references/techniques.md) lists checks by kind of code.

## Running the search

1. Get a harness running early and keep it running while you build the next one. Choose between a new target, a stronger oracle, a broader generator, or a longer run by what it is likely to reveal for its cost. Keep breadth across independent mechanisms.
2. Treat a quiet harness as a coverage problem first. Inspect what the generator produces, then break the code on purpose and check that the harness fails. See [generators and calibration](references/generators.md).
3. With subagents available, give each worker one bounded target in its own worktree, with the contract, candidate techniques, and the expected output. Track targets, findings, and leads so workers don't overlap.

## When a property fails

- Reproduce it and find the first divergence. Suspect the oracle and the adapter (handle mapping, normalisation, comparison) as much as the implementation.
- Name the concrete violation: stale data, a lost or duplicated value, a wrong dependency, inconsistent equality, a panic. A data-structure violation is enough; an end-to-end reproduction is not required.
- Generalise the shrunk case: vary values, topology, sharing, ordering, and prior reads one at a time to separate the trigger from incidental structure. Encode the failure family in a generator, and check adjacent operations and similar code for the same mechanism.
- Group findings by root cause, not by trace or panic site; that decides how many fixes to file.
- Reduce it to a readable test with an explicit expected value. A seed, a timeout, or a disagreement with an opaque model is not the deliverable.
- Before filing, run the discovery property and the failure-family generators against the fix, plus the project's required checks.

Adapted from [proptest-praxis](https://github.com/inanna-malick/agent-skills/tree/main/skills/proptest-praxis) by Inanna Malick (its 2026-10-06 version), MIT licence, see [LICENSE](LICENSE).
