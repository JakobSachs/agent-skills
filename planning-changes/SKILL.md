---
name: planning-changes
description: "Plan a code change when there's a consequential design choice, a compatibility or rollout risk, or work to hand off. Use for design notes and detailed implementation plans, including revisions after review. Skip it for clear local edits."
---

# Planning changes

Start from the user's goal and agreed decisions. Read the relevant code to learn what exists. When continuing earlier work, check what the previous plan deferred. Would this change build on something scheduled for replacement?

Before choosing a design, state what observation would show it works. For a new or changed module interface, [sketch the caller first](../codebase-design/SKILL.md). Ask only when the answer would change the outcome and the choice belongs to the user.

Use a short note for a decision that can be resolved in the conversation. Keep the design and plan in one document when handing off implementation or recording a lasting decision. State what should change, why, who depends on it, and how to check it. If handing off, write down where delivery stops, such as a patch, a PR, or a release. Include migration order, rollback, or what happens to in-flight work when those details affect the design.

For a handoff that changes a shared boundary or has dependent tasks, write a detailed implementation plan. Give each task the affected files and real callers, the agreed interfaces, its prerequisites, and a check with the expected result. The worker should not have to infer a settled design from nearby code.

Name which existing paths are precedents and which are old implementations or temporary fixtures to learn from but not copy. If there's no sound precedent, plan one real call through the intended boundary before asking workers to repeat the pattern.

If the work needs phases, give each phase a checkable result. Check the names and paths you refer to, and distinguish proposed interfaces from existing ones.

When revising a plan, compare it with both the original request and the previous plan. In the approval message or handoff, call out any requested work left out or deferred, decisions that changed, and assumptions that would change the design if wrong. Distinguish proposals from changes the user approved. Keep deferred goals visible when reporting what shipped.

For example: “The previous plan moved all tools to typed storage. I propose starting with new tools and deferring the existing ones. I've assumed those tools must still work with older releases. Is that required? If not, we can migrate them together.”

When implementing, run a focused check of the changed behavior and leave unrelated fixes out. For a UI change, use the project's required audit or inspect the affected flow and states in a browser. Stop at the agreed delivery boundary; a plan doesn't authorize publishing or deployment.
