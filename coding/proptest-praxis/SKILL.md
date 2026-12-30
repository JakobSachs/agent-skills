---
name: proptest-praxis
description: "Hunt for correctness bugs with a property-testing campaign: reference models, operation-sequence generators and failures reduced to regression tests. Also run a bounded search, check generator sensitivity or minimize a failure. For a single test or property, use writing-tests."
---

# Running property-testing campaigns

Build machinery that explores many inputs and operation histories, so the CPU does the searching rather than your reasoning. Use the project's framework, such as proptest (Rust), Hypothesis (Python) or fast-check (TypeScript).

## Scope and limits

- Use the requested revision, scope and stopping condition. Given only a target, choose a bounded first run and report its limits.
- Without execution access, return the proposed checks and say which results are unknown.
- A campaign request covers writing models, generators and harness code. Keep them in a disposable copy or scratch location on the requested revision unless edits to the checkout are authorized, and say where they are.
- If asked only to run existing checks, run just those, report the results and stop.
- Respect write limits on test artifacts, including automatically saved examples. If the runner can't honor them, say so and don't run it until the user decides.
- For investigation alone, return the smallest reproducible failures, commands and evidence. Separate ambiguous expectations from confirmed violations and ask the user about them instead of inventing a specification.
- Keep reports local unless the user authorizes sharing. Even then, security-relevant material goes only through the project's private disclosure channel, not a public tracker.

## Choosing targets

Prefer complex implementations with simple correctness models: an indexed store modelled by a Vec and linear scans, incremental metadata by full recomputation, a planner by a small interpreter or exhaustive search over small instances. Judge by behaviour, not names: derived state, cache invalidation, secondary indexes, reachability, state transitions, aliasing, ordering across module boundaries. Weigh the user's concerns, complexity, suspicious assumptions and how strong a check is feasible. [Targets and techniques](references/techniques.md) lists checks by kind of code.

## Running the search

1. Get a harness running early with a small search. Inspect which states the generator reaches before running longer. Stop at the agreed limit and clean up any jobs you started.
2. Treat a quiet harness as a coverage problem first. In a disposable copy, [calibrate the generator](references/generators.md): introduce a known error, check that the property detects it, then discard the mutation on every exit. Verify the clean baseline before continuing. Without a disposable copy, explain the limits of the coverage evidence.
3. In a longer campaign, keep one harness running while you build the next. Choose a new target, stronger oracle, broader generator or longer run by likely yield for its cost. Keep breadth across independent mechanisms.
4. Work directly or, when permitted and useful, give independent workers distinct targets and isolated copies of the requested revision. Track targets, findings and leads so they don't overlap.

## When a property fails

- Within the remaining scope and budget, reproduce the failure and find the first divergence. Suspect the reference model, mapping and comparison as much as the implementation.
- Name the concrete violation: stale data, a lost or duplicated value, a wrong dependency, inconsistent equality, a panic. A data-structure violation is enough without an end-to-end reproduction.
- When further investigation is in scope, vary values, topology, sharing, ordering and prior reads one at a time to isolate the trigger. Check adjacent operations and similar code for the same mechanism. Encode the failure family in a generator only if edits are authorized; if read-only, give the example and proposed generator in the reply.
- Group findings by root cause, not by trace or panic site; that decides how many fixes to file. Reduce each to a readable example with an explicit expected result, since a seed can stop reproducing after the generator changes.

## When fixes are requested

When branch operations are authorized, keep the models, generators and investigative tests on a discovery branch, where correctness matters more than polish. For each confirmed bug:

1. Put the fix on a fresh branch from the requested revision, small enough to understand without the discovery suite, with a deterministic regression test that fails before the fix.
2. Run it alongside the discovery property, related generators and required project checks.
3. Merge the fix into the discovery branch locally and keep searching past it.

Filing, publishing or merging upstream requires authorization for the action and destination.

Adapted from [proptest-praxis](https://github.com/inanna-malick/agent-skills/tree/main/skills/proptest-praxis) by Inanna Malick (its 2026-10-06 version), MIT licence, see [LICENSE](LICENSE).
