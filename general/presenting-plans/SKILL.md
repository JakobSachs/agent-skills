---
name: presenting-plans
description: Present a technical plan, design, architecture review, investigation, sequence or change to Jakob as one offline visual HTML document with the planviz CLI. Use when you are about to explain a plan or decision, propose a before/after architecture, walk through a flow or share code changes. Jakob reads visuals first, has limited attention, and wants a ramp that starts with one goal sentence and then goes deeper with concrete examples and code evidence. Not for quick conversational answers or code-only edits.
---

# Presenting plans as a visual ramp

Jakob reads visuals first and has limited attention. A plan document is a ramp, not a report. He should understand the goal from the title and first sentence, see the shape in one diagram, walk one concrete example, and then choose how far to descend into mechanisms, code and rollout detail. Each layer must stand on the previous one and be useful even if he stops there.

Use this skill when presenting a plan, design, architecture review, investigation, migration or change to Jakob. Do not use it for a quick chat reply or a routine code edit that does not need a presentation.

## Build and deliver

```sh
planviz build plan.json -o plan.html --repo ~/Projects/<repo>
```

If `planviz` is not on `PATH`, run `python3 <skill-dir>/scripts/planviz build plan.json -o plan.html --repo ~/Projects/<repo>`. The CLI needs Python 3.12 or newer, has no third-party runtime dependencies, validates strict JSON and writes atomically. On failure it prints each JSON path and leaves existing output untouched. With `--repo`, every existing-code `snippet` must match the cited `path` and `lines` byte-for-byte in that checkout or the build fails; `proposed: true` details and `diff`s are authored and skip that check. Point `--repo` at the repository the cited code lives in, not the project holding the JSON output.

Write the HTML where Jakob can open it from the conversation, such as the workspace artifact directory. Reply with the link, a one-line pointer to the first thing to look at, and nothing that repeats the document. Do not open a browser unless asked.

## The ramp

Write the sections in this order. A small plan may stop after layer 3, but do not skip the goal, concrete example or code evidence.

1. **Goal in one sentence.** Put the central promise in `summary`. Open with a short section whose first sentence says what becomes possible or what must change. No history, no scope throat-clearing, no implementation narration before this.
2. **Shape at a glance.** One diagram with 3 to 5 primary boxes that shows the new relationship or boundary. Position carries the argument. A reader should get the main idea from this figure without opening code or reading a paragraph.
3. **Walk one concrete example.** Use real-looking values, real names from the plan and an actual operation. Show the path of one case, including the important refusal or conflict branch when one exists. A generic "Program -> Proposal -> Kernel" diagram is not enough; show what a program declares, what it stages, what the kernel checks and what lands durably.
4. **Mechanism and edges.** Add the checks, ownership, grants, capacity, failure, retry and rollback rules that make the shape safe. Use short labelled diagrams or annotated panels, evidence blocks for the boundary, and code details for the mechanisms. Name the awkward case and how it is handled. A plan about a real system should show its constraints, not only its happy path.
5. **Path to delivery.** Show phases as a sequence with the exit gate or proof at each step, not only phase names. End with the decision, recommendation or first step. Make clear what is proposed, what is verified and what is not authorized.

End the mechanism and delivery sections with a `check` block, which renders as **Disproving check**: the one observation that would falsify the design or stop the rollout, and what the plan does when it appears. A plan that cannot say what would disprove it is a preference, not a plan. Keep it to two sentences; name the concrete signal, not a generic caveat.

Within a section, put the figure early: heading, at most one short paragraph, figure, takeaway. What follows the takeaway is for a reader who chose to continue. Move capacity rules, failure cases, phase details and preserved risks into `depth` blocks, whose one-line label states what the reader finds inside. Leave visible anything Jakob must know before deciding.

Keep the total scope small enough to stay a ramp: usually 2 to 4 views and 3 to 6 short sections. Each section heading states the claim or question the reader gets an answer to. A reader who stops after any layer should still have a true, self-contained picture.

## Code details are part of the plan

A technical plan without code evidence is incomplete. Code is depth behind disclosure, not a wall in the first read.

- Calibrate code evidence to the argument, not the file. Name code inline first: paths, types, fields and functions in backticks inside prose and node bodies carry most of the identity a reader needs. Attach a snippet only where the exact bytes are the claim: the subtle check, the invariant line, the boundary call. Keep excerpts to the lines that carry the claim, typically 3 to 10; a whole function is a wall, not evidence.
- Two six-line excerpts with dense inline naming beat three pasted functions. A reader should learn what exists and where; descend to bytes only where the bytes decide.
- When the plan concerns existing code, name the real files, types and functions that establish each mechanism. Attach excerpts or unified diffs to the nodes, groups or stacks whose behavior they establish, with exact `path` and `lines`. Cover the main mechanisms, not one decorative call site: the entry point or data model, the rule or check, and the failure or integration boundary.
- Never retype existing code. Extract each snippet mechanically from the checkout (read the file, slice the cited lines) and build with `--repo <checkout>` so planviz verifies every existing-code snippet byte-for-byte against the cited path and lines before the document exists. Record the commit you extracted from in `commit`.
- When the plan pins a baseline commit that is absent from the checkout, that absence is itself a finding: report it instead of substituting an excerpt. Do not attach an excerpt you could not extract.
- When a plan is greenfield or proposed, attach the proposed API or usage sketch from the source plan as a proposed excerpt: set `proposed: true`, use the source note as `path` and say in `detail` that it is a proposal and that illustrative names are not settled. Never present a sketch as implemented code.
- If the source plan names existing files, line ranges or functions, inspect them or quote the plan's reference accurately. Never invent code, line ranges, diffs, runtime behavior or verified status.
- Give each code detail a plain-language `detail` that explains what claim the excerpt supports. Diff rows show added and removed counts, so use diffs for proposed or actual edits and snippets for current mechanisms.
- Open at least the primary code detail while checking the document. Verify the excerpt is readable, escaped, has the right language and is not stale relative to its stated baseline.

## Visual language

Planviz renders light editorial schematics: stone paper, white article cards, serif headings, flat pale figure panels, white boxes with thin role-coloured borders, sentence-case labels and dashed seams. Only `kernel` (dark), `durable` (pale green) and `warning` (pale red) boxes are filled, so spend those roles on the one deep module, the durable result and the failure. Leave everything else quiet; `neutral` is a good default. Keep colour secondary to words and shapes.

- Use `node`, `edge`, `group`, `note` and `stack`. `stack` segments are proportional by `weight` for cross-sections and interface-versus-implementation mass diagrams. Keep total height fixed between before and after when comparing proportions.
- Choose the diagram pattern that carries the claim: before/after for a change, commit or authority boundary for durable operations, cross-section for layered responsibility, mass diagram for interface depth, graph collapse for repeated handlers or wrappers, leak arrows for a bad boundary, sequence for a walk through one case.
- Boxes carry names and short glosses, not syntax: `StorageOwner` with `serialize · authorize · fence` reads faster than a field list. Two to four words of gloss per line and at most three lines per box; anything longer belongs in prose below the figure. Break lines yourself where the meaning breaks. Use `**Exit:**` or a similar bold lead for the one line that differs in kind, such as a gate.
- Draw outcomes as separate boxes. When a check can succeed, refuse or stay uncertain, give each result its own box and arrow instead of listing the results inside one box.
- Label an arrow only when the label adds something the boxes do not say, such as the condition on a branch.
- Wrap code identifiers inside node bodies in backticks, as in prose: a body such as `` `Map<PaperId, Paper>` `` or `` private `edit` candidate `` renders each backticked term as the same warm chip as inline code in prose. Keep plain gloss text unbackticked. Backticks must pair on every line; the build rejects an unpaired one.
- One diagram makes one argument. Split claims rather than crowding one canvas. Use concrete labels such as `step-started`, `send-1`, `session-cancelled`, `send()` or `+44 -0`.
- Pair colour with text, stroke or a symbol. Warning red is for leakage, failures and risks, not decoration.
- Follow the installed guidance for drawing technical diagrams for the drawing itself: show a concrete example of what the design enables, use position for order and grouping for boundaries, turn state into a mark, keep labels short, move long explanation outside the diagram, and inspect the rendered result.

## Layout and reading constraints

- The build lints routed geometry and fails with a path-specific message on: overlapping nodes, an edge crossing a node, note, stack or group title, an edge shorter than 24 units, an arrow whose first or last segment points back into a node, a label overlapping a node, and two labels overlapping. Fix the composition (move nodes, choose ports, shorten labels, change the route) rather than accepting the error. Edge labels are placed beside the edge automatically. For a horizontal arrow, leave a gap about 10 units wider than its label (roughly 7 units per character) so the label sits on the arrow instead of floating above the boxes; a newline in the label halves the gap it needs.
- Nodes with the same `at.y` share one height and title line, and an arrow between facing boxes always runs level, so place a row by giving its nodes the same `y`. Grid `gap` defaults to 46 units; a single-column grid adds the space group frames need.
- Explicit positions in `at` are not checked for edge conflicts until build, so prefer grid placement or tune `at` with the linter confirming the result.
- Computed wide diagram geometry must be at most 845 units wide, which leaves 821 for the boxes and gaps, and compact geometry at most 272, which leaves 248. The CLI rejects wider rendered diagrams so text is never scaled below full size. `layout.width` is a separate grid setting with a minimum of 360, so explicit compact views may keep `layout.width: 360` while their computed SVG stays at or below 272. Split a long horizontal flow into rows or a second view instead of squeezing six boxes into one line.
- Declare a `compact` variant for every spatial view. Stack the same nodes and stacks in one column for phones. Node content and stack definitions must match the wide view; node `width`, `ports` and `indent`, positions, grouping and routes may change. Use `width: 248` so boxes fill the phone, and `width: 212` with `indent: 18` for members of a group.
- Draw branches in one column with `indent`. For a refusal beside the main path, place the refused node directly after the check with `indent: 64` and `width: 184`; the main arrow then runs down the clear lane on its left. For several outcomes of one step, indent each by 48 and connect them with `route: "branch"`, which draws one trunk with a turn into each box. Never leave a branch node unconnected on phones.
- Keep diagram text at 12px or larger at 320px. After building, inspect the HTML at desktop and phone sizes when a browser is available. Check clipping, overlaps, arrow-label collisions, readable labels and the longest realistic caption. Report any visual check you could not run.
- Keep prose blocks under the 500 character limit; split them into separate blocks instead of compressing wording. For wins, write `**Wins.**` and then one line per bullet starting with `- `; the lead-in and list render together.
- Use focused sections with clear headings so Jakob can resume after an interruption and find his place without rereading earlier paragraphs. Each figure and section should be self-explanatory.

## Authoring workflow

1. Read the source plan and its referenced code before designing the page. Extract the one-sentence goal, the concrete opening example, the mechanism, the awkward cases and the implementation gates.
2. Decide the ramp layers and one visual pattern per layer. Sketch the minimum boxes and labels. Do not start with JSON until the first two layers make sense without prose.
3. Write the JSON. Use real values and code evidence. Keep first-layer captions minimal; put deeper explanation in later sections and in collapsible code details.
4. Build with `planviz build`. Pass `--repo` for the checkout the excerpts came from so every existing-code detail is verified byte-for-byte before the page exists. If it rejects a diagram width, text segment, compact mismatch or a code detail that does not match the repo, fix the source or the excerpt rather than hiding the error.
5. Inspect the result at desktop and 320 to 390px mobile widths. Open a code detail and check the excerpt, diff and focus highlight. If no browser is available, say what remains unverified.
6. Deliver the file link and one pointer. Do not paste the document into chat.

## Schema quick reference

Top level: `version: 1`, `title`, one-sentence `summary`, optional `status` up to 120 characters, optional `source_note` up to 500 characters, `views`, `sections`, optional `steps`. `status` is the short line above the title; use it to say what kind of document this is and whether anything exists yet, such as `Implementation plan · design proposal`. Keep `title` to the subject. Unknown fields are errors. Every view must be placed by a `diagram` or `link` block.

Diagram items:

- `node`: `id`, `title`, optional `body` with `` `code` `` and `**strong**`, `role` (`kernel`, `durable`, `extension`, `client`, `ephemeral`, `warning`, `boundary`, `neutral`), optional `state` (`normal`, `planned`, `active`, `complete`, `pending`, `failed`, `uncertain`), `width` 140 to 400, optional `at`, optional `indent` 0 to 160 for grid placement, optional `ports`, optional `badge` up to 12 characters, optional `code`. Use `role: "kernel"` for a deep core module.
- `edge`: `id`, `from`, `to`, optional ports, `route` (`straight`, `orthogonal`, `curve`, `branch`), optional `label` and `role`.
- `group`: `id`, `title`, `members`, optional `role`, optional `code`. Draws a dashed seam frame.
- Grid cells must be at least 270 units wide: `columns`, `gap` and `width` must satisfy `(width - 72 - gap * (columns - 1)) / columns >= 270`, so a 3-column grid needs width of roughly 900 or more. The build rejects narrower cells.
- `note`: `id`, `title`, optional `body`, `target` node, optional `offset` and `role`.
- `stack`: `id`, optional `title`, optional `role`, required `at`, `width` 140 to 500, `height` 100 to 420, 1 to 8 `segments`, optional `code`. Each segment has `label`, optional `detail`, `weight` 0.2 to 12 and `role`.

A `code` detail has required `path`, optional `lines` (`42` or `42-51`), optional `language` (`rust`, `typescript`, `javascript`, `json`, `text`), optional `detail`, and at least one of `snippet` (up to 4000 characters) or unified `diff` (up to 12000 characters). Existing-code snippets carry a `commit` (the hash the excerpt was extracted from) and are verified against the repo when you build with `--repo`. A `proposed: true` detail is an authored sketch, is labelled proposed in the document and skips repo verification; it cannot cite a `commit`. Attach it to a node, group or stack.

Sections contain `id`, optional `heading` and ordered `blocks`:

- `prose`: `text`. Blank lines separate paragraphs; lines starting with `- ` form a list.
- `diagram`: `view` ID.
- `link`: `label`, `view`, `entity`.
- `takeaway`: `text` for the one-sentence conclusion. It renders as a larger serif line, so do not repeat it in the prose or bullets.
- `depth`: `label` up to 90 characters and `text` up to 1500 characters, collapsed until opened. `text` takes the same paragraphs and lists as `prose`.
- `check`: `text` for the disproving check; the label is added for you.
- `evidence`: `claim`, `source`, `status` for evidence and its limit.

Inline formatting is limited to `**strong**`, `` `code` ``, `==highlight==` and `{{role:term}}`. Headings and diagram labels are plain escaped text. Raw HTML is never accepted.

## Related skills

Before authoring, load every installed skill that is relevant to the work in this document, whatever it is named. A plan presentation usually touches at least these: composing and checking figures, writing prose a human reads, making a document survive an interrupted reader, and checking a UI-like artifact on small screens. Follow the applicable ones as primary guidance; this skill only adds the planviz-specific contract on top.

- When composing a figure, apply the installed drawing guidance: concrete example rather than abstract boxes, position for order, grouping for boundaries, states as marks, short labels, explanations outside the diagram, and inspect the rendered result.
- When writing prose, headings, labels and the chat reply, apply the installed writing guidance for prose a human reads: no filler, claim first, keep the author's voice.
- When structuring sections, apply the installed interrupted-attention guidance: landmarks, headings that state the claim, depth disclosed inline, no required memory of earlier paragraphs.
- When checking the rendered document, apply the installed frontend guidance for small screens and realistic content, and load the visual review skill only when Jakob explicitly asks for an independent visual review.
- For an architecture review, follow `ARCHITECTURE-REVIEW.md` beside this skill: strength, files, problem, solution, wins, preserving risk, before/after diagram, code evidence and a top recommendation.

## Worked references

- `examples/architecture-review.json`: candidate deepenings with graph collapse, cross-section and mass stack diagrams, real code excerpts and risk statements.
- `examples/atomic-handoff.json`: two-log commit transaction and before/after retry branches.
- `examples/task-evidence.json`: parent acceptance versus worker-owned evidence with diff details.
- `ARCHITECTURE-REVIEW.md`, `DESIGN.md` and `README.md`: full schema, visual system and constraints.

Use the examples for structure, not content to copy.
