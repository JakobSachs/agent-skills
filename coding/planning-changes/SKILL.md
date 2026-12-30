---
name: planning-changes
description: "Design a change across components, prepare an implementation plan or plan a phased rollout and rollback. For design alone, stop before scheduling tasks."
---

# Designing and planning changes

Start with the requested deliverable. A design explains how the system should work. A plan tells an implementer how to get there and verify it. Return the result in the reply or at an authorized destination, and otherwise leave the checkout unchanged.

## Settle the approach

Recover the original outcome, exclusions, decisions and earlier deferrals. Check the [actual callers](../investigating-a-codebase/SKILL.md), paths, signatures and dependencies that could invalidate the approach. For a changed boundary, show [one realistic call](../designing-module-interfaces/SKILL.md) and its failure case. Link existing decisions instead of making them again. Bring [consequential choices](../designing-module-interfaces/references/decisions.md) to the user before building on them.

For design alone, return the responsibilities, interactions, failure behavior, trade-offs and unresolved choices. Stop there. For example, an offline sync design should explain how client and server resolve concurrent edits. The rollout schedule belongs in an implementation plan.

## Choose a useful unit of work

A local edit can take a sentence and a check. Split phases when one result establishes a contract the next relies on, when work crosses sessions, or when rollout and recovery require distinct steps. Use the project's format or the [phase template](references/implementation-plan.md).

Schedule one real caller first. State which check must pass before other consumers migrate. Account for existing data, in-flight work, fallback paths and recovery when relevant. Flag any earlier promise that was narrowed or deferred.

## Check the plan before relying on it

Apply the [same questions a reviewer will ask](references/acceptance.md). Check that the project can actually observe the promised result. If it can't, include the smallest missing test support or describe the remaining gap and its consequence. Get a decision when the remedy changes scope or leaves a required guarantee unresolved.

Seek an independent [review](../reviewing-changes/SKILL.md) before an expensive commitment, such as a migration with no easy rollback. Correct an invalid design before rearranging tasks around it. A plan alone doesn't grant authority to implement.
