---
name: planning-changes
description: "Design a change across components, prepare an implementation plan or plan a phased rollout and rollback. For design alone, stop before scheduling tasks."
---

# Designing and planning changes

A design explains how the system should work; a plan, how to get there and verify it. Return the requested one in the reply or at an authorized destination. Otherwise leave the checkout unchanged: a plan doesn't authorize implementation.

## Settle the approach

Recover the original outcome, exclusions, decisions and deferrals. Check the [actual callers](../investigating-a-codebase/SKILL.md), paths, signatures and dependencies that could invalidate the approach. For a changed boundary, show [one realistic call](../designing-module-interfaces/SKILL.md) and its failure case. Link existing decisions instead of remaking them. Bring [consequential choices](../designing-module-interfaces/references/decisions.md) to the user before building on them.

For design alone, return responsibilities, interactions, failure behavior, trade-offs and unresolved choices, then stop. An offline sync design covers resolving concurrent client and server edits, not the rollout schedule.

## Choose a useful unit of work

A local edit can take a sentence and a check. Split phases when one result establishes a contract the next relies on, work crosses sessions, or rollout and recovery need distinct steps. Use the project's format or the [phase template](references/implementation-plan.md).

Schedule one real caller first, with the check that must pass before others migrate. Account for relevant existing data, in-flight work, fallback paths and recovery. Flag any earlier promise narrowed or deferred.

## Check the plan before relying on it

Apply the [reviewer's questions](references/acceptance.md). If the project can't observe the promised result, include the smallest missing test support or describe the gap and its consequence. Get a decision when the remedy changes scope or leaves a required guarantee unresolved.

Seek independent [review](../reviewing-changes/SKILL.md) before an expensive commitment, such as a migration with no easy rollback. Correct an invalid design before rearranging tasks around it.
