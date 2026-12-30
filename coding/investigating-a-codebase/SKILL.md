---
name: investigating-a-codebase
description: "Find how a feature works or check assumptions before a change. Trace real callers and distinguish accepted decisions from examples that happen to exist. For a bug, failing test or other unexpected behavior, use diagnosing-failures."
---

# Investigating a codebase

- **Lookup.** Confirm the answer, give the path and symbol and stop.
- **Explanation.** Trace one representative request end to end. Name the entry point and the code that decides the result. Stop when the reader could predict a nearby case.
- **Broader question.** Identify the assumption to check, such as a design naming a moved file, a caller bypassing the proposed owner or a feature that already exists.

Trace a real request for the wanted behavior from the caller to the deciding code. If no working path exists, use an intended caller and label assumptions. Follow a failure path or second caller that might invalidate your first impression. Name the entry point, owner, tests and revision. Look outside the proposed edit when another caller depends on the same rule.

Read the nearest project instructions, domain terms, current decisions and relevant earlier plans. Follow supersession links and check deferrals. Separate binding decisions, observations and proposals. Cite a path and symbol or record ID for each claim that affects the design.

- **Existing precedent.** Check that it serves the same contract as the new work, then show what to reuse and why. Name one tempting example to avoid if it conflicts with an accepted decision.
- **No precedent.** Hand the smallest real caller and failure case that could set one to [designing-module-interfaces](../designing-module-interfaces/SKILL.md) for a sketch. Flag this first slice for verification before anyone repeats it.
- **Uncertain behavior.** Find the cheapest observation that distinguishes the options. For a reproducible surprise, use [diagnosing-failures](../diagnosing-failures/SKILL.md). Check dependency or service guarantees against the version in use with the `checking-external-claims` skill.

Before reporting an absence, search by behavior as well as name, including alternate entry points. Give the scope searched and anything inaccessible. A partial search rarely rules out another implementation.

For a design, stop when you can identify the owner, the constraint and a check that would expose a wrong choice. Report the caller trace, applicable rules, precedent to follow or avoid, uncertainty that could change the design and what the sources leave unverified. Cite existing notes.

**Example.** An old CLI computes cancellation fees locally, but ADR-12 gives Billing ownership. Trace the current web caller through Billing. Check the CLI against a changed policy, so copying today's formula would fail. The CLI is a migration risk, not a precedent.
