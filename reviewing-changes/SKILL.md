---
name: reviewing-changes
description: "Review a diff, MR, PR, proposed design, or public-facing change. Run three independent reviews before merging a substantial change. For a codebase-wide refactoring survey, use improve-codebase-architecture."
---

# Reviewing changes

What must work after this change? What could we avoid building? Establish the goal and constraints from the request and existing contracts before reading the author's rationale. Treat a design as a proposal, not a requirement.

Review only. Don't edit, post, or expand the assignment without permission. Follow relevant callers, tests and alternative implementations outside the diff within the authorized scope. Say what you couldn't inspect if that limits the conclusion.

## Choose the review

If you're assigned one prompt, follow it yourself and return your findings to the coordinator. Don't spawn another panel.

For a local fix, check the behavior at risk yourself. For a public text change, verify claims and what readers are told to do. Respect narrower review requests.

For a substantial change, **spawn three independent subagents in parallel**, one per prompt. For an MR or PR, do this on the complete change before merge, not after every commit. Judge scope by consequences: a small diff that changes a shared contract, data migration or permission check can qualify.

- [Correctness](references/correctness.md): What would break, and would the tests notice?
- [Architecture](references/architecture.md): Who already owns this decision? What do callers have to know?
- [Deletion](references/deletion.md): What's the smallest change that would still meet the goal?

Give each reviewer the same goal, base and head revisions or design proposal, scope, constraints and access limits. Include this skill and only their assigned prompt. Don't share the other reviewers' findings.

Collect all three reports before giving a pre-merge verdict. If delegation is unavailable or prohibited, cover the prompts yourself and disclose that the review wasn't independent. If a reviewer couldn't finish, identify the missing coverage.

## Decide what to report

Verify findings against the artifact. Combine findings with the same cause. When reviewers disagree, check the specific behavior or contract that would settle it. Don't count votes.

Lead with the most consequential finding. Give a location, a concrete failure or maintenance cost, and the smallest correction you can defend. Separate defects from simplifications and unresolved questions. Attribute existing problems to the change only if it introduces or worsens them.

If nothing material survives, say so and name what you checked. Recheck fixes where they could change the verdict. Stop when another pass is unlikely to change the decision.
