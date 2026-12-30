---
name: ui-council
description: "Run an independent visual design review from screenshots and source. Compare judgments across six dimensions and verify any requested refinements. Reserve for explicit requests for a UI council or an independent visual review. Not for ordinary UI questions or code review of UI changes."
---

# Running a UI council

Assess what helps or obstructs the main task. Keeping the design may be the best recommendation. A review request covers one round; fixes, further rounds and deployment each need authorization.

## Reviewers

Use independent reviewers when permitted, on different models if available. Separate fresh-context instances of one model can form a panel, but say they share a model and don't present their agreement as independent confirmation. Label one reviewer's result a single review; if the request requires more, leave the council verdict pending.

If no independent reviewer can participate, prepare the evidence and brief for another session, report your own observations separately and stop, marking independent review pending. Share only authorized material and obscure sensitive content.

## Run a round

1. **Contract.** Settle the build or route, audience, tasks, viewport/theme/state matrix, and whether fixing is authorized. Without a matrix, propose a small window, a fullscreen window and a phone. Ask only about gaps that would change the work.
2. **Evidence.** Use supplied captures or make authorized ones for common journeys, including loading, errors and open menus. Look at every capture yourself before dispatch, checking legibility at native size. Record a manifest of the reviewed version, capture paths and hashes, states, dimensions and missing evidence. Keep that snapshot fixed until every reviewer finishes.
3. **Brief.** Give each reviewer the same [brief](references/reviewer-brief.md), evidence and rubric as accessible files or attachments. Include the audience, tasks and fixed requirements. Omit change history, desired verdict, prior scores and pass threshold. If a screenshot reveals the argument for the design, replace it or disclose the exposure.
4. **Collect.** Keep reviewers independent. Accept direct replies or give each a unique authorized report destination, separately from the common brief. If a required report is missing, seek a permitted replacement on the same snapshot or report partial findings and keep the verdict pending.
5. **Synthesize.** Check consequential claims against source and images. Keep scores per reviewer; don't average. Separate demonstrated defects from risks and taste. Before any fix list, write a design diagnosis: the character the UI conveys, what makes it feel generic or disjointed, and which changes would help the main journeys most. If a substantial visual direction is open, agree it with the user before implementing.
6. **Follow-up.** For authorized changes, preserve the prior version, fix shared components where appropriate and recapture affected views. Report outstanding verification. Another scored review is a new round.

Weigh findings by visible impact and everyday frequency. Don't let pathological edge cases dominate or invent findings to justify another round.

## Gates

By default, every reviewer the request asks for must give at least 9.0/10 on each of the six axes in [the checklist](references/checklist.md), with no unresolved material inconsistency in typography, spacing, materials, states or responsive rules. The same gate applies when one reviewer satisfies the request. The user can change it. If two consecutive rounds don't raise a failing axis, stop and bring the user the scores, the remaining disagreement and a recommendation.

Accessibility is a separate, evidence-based check. Screenshots and source don't certify keyboard, touch, contrast or screen-reader behavior, so list what was untested. Missing scores, evidence or checks mean not yet accepted.

## Report

Lead with the outcome. Name the exact version, the number of reviewers and the known models. Mark missing scores as missing.

```markdown
**[Accepted, Not accepted or Pending]:** [deciding reason]
[Version], round [n]. [Number received and requested] reviewers: [models, noting any shared model].

| Axis | Reviewer A | Reviewer B |
|---|---|---|
| [one row per checklist axis] | [score] | [score] |
```

Follow with the design diagnosis, what changed, current screenshots, verification and remaining gaps. Distinguish implemented, verified and deployed.
