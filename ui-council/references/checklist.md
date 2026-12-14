# UI council checklist and rubric

Adapt to the actual project contract and mark nonapplicable items with a reason. Constraint compliance is separate from quality scores; ticking a box earns no score.

## Six scored axes

Give one consolidated /10 score per axis across the agreed views, themes and states, with a short rationale and the weak cases named. Use decimals when useful. Missing evidence is a limitation, not a reason to invent a number.

| Axis | Question |
|---|---|
| Character & art direction | Is the character distinctive and appropriate to the product, audience and tasks? |
| Composition & use of space | Do whole-screen hierarchy, proportions and spatial relationships support the primary content? |
| Typography & legibility | Are text and its roles readable at native size across the agreed views? |
| Interaction & state clarity | Are actions, states, feedback and recovery understandable? |
| Everyday usability & flow | Do major daily tasks take sensible effort, with information shown when it is needed? |
| Coherence & craft | Does a consistent, carefully resolved system span views and states, including purposeful exceptions? |

The [reviewer brief](reviewer-brief.md) links the questions and evidence limits for each axis.

Anchors: 1-3 seriously compromised; 4-6 substantial weaknesses; 7 functional with meaningful rough edges; 8 strong with concrete refinements; 9 excellent, no material weakness in the reviewed scope; 10 exceptional. Don't invent findings to justify a low score or omit them to justify a high one.

## Design-first critique

Before listing defects, state the primary journeys and assess the experience as a whole. Answer three unscored prompts: **Signature** (what gives it a distinctive identity), **Strongest opportunity** (the single change that would help most) and **Lived-in test** (would the major views stay pleasant and efficient in daily use). Propose a coherent direction across views rather than isolated polish, say what works, and prioritize by frequency and impact.

Watch for these common failures:
- **Generic or flat:** could this UI belong to another product? Do redundant cards, borders and equal-weight treatments bury the focal point?
- **Fingernail cards:** cards with a thick colored left or top edge, a common AI default. Ask whether the accent communicates something or just decorates. A watchlist item, not a ban.
- **Cognitive load:** what must the user scan, remember or reconstruct for the next common action?
- **Unnecessary UI:** for each prominent label, icon, header, footer and status, what does it communicate or enable? Flag decoration that takes persistent space.
- **Text as default:** would grouping, position, familiar icons, progressive disclosure or direct interaction say it better? Keep useful text, accessible names and essential context.
- **Persistent versus contextual:** does this message need to be always visible? Don't hide actionable errors, important status or recovery in transient pop-ups.

## Project constraints

- [ ] Intended task, audience and primary content stay central.
- [ ] Agreed visual direction and named controls are respected; incidental styling is open to change within the user's scope.
- [ ] Artifact, build, dependency and privacy boundaries are respected.
- [ ] Required routes, viewports, themes and states are covered; exclusions are explicit.
- [ ] No drift into production, services, deployment, provider changes or unrelated files.

## Design-system uniformity

- [ ] **Typography:** defined roles for body, headings, controls, labels, metadata and code, with consistent size, weight and line height. Important information isn't shrunk to fit.
- [ ] **Geometry:** shared spacing rhythm, alignment, radii, borders, control heights and icon sizes. Hit regions don't overlap.
- [ ] **Materials and color:** coherent surfaces, elevation and borders, with theme counterparts keeping the same hierarchy.
- [ ] **States:** one recognizable language for hover, focus, pressed, selected, disabled, busy, success and error.
- [ ] **Responsive rules:** deliberate structural adaptation, with no contradictory CSS/JS sizing, one-off microtype fixes or essential information disappearing.
- [ ] **Exceptions:** unique keys, gauges, brand marks or status displays have documented roles and fit the shared scale. Uniformity doesn't mean identical controls.
- [ ] **Implementation:** existing tokens and components are reused; note dead overrides and arbitrary values, separating cleanup from visible defects.

## Task audit

- [ ] Content, form and data hierarchy; sensible reading width; aligned content and controls.
- [ ] Compact heights keep task context without dead space or permanent chrome.
- [ ] Long text, attachments, names and counts wrap or truncate deliberately, with the full value reachable.
- [ ] Menus and dialogs keep context and fit the viewport.
- [ ] Feedback appears near the action and lasts long enough to use; errors say how to recover.
- [ ] Unusual controls show their gestures and available choices, not just the current value.
- [ ] Shortcuts and submit conventions are discoverable; focus order follows the task.
- [ ] Primary, disabled and loading states are distinct, with no fake affordances.

## States to capture

Use project equivalents: resting view and main surface; open menu or dialog; expanded details and pending or streaming work; filled, long and multiline input and its result; success, validation failure and recovery; interrupted or reconnecting tasks; focus, hover and pressed states (don't mistake pointer-hover leftovers for stuck states).

Record filename, viewport, theme, state and source version in the manifest, and check changed views at full size after the final edit.

## Evidence discipline

- [ ] Native capture, source inference, parent-reported tests and exercised behavior are labeled as such.
- [ ] No keyboard, touch, contrast or accessibility claims from screenshots alone, and no clipping claims from an intentionally scrolled edge.
- [ ] Each finding names its evidence, user impact, a scoped fix, confidence, and whether it is taste.
- [ ] Inspected files and omissions are listed.
