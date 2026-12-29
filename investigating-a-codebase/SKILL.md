---
name: investigating-a-codebase
description: "Find how a feature works or check assumptions before a change. Trace real callers and distinguish accepted decisions from examples that happen to exist. For a bug, failing test or other unexpected behavior, use diagnosing-failures."
---

# Investigating a codebase

For a lookup, confirm the answer, give the path and symbol and stop. To explain how something works, trace one representative request end to end, name the entry point and the code that decides the result, and stop when the reader could predict a nearby case. For broader questions, identify the assumption to check. A design may name a file that has moved, a caller that bypasses the proposed owner or a feature that already exists.

Start with the behavior the user wants. Trace one real request from the caller to the code that decides the result. If the project has no working path yet, use an intended caller and label the assumptions. Follow a failure path or a second caller that might invalidate your first impression. Name the entry point, owner, tests and revision. Look outside the proposed edit when another caller depends on the same rule.

Read the nearest project instructions, domain terms, current decisions and relevant earlier plans. Follow supersession links and check deferrals. Separate binding decisions, observations and proposals. Cite a path and symbol or a record ID for each claim that affects the design.

- **Existing precedent.** Show what to reuse and why. Name one tempting example to avoid if it conflicts with an accepted decision. Before recommending a precedent, check that it serves the same contract as the new work.
- **No precedent.** Identify the smallest real caller and failure case that could set one. Hand the example to [designing-module-interfaces](../designing-module-interfaces/SKILL.md) for a sketch. Flag this first slice for verification before anyone repeats it.
- **Uncertain behavior.** Find the cheapest observation that would distinguish the options. Use [diagnosing-failures](../diagnosing-failures/SKILL.md) for a reproducible surprise. For a dependency or service guarantee, [check the external claim](../checking-external-claims/SKILL.md) against the version in use.

Before reporting an absence, search by behavior as well as by name, including alternate entry points. Identify the scope searched and anything inaccessible. A partial search can establish where you looked. It rarely rules out another implementation.

For a design, stop when you can identify the owner, the constraint and a check that would expose a wrong choice. Report the caller trace, applicable rules, precedent to follow or avoid, and any uncertainty that could change the design. Cite existing notes when available. State what the supplied sources leave unverified.

**Example.** An old CLI computes cancellation fees locally. ADR-12 gives Billing ownership. Trace the current web caller through Billing. Check the CLI's output against a changed policy so copying today's formula would fail. The old CLI explains a migration risk. It does not settle the design.
