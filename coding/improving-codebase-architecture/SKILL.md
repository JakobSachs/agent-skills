---
name: improving-codebase-architecture
description: "Find and rank refactoring opportunities where coupling makes changes difficult. Show which decisions could move behind a smaller interface and what callers could forget."
---

# Improving codebase architecture

Find where a rule is hard to change or test, and name a cost the reader can verify: “Three order handlers calculate discounts. A rate change requires three edits.” Consider whether one module could hide that rule behind a smaller interface, which the [glossary](references/language.md) calls deepening.

## 1. Explore

Read the project's domain terms and decision records first, and use names the team recognizes. If a candidate conflicts with an accepted decision, explain the cost that might justify reopening it.

Walk the code, delegating independent searches only when permitted and useful. Look for:

- one concept spread over many small modules
- an interface nearly as complex as its implementation
- pure functions extracted for testing while the bugs hide in how they're called
- two modules that must change together for every change to one rule
- domain rules hard to exercise in isolation because they depend on I/O
- code that is untested or hard to test through its interface

Apply the deletion test to each suspect: a module earns its keep if deleting it only moves complexity into callers, and is a pass-through if the complexity disappears.

## 2. Rank the candidates

Use the requested format. Explain a short list directly. When several diagrams help and file output is permitted, create a self-contained [HTML report](references/html-report.md) in an authorized location and return a file or accessible link. If file output is unavailable, compare in the reply and name any requested artifact still missing.

Rank by the cost a change would remove. For each candidate, show what callers must know today, which module would own that and how to [test its dependencies](references/deepening.md). Explain why the first is the best starting point.

If asked only for candidates, stop here. If the user selected one or delegated the choice, continue within that scope. Otherwise ask which to explore.

## 3. Explore the chosen candidate

Use the `clarifying-requirements` skill only for unresolved choices.

- Offer to add a new or sharpened domain term to the project's glossary. Write it only with the user's OK.
- If the user rejects a candidate for a reason a future review would need, offer to record it as a [decision](../designing-module-interfaces/references/decisions.md#preserve-the-answer). Skip temporary reasons such as "not now".
- To compare alternative interfaces, follow [interface design](references/interface-design.md).
- For a plan, use [planning-changes](../planning-changes/SKILL.md). If the user also requests implementation, continue with [workflow](../workflow/SKILL.md), carrying over the selected candidate, decisions and rejected alternatives.
