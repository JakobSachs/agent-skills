---
name: planning-changes
description: "Plan a code change when there's a consequential design choice, a compatibility or rollout risk, or work to hand off. Use when asked for a design or implementation plan. Skip it for clear local edits."
---

# Planning changes

Find what needs deciding. Read the relevant code and existing decisions. Before choosing a design, state what observation would show it works. Ask only when the answer would change the outcome and the choice belongs to the user.

Use a short note for a decision that can be resolved in the conversation. Write a design and plan together when someone needs to implement it from a handoff or the project needs a durable record. State what should change, why, who depends on it, and how to check it. If handing off, write down where delivery stops, such as a patch, a PR, or a release. Include migration order, rollback, or what happens to in-flight work when those details affect the design.

If the work needs phases, give each phase a checkable result. Check the names and paths you refer to, and distinguish proposed interfaces from existing ones.

When implementing, run a focused check of the changed behavior and leave unrelated fixes out. For a UI change, use the project's required audit or inspect the affected flow and states in a browser. Stop at the agreed delivery boundary; a plan doesn't authorize publishing or deployment.
