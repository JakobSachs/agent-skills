# Synthesis and report

## Synthesize

Check consequential claims against source and images. Keep scores per reviewer; don't average. Separate demonstrated defects from risks and taste. Before any fix list, write a design diagnosis: the character the UI conveys, what makes it feel generic or disjointed, and which changes would help the main journeys most.

Weigh findings by visible impact and everyday frequency. Don't let pathological edge cases dominate or invent findings to justify another round.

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
