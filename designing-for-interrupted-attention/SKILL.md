---
name: designing-for-interrupted-attention
description: "Design or review interfaces where people get interrupted, lose their place, or need to resume unfinished work. Use for ADHD-friendly UX, not visual styling alone."
---

# Designing for interrupted attention

- **Restore the task.** Keep the draft, query, filters, focus, and place in the list. Anchor to the item, not its index: if new items arrive, the same one should still be under the pointer. If it disappears, explain and preserve the surrounding context.
- **Keep the next action clear.** Put the view’s primary action within reach. An anchored menu needs actions, not a second copy of the row title. Name the target if it’s ambiguous.
- **Reveal without committing.** A sideways swipe can expose actions without moving neighboring rows. Offer a visible tap equivalent. Expand inline when seeing more detail is the point.
- **Separate status from intent.** Unread doesn’t mean unfinished. Show checkboxes and selection scope when someone is choosing a batch. Surface follow-ups with a reason; interrupt only when action is needed now.
- **Offer time landmarks.** “Yesterday” can help someone find an item they half remember. Keep the exact date available.

Test a detour: start a draft from a filtered list, let a new item arrive, then go back. Can you resume without reconstructing what you were doing?

Use these as design heuristics. Consult [evidence and limits](references/evidence.md) only to substantiate a claim or check an accessibility requirement.
