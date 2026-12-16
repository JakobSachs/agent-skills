---
name: reviewing-changes
description: "Review a diff, MR, PR, proposed design, contract change or public-facing text. Use three independent reviewers for substantial pre-merge changes. For independent visual critique use ui-council; for a codebase-wide survey use improve-codebase-architecture."
---

# Reviewing changes

Establish what the change must accomplish from the request and existing contracts. Treat the author's design as a proposal. Follow relevant callers, tests and alternative implementations beyond the diff within the authorized scope. Review only: don't edit or post without permission.

## Reviewer prompts

- [Correctness](references/correctness.md): What would break, and would the tests notice?
- [Architecture](references/architecture.md): Who owns each decision, and what must callers know?
- [Deletion](references/deletion.md): What could we avoid building or keeping?

**Assigned reviewer:** Use only your assigned prompt. Return findings and limits to the coordinator. Don't delegate or issue a merge verdict. Stop here.

## Coordinator only

Respect narrower requests. Review a local fix yourself. For public text, check claims and what readers are told to do. Judge code and design changes by consequences: even a one-line permission change can be substantial.

For substantial changes, **spawn three independent subagents in parallel**, one per prompt. For an MR or PR, review the complete change before merge, not each commit. Give each the same goal, scope, base and head revisions or proposal, constraints and access limits. Explicitly assign one reviewer role and link its prompt. Keep their findings independent.

Collect all three reports. Replace a missing reviewer if possible. If delegation is unavailable or prohibited, cover the prompts yourself and label the review solo. Report any gaps and withhold the independent pre-merge verdict until all three reviews are complete.

## Reporting

Verify findings against the artifact. Combine findings with the same cause. Resolve disagreements by checking the disputed behavior or contract, not by voting.

Lead with the most consequential finding. Give its location, concrete failure or maintenance cost, and the smallest correction you can defend. Separate defects from simplifications and open questions. Identify pre-existing problems as such.

If nothing material survives, say so and name what you checked. Recheck fixes where they could change the verdict.
