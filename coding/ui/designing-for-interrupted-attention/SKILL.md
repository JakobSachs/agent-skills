---
name: designing-for-interrupted-attention
description: "Design or review a UI so people can return to unfinished work after an interruption without losing drafts, focus or position, including ADHD-friendly flows. Not for visual styling alone."
---

# Designing for interrupted attention

These are heuristics. Consult [evidence and limits](references/evidence.md) only to substantiate a claim or check an accessibility requirement.

- **Restore the task.** Keep the draft, query and filters. Anchor the view to the item by identity, so it stays visible with keyboard focus or touch context restored when the list changes. If it disappears, explain what happened and keep the surrounding context.
- **Keep the next action clear.** Put the view's primary action within reach. An anchored menu needs actions, not a repeat of the row title. Name the target if it's ambiguous.
- **Reveal without committing.** A sideways swipe can expose actions without moving neighboring rows. Offer a visible tap equivalent. Expand inline when the point is more detail.
- **Separate status from intent.** Unread doesn't mean unfinished. Show checkboxes and selection scope during batch selection. Surface follow-ups with a reason; interrupt only when action is needed now.
- **Offer time landmarks.** "Yesterday" can help someone find a half-remembered item. Keep the exact date available.

Test a detour: start a draft from a filtered list, let a new item arrive, then go back. You should be able to resume without reconstructing what you were doing.
