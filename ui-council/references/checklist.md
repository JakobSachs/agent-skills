# UI council checklist and rubric

Adapt to the actual project contract. Mark nonapplicable items with a reason. Keep constraint compliance separate from quality scores; checking a box does not earn a score automatically.

## Six scored axes

Give one consolidated /10 score per axis across the agreed targets/themes/states, with a short rationale and named weak cases. Optional per-viewport tables supplement, not replace, these six scores. Use the full scale, including decimals when useful. Missing evidence is a limitation, not a reason to invent a number.

| Axis | Question |
|---|---|
| Character & art direction | Is the character distinctive and appropriate to the product, audience and tasks? |
| Composition & use of space | Do whole-screen hierarchy, proportions and spatial relationships support the primary content? |
| Typography & legibility | Are text and its roles readable at native size across the agreed views? |
| Interaction & state clarity | Are actions, states, feedback and recovery understandable? |
| Everyday usability & flow | Do major daily tasks require sensible effort and appropriately timed information? |
| Coherence & craft | Does a consistent, carefully resolved system span views and states, including purposeful exceptions? |

The [reviewer brief](reviewer-brief.md) links the authoritative questions and evidence limits for each dimension. Accessibility is a separate evidence-based check, not a substitute for any visual score; record what was and was not tested.

Score meaning: 1–3 seriously compromised; 4–6 substantial weaknesses; 7 functional with meaningful rough edges; 8 strong with concrete refinements; 9 excellent with no material weakness in the reviewed scope; 10 exceptional. These anchors are judgment guidance, not a claim that static images prove functional behavior. Do not invent findings to justify a lower score or omit findings to justify a higher one.

## Design-first critique

Before listing defects, articulate the intended feeling and primary journeys, then assess the experience as a whole. Answer three unscored prompts: **Signature:** what gives this experience a distinctive identity? **Strongest opportunity:** what single change would most improve it? **Lived-in test:** would the major views remain pleasant and efficient in everyday use, and why? Identify the most consequential opportunities in visual character, hierarchy, composition, typography, material/color, density and state treatment. Propose a coherent direction across views, not a collection of isolated polish tweaks. Say what is working and worth retaining. Use frequency and impact to prioritize; keep pathological cases from crowding out the everyday experience while retaining genuine accessibility and correctness concerns.

Actively check common agent-design failure modes:
- **Generic or flat:** Could the UI belong to another product? Do redundant cards, borders and equal-weight treatments bury the focal hierarchy?
- **Fingernail cards:** Watch for cards with a conspicuously thick colored left or top edge, a common AI-generated default. Ask whether the accent communicates a useful distinction and fits the product, or merely adds generic visual emphasis. This is a watchlist, not an automatic ban; consider quieter or more distinctive alternatives.
- **Cognitive load:** What must the user scan, remember or reconstruct for the next common action? Is information shown at the right time and level of emphasis?
- **Whole-screen composition:** Do the major shapes, alignment, proportions and spatial relationships work together, beyond individual token-compliant components?
- **Unnecessary UI:** For each prominent label, icon, header, footer and status, identify what it communicates or enables and when. Flag decorative or redundant elements that add complexity or occupy persistent space without helping the task.
- **Text as default:** Could grouping, spatial relationships, familiar affordances, icons with clear meaning, progressive disclosure or direct interaction communicate better than another explanatory label? Do not remove useful text, accessible names or essential context merely to reduce words.
- **Persistent versus contextual:** Is an always-visible message or static element actually needed throughout the journey, or would a timely, discoverable and appropriately persistent contextual state serve better? Do not hide actionable errors, important status or recovery behind transient pop-ups.

## Project constraints (separate checklist)

- [ ] Intended task/audience and primary content remain central.
- [ ] Explicitly agreed visual direction and named controls are respected; incidental current styling is open to improvement within the user's scope.
- [ ] Required artifact/build/dependency/privacy boundaries are respected.
- [ ] Required routes/viewports/themes/states are covered; excluded cases are explicit.
- [ ] No scope expansion into production, services, deployment, provider changes or unrelated files.

## Design-system uniformity audit

- [ ] **Typography:** defined roles for body, headings, controls, labels, metadata, code and special readouts; consistent role sizing/weight/line-height; native-size readability; no shrinking important information to fit.
- [ ] **Geometry:** shared spacing rhythm, gutters, alignment, radii, border widths, control heights and icon sizing; hit regions do not overlap; visual size and effective target size are distinguished.
- [ ] **Materials/color:** coherent panel, field, button, overlay and special-display surfaces; consistent depth/elevation and border treatment; theme counterparts retain semantic hierarchy.
- [ ] **States:** one recognizable language for hover, focus-visible, pressed, selected, disabled, busy, success and error; consistent component behavior; no duplicate or misleading focus/state signals.
- [ ] **Responsive rules:** intentional structural adaptations; one source of truth for sizes where practical; no contradictory CSS/JS sizing, one-off microtype fixes, disappearing essential information or breakpoint-only drift.
- [ ] **Exceptions:** unique send/action keys, gauges, brand marks or status displays use documented roles and fit the shared scale/material language. Uniformity does not mean making every control identical.
- [ ] **Implementation:** reuse existing tokens/components; identify dead overrides/markup and arbitrary values that obscure the system, distinguishing cleanup from visible defects.

## Visual and task audit

- [ ] Prose/form/data hierarchy; bounded reading width where appropriate; transcript/content and editor/control alignment.
- [ ] Adequate compact-height task context without unnecessary persistent chrome or dead input space.
- [ ] Meaningful metadata, provider labels and disclaimers remain readable; no misleading live/demo signals.
- [ ] Long text, multiline content, attachments, names, counts and translations wrap/truncate deliberately; full value is available where needed.
- [ ] Menus/dialogs expose choices while retaining context; viewport, header and draft boundaries; search, overflow hints and scrolling.
- [ ] Feedback appears near the action it explains and persists long enough to use; error messages provide recovery.
- [ ] Nonstandard controls reveal available gestures and direct-selection behavior, not merely their current value.
- [ ] Keyboard shortcuts and newline/submit conventions are discoverable; keyboard focus order follows the visual/task sequence.
- [ ] Primary action, disabled state and loading state are distinct; no fake operational affordances.

## Capture/state matrix

Use project equivalents, not chat-specific machinery for every UI:

- Resting/closed state and main reading/working surface.
- Open menu/dialog/popover and active selection; empty search results if applicable.
- Expanded details, worker/tool activity, pending/loading/streaming states where applicable.
- Filled input, multiline/long content, submission/result and cleared/disabled input.
- Success, validation failure, unavailable capability and recovery feedback.
- Reconnection, cancellation and interrupted tasks where applicable.
- Focus/hover/pressed states as relevant; identify capture pointer-hover leftovers instead of assuming stuck states.

Record exact image filenames, viewport dimensions, theme, state and source version in the evidence manifest. Inspect affected full-size states at every agreed target after the final edit, including desktop and mobile when in scope; do not invent an unsupported platform to satisfy this checklist. Do not infer legibility from downscaled contact sheets or CSS dimensions alone.

## Evidence discipline

- [ ] Distinguish native capture, source inference, reported parent tests and independently exercised behavior.
- [ ] No screenshot-only keyboard, real-touch, software-keyboard, contrast or accessibility certification.
- [ ] No clipping claim based solely on an intentionally scrolled top edge.
- [ ] Each finding names evidence, user impact, a scoped fix, confidence and uncertainty; identify taste/trade-offs.
- [ ] Report exact files inspected and omissions; report inaccessible inputs instead of silently substituting a summary.
