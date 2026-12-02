---
name: reviewing-changes
description: "Use for an authorized review of a code diff, design, or public-facing change at a meaningful risk or decision boundary."
---

# Reviewing changes

Review the artifact against its goal and consequences, not a fixed number of rounds. Choose checks proportionate to risk: correctness and tests for behavior, contracts for interfaces, operational safety for rollout, and clarity for public text. A design review should challenge assumptions and consequential choices; a small local change may need only a focused check.

For each suspected issue, verify it in the artifact or relevant code. Report only actionable findings with location, failure scenario, and severity. Separate confirmed defects from uncertainty or suggestions. Do not edit, post, open an MR, or broaden the review unless authorized.

A clean review means no confirmed material finding remains in the reviewed scope; state what was checked and any limits. Re-review changed areas when a fix or decision could affect the result. No mandated rounds: stop when further review is unlikely to change the decision, or report unresolved material findings.
