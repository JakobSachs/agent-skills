---
name: improving-codebase-architecture
description: "Find and rank refactoring opportunities where coupling makes changes difficult. Show which decisions could move behind a smaller interface and what callers could forget."
---

# Improving codebase architecture

Find where a rule is hard to change or test. Name a cost the reader can verify. For example, “Three order handlers calculate discounts. A rate change requires three edits.” Consider whether one module could hide that rule behind a smaller interface. The [glossary](references/language.md) calls this deepening.

## 1. Explore

Read the project's domain terms and decision records first. Use names the team recognizes. If a candidate conflicts with an accepted decision, explain the cost that might justify reopening it.

Walk the code, delegating independent searches only when permitted and useful. Note where you hit friction:

- Understanding one concept means bouncing between many small modules.
- An interface is nearly as complex as its implementation.
- Pure functions were extracted for testing, but the bugs hide in how they're called.
- Two modules must change together for every change to one rule.
- Domain rules depend on I/O that makes them hard to exercise in isolation.
- Code is untested, or hard to test through its current interface.

Apply the deletion test to each suspect: if deleting the module only moves complexity into its callers, it was earning its keep; if the complexity disappears, it was a pass-through.

## 2. Rank the candidates

Use the requested format. For a short list, explain the strongest candidates directly. When several diagrams help and file output is permitted, create a self-contained [HTML report](references/html-report.md) in an authorized location. Return a file or accessible link. If file output is unavailable, give the comparison in the reply and identify any requested artifact still missing.

Rank by the cost a proposed change would remove. For each candidate, show what callers must know today, which module would own that responsibility and how to [test its dependencies](references/deepening.md). Explain why the first candidate is the best starting point.

For candidates alone, stop here. If the user selected a candidate or delegated the choice, continue within that scope. Otherwise ask which candidate to explore.

## 3. Explore the chosen candidate

Work through the chosen design. Use [clarifying-requirements](../clarifying-requirements/SKILL.md) only for unresolved choices.

- When a new or sharpened domain term comes up, offer to add it to the project's glossary; write it only with the user's OK.
- If the user rejects a candidate for a reason a future review would need, offer to record it as a [decision](../designing-module-interfaces/references/decisions.md#preserve-the-answer), so it isn't suggested again. Skip temporary reasons such as "not now".
- To compare alternative interfaces, follow [interface design](references/interface-design.md).
- For a plan, use [planning-changes](../planning-changes/SKILL.md). If the user also requests implementation, continue with [workflow](../workflow/SKILL.md), carrying over the selected candidate, decisions and rejected alternatives.
