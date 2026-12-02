---
name: writing-design-docs
description: "Use when a feature or refactor has unresolved consequential design choices or needs a durable contract and implementation plan. Not for clear local changes."
---

# Writing design docs

Write a design only when evidence and existing decisions leave a consequential choice unresolved, or when a durable contract needs recording. A clear local change should proceed directly to focused implementation and verification. Confirm the problem and intended direction first; ask the user only for choices they own.

Keep one document that lets an implementer act without hidden context. State the observable outcome, current evidence, smallest design, interfaces and consumers, decisions with reasons, risks, and open questions. Include only applicable sections; distinguish facts from assumptions. Name paths and types only after checking them, and mark new ones as proposed.

Turn implementation into a few independently useful phases, each with behavior and verification. Include migration, rollback, or rollout details only when relevant. Reuse existing patterns; explain rejected alternatives that are likely to recur. Do not prescribe review-round counts or imply approval: report unresolved decisions and who must make them.
