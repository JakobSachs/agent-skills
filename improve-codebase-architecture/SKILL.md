---
name: improve-codebase-architecture
description: "Review a codebase to find and rank refactoring candidates where coupling or wide interfaces make code hard to change or test. Planning a refactor already chosen: planning-changes. Reviewing a proposed design: reviewing-changes."
---

# Improving codebase architecture

Find where the structure makes code hard to understand or test, and propose deepening: giving a module a small interface with more behavior behind it. Merging shallow modules is the common case; narrowing an interface, moving an invariant into the module that owns it, or putting I/O behind a port also count. Use the terms in the [glossary](references/language.md) exactly, so candidates stay comparable. For example, "the order intake module is shallow; pricing leaks across its seam", not "the OrderHandler service needs cleanup".

## 1. Explore

Read the project's domain glossary and decision records for the area first. Use the domain names for modules ("the order intake module", not "the FooBarHandler"). Don't propose what a recorded decision rules out unless the friction is real enough to reopen it; then say which decision and why.

Walk the code, delegating the broad search if the harness can. Note where you hit friction:

- Understanding one concept means bouncing between many small modules.
- An interface is nearly as complex as its implementation.
- Pure functions were extracted for testing, but the bugs hide in how they're called.
- Coupled modules leak across their seams.
- Domain logic is tangled with I/O or a framework: moving the I/O behind ports, hexagonal style, can leave a deep core that tests run without infrastructure.
- Code is untested, or hard to test through its current interface.

Apply the deletion test to each suspect: if deleting the module only moves complexity into its callers, it was earning its keep; if the complexity disappears, it was a pass-through.

## 2. Present candidates as an HTML report

Write a self-contained HTML file to the temp directory (`$TMPDIR`, else `/tmp`) as `architecture-review-<timestamp>.html`, so nothing lands in the repo. Open it for the user and give the absolute path. Scaffold, diagram patterns, and style: [HTML report](references/html-report.md).

Give each candidate a card with a Before and After diagram, strongest first. Classify its dependencies with [deepening](references/deepening.md) and name the knowledge callers need today and where it lives after the change. Mark a candidate that contradicts a recorded decision, and say why it is worth reopening. End with a top recommendation: the candidate to tackle first and why. Don't propose interfaces yet. If the user asked only for candidates, stop here; otherwise ask which one to explore.

## 3. Explore the chosen candidate

Work through the design with the user using [grill-me](../grill-me/SKILL.md): constraints, dependencies, the shape of the deepened module, what sits behind the seam, and which tests survive. While you do:

- When a new or sharpened domain term comes up, offer to add it to the project's glossary; write it only with the user's OK.
- If the user rejects a candidate for a reason a future review would need, offer to record it as a decision, so it isn't suggested again. Skip temporary reasons such as "not now".
- To compare alternative interfaces, follow [interface design](references/interface-design.md).
- For the implementation plan, use [planning-changes](../planning-changes/SKILL.md).
