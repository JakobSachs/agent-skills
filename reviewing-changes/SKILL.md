---
name: reviewing-changes
description: "Review a diff, PR, proposed design, or public-facing change. Check correctness, look for duplicate responsibilities, and challenge unnecessary code and tests. For a codebase-wide refactoring survey, use improve-codebase-architecture."
---

# Reviewing changes

What must work after this change? What could we avoid building? Establish the goal and constraints from the request and existing contracts before reading the author's rationale. Treat a design as a proposal, not a requirement.

Review only. Don't edit, post, or expand the assignment without permission. Follow relevant callers, tests and alternative implementations outside the diff within the authorized scope. Say what you couldn't inspect if that limits the conclusion.

## Choose the review

For a local fix, check the behavior at risk. For a public text change, verify claims and what readers are told to do. For a substantial code or design change, use all three prompts unless the user narrowed the review:

- [Correctness](references/correctness.md): What would break, and would the tests notice?
- [Architecture](references/architecture.md): Who already owns this decision? What do callers have to know?
- [Deletion](references/deletion.md): What's the smallest change that would still meet the goal?

Use the prompts yourself or, when independent review is useful and allowed, assign them separately. Give each reviewer this skill, one prompt, the same goal, scope, revision or proposal, constraints and access limits. Don't pass along another reviewer's verdict. A reviewer assigned one prompt sticks to it and doesn't delegate further.

## Decide what to report

Verify findings against the artifact. Combine findings with the same cause. When reviewers disagree, check the specific behavior or contract that would settle it. Don't count votes.

Lead with the most consequential finding. Give a location, a concrete failure or maintenance cost, and the smallest correction you can defend. Separate defects from simplifications and unresolved questions. Attribute existing problems to the change only if it introduces or worsens them.

If nothing material survives, say so and name what you checked. Recheck fixes where they could change the verdict. Stop when another pass is unlikely to change the decision.
