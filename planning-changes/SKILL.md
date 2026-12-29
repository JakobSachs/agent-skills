---
name: planning-changes
description: Use when asked for a design or implementation plan, or when work needs a phased handoff.
---

# Plan a change

Start with the requested outcome, exclusions and agreed stopping point. Read the current design and what earlier plans deferred. Check whether a dependency is scheduled for replacement. Reuse [research](../researching-changes/SKILL.md) when it still matches the checkout. Verify real paths, signatures and callers before naming them in a task.

## Settle the approach

State the observation that would prove the change works. For a changed boundary, [sketch a real caller](../codebase-design/SKILL.md) and its failure case. Name the owner, applicable decisions, precedent to follow and tempting shortcut to avoid. If the agreed design already covers these, link it and carry the relevant constraints forward.

Apply the [decision rule](../codebase-design/references/decisions.md) for material choices. Identify proposals, decisions made under delegated authority and explicit owner approvals accurately. Reopen a conflicting design before committing its assumptions to a task.

## Choose the smallest useful plan

- **Local change.** If the edit and its check are clear, implement only when authorized. A planning request can end with a short answer.
- **One slice.** Put the caller, decision, affected files, ordered tasks and expected checks in one note. Give each promised behavior a stable ID.
- **Dependent phases.** Use the [phase and task format](references/implementation-plan.md). Reuse compatible ed3d plans when available. Keep a test map across phases. Show the real signatures and code where a worker might otherwise remake the decision.

For each slice, name a check that would fail on a plausible shortcut. Use [writing-good-tests](../writing-good-tests/SKILL.md) to choose inputs and assertions. Include a production caller trace when a test alone cannot establish ownership. For a new pattern, make the first verified caller a prerequisite for the rest. Address existing data, in-flight work, migration order and recovery when relevant.

## Hand off and revise

Compare the plan with the original goal and any previous plan. Flag omissions, deferrals, changed decisions and assumptions that could invalidate it. If the earlier plan migrated all tools and this one covers only new tools, make that scope change explicit.

During [coordinated work](../workflow/SKILL.md), return the plan and coverage map to the coordinator for [independent review](../reviewing-changes/SKILL.md). After a finding, revise the earliest faulty task and its dependents. Preserve sound decisions. For planning alone, hand back the plan and stop.
