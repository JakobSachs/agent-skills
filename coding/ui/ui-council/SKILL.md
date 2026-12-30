---
name: ui-council
description: "Run an independent visual design review from screenshots and source. Compare judgments across six dimensions and verify any requested refinements. Reserve for explicit requests for a UI council or an independent visual review. Not for ordinary UI questions or code review of UI changes."
---

# Running a UI council

Assess what helps or obstructs people doing the main task. The best recommendation may be to keep the design. A review request covers one round. Apply fixes, run more rounds or deploy only when authorized for that action.

## Reviewers

Use independent reviewers when permitted. Prefer different models if available. Separate instances of one model in fresh contexts can form a panel. Say they share a model, and don't present their agreement as independent confirmation. State how many reviewers took part and which models are known. With one reviewer, label the result a single review. If the request requires more, leave the council verdict pending.

If no independent reviewer can participate, prepare the evidence and brief for another session, report your own observations separately and stop with independent review pending. Share only authorized material and obscure sensitive content.

## Run a round

1. **Contract.** Settle the target build or route, audience and tasks, viewport/theme/state matrix, and whether fixing is authorized. Without a matrix, propose a small window, a fullscreen window and a phone. Ask only about what is missing and would change the work.
2. **Evidence.** Use supplied captures or make authorized ones for common journeys, including loading, errors and open menus. Check native-size images for legibility, and look at every capture yourself before dispatch. Record a manifest of the reviewed version, capture paths and hashes, states and dimensions. Keep that snapshot fixed until every reviewer finishes. Record any missing evidence.
3. **Brief.** Give each reviewer the same [brief](references/reviewer-brief.md), evidence and rubric as accessible files or attachments. Include the audience, tasks and fixed requirements. Omit change history, desired verdict, prior scores and pass threshold. If a screenshot reveals the argument for the design, replace it or disclose the exposure.
4. **Collect.** Keep reviewers independent. Accept direct replies or give each reviewer a unique authorized report destination separately from the common brief. If a required report is missing, seek a permitted replacement on the same snapshot or report partial findings and keep the verdict pending.
5. **Synthesize.** Read the reports and check consequential claims against source and images. Keep scores per reviewer rather than averaging. Separate demonstrated defects from risks and taste. Write a design diagnosis before a fix list: what character the UI conveys, what makes it feel generic or disjointed, and which changes would help the main journeys most. If a substantial visual direction is open, agree it with the user before implementing.
6. **Follow-up.** For authorized changes, preserve the prior version, fix shared components where appropriate and recapture affected views. A fresh scored review requires authorization for another round. Report any verification still outstanding.

Weigh findings by visible impact and frequency in everyday use. Don't let pathological edge cases dominate, and don't invent findings to justify another round.

## Gates

For a complete panel, meaning every reviewer the request asks for, the default gate requires each reviewer to give at least 9.0/10 on each of the six axes in [the checklist](references/checklist.md), with no unresolved material inconsistency in typography, spacing, materials, states or responsive rules. If one reviewer satisfies the request, apply the same gate to that review. The user can change the gate. If two consecutive rounds don't raise a failing axis, stop and bring the user the scores, the remaining disagreement and a recommendation.

Accessibility is a separate, evidence-based check. Screenshots and source don't certify keyboard, touch, contrast or screen-reader behavior, so list what was untested. Missing scores, evidence or checks mean not yet accepted.

## Report

Lead with the outcome. Give the six-axis scores in one table with a column per reviewer, labeled with the exact version reviewed. Mark missing scores as missing.

```markdown
**[Accepted, Not accepted or Pending]:** [deciding reason]
[Version], round [n]. [Number received and requested] reviewers: [models, noting any shared model].

| Axis | Reviewer A | Reviewer B |
|---|---|---|
| [one row per checklist axis] | [score] | [score] |
```

Follow it with the design diagnosis, what changed, current screenshots, verification and remaining gaps. Distinguish implemented, verified and deployed.
