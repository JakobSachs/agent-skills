---
name: reviewing-changes
description: Use to review a proposed design, plan, phase, diff, PR, MR or public text.
---

# Review a change

Start with the requested outcome, exclusions, accepted decisions and existing contracts. Respect later decisions the owner approved. Treat the author's design as a proposal. If the request is missing, state what you cannot verify. Review only. Do not edit or post without permission.

## Pick the assignment

| Assignment | Question to answer |
|---|---|
| Design | Can a real caller handle success and failure within the agreed boundaries? For a conformance-only brief use [checking-architecture](../checking-architecture/SKILL.md). |
| Plan | Could someone implement every task and still miss the goal? Trace each criterion to its owner, prerequisite, task and distinguishing check. Flag an unapproved deferral. |
| Phase | Does the real path fulfill the brief? Trace a caller past the diff and inspect any tests, fallback or old implementation that could hide a shortcut. |
| Integrated change | Does the complete change deliver the original outcome? Inspect affected callers, tests and alternatives across the full diff, including earlier phases. |
| Public text | Can readers act on the instructions? Check each consequential claim against its source. |

**Assigned reviewer.** Answer only the assigned question or specialist prompt. Apply [conformance checks](../checking-architecture/SKILL.md) to affected decisions in focused plan and phase reviews. Return findings and evidence limits to the coordinator. Do not delegate or issue a merge verdict. Stop here.

## Coordinator

Respect narrower requests. Review a low-risk local fix yourself. During [coordinated work](../workflow/SKILL.md), assign one fresh reviewer per design, plan or intermediate phase. For a small feature, one independent reviewer can cover the integrated change. Combine the last phase and integrated review when they cover the same revision.

For substantial integrated changes or a substantial standalone review, use three independent reviewers. Run them in parallel if available, or in separate fresh sessions. Judge substance by consequences. Treat changes to authorization or data integrity as substantial even when the diff is one line. Review the complete MR or PR before merge.

- [Correctness](references/correctness.md) checks reachable failures and whether tests detect them.
- [Architecture](references/architecture.md) checks decision conformance, ownership and what callers must know.
- [Deletion](references/deletion.md) checks which code could disappear and what must survive.

Give each reviewer the original request, current decisions, plan if present, exact scope, same base and head or proposal version, and access limits. Assign one prompt each. Keep their findings independent. Replace a missing reviewer if possible. If any required report is missing, identify the gap, prepare a [handoff](../workflow/references/handoff.md) and withhold the verdict. A self-check does not replace an independent reviewer.

## Resolve findings

Verify findings against the artifact. Combine reports with the same cause. Settle disagreements by checking the disputed behavior or contract. Lead with the most consequential finding. Cite the file or task, violated obligation, concrete failure or maintenance cost and smallest defensible correction. Separate pre-existing issues, suggestions and open questions.

If nothing material survives, say what you checked and what remains uncertain. Recheck corrections where they can change the verdict. During coordinated work, return the finding and affected step to the [workflow coordinator](../workflow/references/routes.md). Leave retries and scope changes to that coordinator.
