---
name: ui-council
description: "Independent multi-reviewer critique of a UI's design, with scored axes and a design-system uniformity check, optionally followed by scoped fixes. Use when the user asks for a UI or design council, an independent visual review, or council-driven refinement of a screen or app. Not for ordinary UI questions or code-only review."
---

# UI council

Have independent reviewers judge a UI from screenshots and source, then use the verdicts to make the design more distinctive and coherent. Optimize the design, not the scores or the defect count. A review request authorizes one round; fixes, further rounds and deployment need their own permission.

## Reviewers

Several different models give the most independent judgments, so use them when the harness offers a choice. If you are unsure what is available, 1-2 generic subagents are fine. Never present copies of one model as distinct opinions, and say how many reviewers and which models took part. Reviewers get read-only access and write only their own report. Share only UI and source the user has approved; blur or replace sensitive content.

## Run a round

1. **Contract.** Settle the target build or route, audience and tasks, viewport/theme/state matrix, and whether fixing is authorized. Without a matrix, propose a small window, a fullscreen window and a phone. Ask only about what is missing and would change the work.
2. **Evidence.** Capture the most-used journeys with the project's own tooling, including transient states such as loading, errors and open menus, not only finished screens. Provide native-size images, because contact sheets show composition but not legibility. Look at them yourself before dispatch. Freeze source and captures with a manifest (paths, hashes, states, dimensions) and leave them untouched until every reviewer finishes.
3. **Brief.** Fill [the reviewer brief](references/reviewer-brief.md) once, and give every reviewer the same packet. Reviewers should be independent, not coached: state audience, tasks and constraints the user actually fixed, and nothing about the intended look, what changed, earlier scores, the pass threshold or why the design should work. Transcript screenshots that contain design arguments also bias reviewers; pick other real content, or disclose the exposure.
4. **Dispatch.** Run reviewers in parallel with separate report paths. They don't read each other's reports. Don't poll; collect reports when they return.
5. **Synthesize.** Read the reports and check consequential claims against source and images. Keep scores per reviewer rather than averaging. Separate demonstrated defects from risks and taste. Write a design diagnosis before a fix list: what character the UI conveys, what makes it feel generic or disjointed, and which changes would help the main journeys most. If a substantial visual direction is open, agree it with the user before implementing.
6. **Fix and re-review, if authorized.** Archive the reviewed version first, fix by shared tokens and components rather than one-off exceptions, recapture every affected view, and score the new frozen version with a fresh round. Don't hide a regression with a weaker test.

Weigh findings by visible impact and frequency in everyday use. Don't let pathological edge cases dominate, and don't invent findings to justify another round.

## Gates

The default gate is every reviewer scoring at least 9.0/10 on each of the six axes in [the checklist](references/checklist.md), with no unresolved material inconsistency in typography, spacing, materials, states or responsive rules. Don't average away a failing cell. With a smaller panel the gate covers whoever reviewed, and the report says so. The user can change the gate.

Accessibility is a separate, evidence-based check. Screenshots and source don't certify keyboard, touch, contrast or screen-reader behavior, so list what was untested. Missing scores, evidence or checks mean not yet accepted.

## Report

Lead with the outcome. Give a compact six-axis table per reviewer labeled with the exact version reviewed, the design diagnosis, what changed, current screenshots, verification, and remaining gaps. Distinguish implemented, verified and deployed.
