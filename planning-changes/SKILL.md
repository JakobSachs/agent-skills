---
name: planning-changes
description: "Plan a code change when there's a consequential design choice, a compatibility or rollout risk, or work to hand off. Use for design notes and detailed implementation plans, including revisions after review. Skip it for clear local edits."
---

# Planning changes

Start from the user's goal and agreed decisions. Read the relevant code to learn what exists. When continuing earlier work, check what the previous plan deferred. Would this change build on something scheduled for replacement?

Before choosing a design, state what observation would show it works. For a new or changed module interface, [sketch the caller first](../codebase-design/SKILL.md). Ask only when the answer would change the outcome and the choice belongs to the user.

## Choose the depth

Scale the plan with the decisions, dependencies, and risks someone else needs to understand, not the line count of the change. Use the smallest form that preserves them.

- **Direct change or chat note.** If the requested fix and its check are clear, no separate plan is needed. If there's one design decision, discuss it in chat.
- **Short implementation plan.** For one consequential slice or handoff, keep the decision and work in one place. Name the real callers, affected files, agreed interfaces, ordered work, and what the check must show. State where delivery stops.
- **Phased implementation plan.** When several boundaries must change in order, or a single brief can't carry the dependencies across handoffs, start from the approved design. Use `ed3d-writing-implementation-plans` if installed, or the [phase and task format](references/implementation-plan.md). Include actual signatures, implementation snippets, tests, and commands where they spare the executor from re-deriving a choice. The plan can be mostly code when that's clearer.

For either plan, verify current paths and APIs. Name which existing paths are precedents and which are old implementations or fixtures to learn from but not copy. If there's no sound precedent, plan one real call through the intended boundary before asking workers to repeat it. Include migration order, rollback, or what happens to in-flight work when those details affect the design.

When revising a plan, compare it with both the original request and the previous plan. In the approval message or handoff, call out any requested work left out or deferred, decisions that changed, and assumptions that would change the design if wrong. Distinguish proposals from changes the user approved. Keep deferred goals visible when reporting what shipped.

For example: “The previous plan moved all tools to typed storage. I propose starting with new tools and deferring the existing ones. I've assumed those tools must still work with older releases. Is that required? If not, we can migrate them together.”

When implementing, run a focused check of the changed behavior and leave unrelated fixes out. For a UI change, use the project's required audit or inspect the affected flow and states in a browser. Stop at the agreed delivery boundary; a plan doesn't authorize publishing or deployment.
