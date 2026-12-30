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
- For investigation alone, return the smallest reproducible failures, commands and evidence. Separate ambiguous expectations from confirmed violations and ask the user about the ambiguous ones instead of inventing a specification.
- Keep reports local unless the user authorizes sharing. Even then, security-relevant material goes only through the project's private disclosure channel, not a public tracker.

## Choosing targets

If the user hasn't named a target, or the check for one isn't obvious, read [targets and techniques](references/techniques.md): what makes a good target, and checks by kind of code.

## Running the search

1. Get a harness running early with a small search. Inspect which states the generator reaches before running longer. Stop at the agreed limit and clean up any jobs you started.
2. Treat a quiet harness as a coverage problem first. In a disposable copy, [calibrate the generator](references/generators.md): introduce a known error, check that the property detects it, then discard the mutation on every exit. Verify the clean baseline before continuing. Without a disposable copy, explain the limits of the coverage evidence.

For a campaign with several targets or workers, read [longer campaigns](references/campaigns.md) before starting the second harness or any worker.

## When a property fails

Suspect the reference model, mapping and comparison as much as the implementation. Before reporting or fixing the failure, read [handling failures](references/failures.md): what counts as a violation, isolating the trigger, grouping by root cause and reducing to an example.

## When fixes are requested

When fixes and branch operations are authorized, follow [fixing what the campaign finds](references/fixes.md), which keeps each fix on its own branch, apart from the discovery work.

Filing, publishing or merging upstream requires authorization for the action and destination.

Adapted from [proptest-praxis](https://github.com/inanna-malick/agent-skills/tree/main/skills/proptest-praxis) by Inanna Malick (its 2026-10-06 version), MIT licence, see [LICENSE](LICENSE).
