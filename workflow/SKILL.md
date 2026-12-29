---
name: workflow
description: Use when asked to make or resume a code change.
---

# Coordinate a code change

Own the next step until the requested outcome is verified or a real blocker remains. Use the existing request, exclusions and stopping point. If you are a worker assigned a task or review, do only that assignment and return evidence. Never start a second workflow inside the first.

## Choose a path

- **Resume.** Read the [handoff](references/handoff.md). Recheck the checkout, decisions and open findings. Resume the first affected step.
- **Bug fix.** Reproduce the failure. If its cause is unclear, [investigate](../investigating/SKILL.md). Once understood, choose local or shared work by impact.
- **Tiny request or local bug.** Make the smallest authorized edit, run the focused check and inspect the diff. For bugs, verify the failing example before and after. Hand it back. Skip formal design and review unless the risk grows.
- **Feature or structural change.** Follow the [delivery steps](references/delivery.md). Changes to ownership, shared behavior, permissions, stored data or rollout take this path even when the diff is tiny.

If the goal needs exploration, use [grill-me](../grill-me/SKILL.md). For one unresolved choice, ask one focused question. A request to explore, design, plan or review alone ends there. Use the relevant specialist directly.

## Keep moving

Read only the specialist instructions needed now. Resolve Markdown links from the file containing the link. Follow the [routes](references/routes.md) for branching, failed checks and returns. Apply the [decision rule](../codebase-design/references/decisions.md) before interrupting the owner. Continue unaffected work.

Keep reversible choices with the agent. After one failed correction, reconsider the approach. If a distinct, evidence-backed alternative fails too, stop that loop and bring the owner a recommendation. Save progress at phase boundaries and interruptions.

Report the result, checks and remaining uncertainty. Stop at the agreed boundary. Publishing, merging and deployment require their own authorization.
