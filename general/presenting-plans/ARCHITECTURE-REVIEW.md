# Architecture review compositions

This guide adapts the report shape and diagram prompting from Matt Pocock's
`improve-codebase-architecture` skill (`mattpocock/skills`, including `HTML-REPORT.md` and the `codebase-design` vocabulary). Planviz keeps that editorial structure and adds a deeper evidence layer that fits its offline, validated SVG system.

## What the original does

- Presents each candidate as a short article: title, recommendation strength, dependency category, files, before/after visual, one-sentence problem, one-sentence solution, short wins, optional ADR callout.
- Makes the diagram the centerpiece. If the diagram needs a paragraph, redraw it.
- Mixes diagram patterns rather than stamping every candidate into one template: dependency graphs, hand-built boxes and arrows, cross-sections, mass diagrams and call-graph collapses.
- Uses sparse prose and exact architecture vocabulary: module, interface, implementation, depth, deep, shallow, seam, adapter, leverage, locality. It avoids "component", "service", "API" and "boundary" as substitutes.
- Ends with one top recommendation and why it comes first.
- Its output is hand-authored HTML with Tailwind and Mermaid from CDNs: a light stone editorial page, restrained accent colors and schematic diagrams.

## The deeper layer

Keep the card sparse and let the diagram carry the argument. Add roughly one extra layer of evidence behind each claim:

1. **Concrete code evidence.** Attach at least one code detail with the real path and line range. Show the current repeated rule, shallow forwarding or leaky seam through a syntax-highlighted excerpt or unified diff, trimmed to the lines that carry the friction (typically 3 to 10; a whole function is a wall). Name the surrounding types and functions inline in the problem and wins prose. Mark proposed end states as proposed; do not invent snippets for code that does not exist.
2. **Name the hidden implementation.** The after diagram names what moves behind the interface and which current functions or types it absorbs. A big empty box labelled "deep module" is not enough.
3. **Preserve the awkward edge case.** Add one short risk or non-goal sentence that a naive consolidation would break, such as a distinct status code, a visible refused action or timing-only stream previews.
4. **Make the test seam explicit.** Wins use the original vocabulary and name the gain: one admission rule, cache child links once, paging and stream agree. The code seam should be the same place callers and tests cross.
5. **Show the evidence status.** Distinguish an implemented excerpt, an uncommitted diff and a proposed after state. A before/after diagram is a claim about a possible change, not proof that it shipped.

This keeps the original's low reading load while making the recommendation harder to fake: the diagram states the shape, the code detail shows the friction, and the risk names what the interface must preserve. Planviz renders this in the same light stone editorial language as the original: serif headings, thin bordered article cards, pale schematic boxes, dashed seams, red leak edges and dark fills for deep modules.

## Candidate recipe

Each candidate is one section containing:

- A short title naming the deepening.
- Strength (`Strong`, `Worth exploring` or `Speculative`) and the affected file paths.
- **Problem**: one sentence naming the friction in code terms.
- **Solution**: one sentence naming the module, interface and what moves behind it.
- **Wins**: short bullets naming leverage, locality or test gains.
- **Risk**: one sentence naming a behavior or exception the deeper interface must retain.
- A before/after diagram. Mix the pattern across candidates.
- Code details under the diagram for the current code that creates the friction and, when useful, the existing code the new interface would absorb.
- A final top recommendation explaining order and dependencies.

## Diagram patterns in planviz

### Graph collapse

Use `node`, `edge` and `group` for a call graph or repeated path. Before: several shallow handler nodes repeating the same tail. After: one deep node with the same external role. Give the before group a warning role and the after group a kernel or durable role.

### Cross-section

Use `stack` with several thin segments before and one thick dark `kernel` segment after. Each segment has `label`, optional `detail`, `weight` and `role`. This shows a rule split across layers becoming one deep responsibility. The text fits only when the layout has enough height; the renderer rejects segments that are too short instead of clipping them.

### Mass diagram

Use `stack` with an `Interface` and `Implementation` segment. Before: interface nearly as large as implementation. After: a thin interface over a large dark `kernel` implementation. Keep the stack height constant between before and after so the proportion change is honest. For example, a 3:2 before split can become a 1:6 after split.

### Boxes and leak arrows

Use nodes with role `warning` and warning edges for leakage, or a note anchored to a node for a contradiction or ADR warning. Colour is paired with text and role marks, never used alone.

### Before/after layout

Place two panels side by side with explicit `at` coordinates in the wide view. Author a `compact` variant that stacks the same nodes and stacks vertically; compact node and stack definitions must match the wide view, only positions and grouping change. Keep diagram text at least 12px after fitting on a 320px viewport.

## Prompt template

Use this as a starting brief when asking an agent to produce an architecture-review plan:

> Inspect the named area and its recent changes. Read the domain glossary and decisions first. Apply the deletion test to shallow modules and identify 2–4 deepening opportunities.
>
> For each candidate, write one planviz section: strength, files, one-sentence problem, one-sentence solution, short wins bullets, and one risk sentence naming an exception the interface must preserve. Build a before/after diagram using a different visual pattern where it helps: graph collapse, cross-section with `stack`, mass diagram with `stack`, or leak arrows. Attach real code excerpts or unified diffs with exact paths and line ranges; label proposals as proposals and preserve uncommitted status.
>
> Use exact deep-module vocabulary: module, interface, implementation, depth, deep, shallow, seam, adapter, leverage, locality. Do not substitute component, service, API or boundary. End with a top recommendation explaining order. Produce the planviz JSON, build it, validate it, and inspect both wide and compact diagrams.

See [`examples/architecture-review.json`](examples/architecture-review.json) for a worked Wasmkernel review with all three stack/graph patterns and real code evidence.
