---
name: researching-changes
description: Use before design to trace ownership, callers, precedents and project decisions.
---

# Research a proposed change

Start with the behavior the user wants. Trace one real request from the caller to the code that decides the result. If the project has no working path yet, use an intended caller and label the assumptions. Follow a failure path or a second caller that might invalidate your first impression. Name the entry point, owner, tests and revision. Look outside the proposed edit when another caller depends on the same rule.

Read the nearest project instructions, domain terms, current decisions and relevant earlier plans. Include the project’s `.ed3d` design and implementation guidance when present. Follow supersession links. Check which work was deferred. Separate binding decisions, observations and proposals. Cite a path and symbol or a record ID for each claim that affects the design.

- **Existing precedent.** Show what to reuse and why. Name one tempting example to avoid if it conflicts with an accepted decision. Check whether it serves a different contract.
- **No precedent.** Identify the smallest real caller and failure case that could set one. Hand the example to [codebase-design](../codebase-design/SKILL.md) for a sketch. Flag this first slice for verification before anyone repeats it.
- **Uncertain behavior.** Find the cheapest observation that would distinguish the options. Use [investigating](../investigating/SKILL.md) for a reproducible surprise. Compare external implementations only when the comparison can settle a live question or the user requests it.

Return a short note with the caller trace, applicable rules, precedent to follow or avoid, and any uncertainty that could change the design. Reuse the design or plan for this note. State what you could not verify. Stop when you can identify the owner, the constraint and a check that would expose a wrong choice. Leave unrelated refactoring ideas out.

**Example.** An old CLI computes cancellation fees locally. ADR-12 gives Billing ownership. Trace the current web caller through Billing. Check the CLI's output against a changed policy so copying today's formula would fail. The old CLI explains a migration risk. It does not settle the design.
