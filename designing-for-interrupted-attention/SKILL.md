---
name: designing-for-interrupted-attention
description: "Design or review interfaces where people get interrupted, lose their place, or need to resume unfinished work. Use for ADHD-friendly UX and for keeping context stable during updates, not for visual styling alone."
---

# Designing for interrupted attention

- **Make returning cheap.** After a detour, restore the query, filters, selected item by identity, scroll offset, and focus. Keep drafts when someone steps away. Anchor the view to the item they were using so live updates don't move it or put another item under their next tap. If it disappears, say so and keep the surrounding context. Surface updates when they help; interrupt only when action is needed now.
- **Give each view one clear job.** Put the primary action for that job within direct reach. Show enough information to recognize an item without opening it. A menu opened from a row needn't repeat its title or summary if the origin is obvious; name the target when the menu is detached or the scope is ambiguous. Use a card or a label when it clarifies grouping or meaning, not just to restate what's nearby.
- **Reveal without moving the target.** Showing an action shouldn't commit it or move the item someone is reading. For example, reveal row actions in place instead of expanding a row downward after a sideways swipe. Offer a visible alternative to the gesture. Expansion is useful when seeing more detail is the point.
- **Keep status and intent distinct.** Sender identity, unread status, and selection are different cues. Unread doesn't mean unfinished. If you surface follow-ups, show why they're there and allow deferral without losing them. Save persistent checkboxes for intentional batch work; in that mode show how many items are selected and whether the action covers this page or all results. Use counts when they answer a current question, not as a standing demand to clear a queue.
- **Use time to help people find their place.** “Yesterday” or “Last week” can help someone find an item they vaguely remember. Keep the exact date or time available when precision matters.

Try two checks: Leave a filtered result mid-draft, let an update arrive, then return and verify your place and draft are intact. Reveal a row's actions by swipe and by tap; the neighboring row should stay put and neither reveal should commit an action.

These are working design hypotheses, not rules for everyone with ADHD. Interviews about [how adults with ADHD manage tasks](https://arxiv.org/html/2603.17258v1#S5) informed the emphasis on resuming work without pressure. The row, menu, and selection examples are design judgments from prototype reviews; the study did not test them.
