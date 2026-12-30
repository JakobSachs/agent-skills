# UI council checklist and rubric

Adapt to the project contract and mark nonapplicable items with a reason. Constraint compliance is separate from quality scores; ticking a box earns no score.

## Six scored axes

Give one consolidated /10 score per axis across the agreed views, themes and states, with a short rationale naming the weak cases. Use decimals when useful. Missing evidence is a limitation, not a reason to invent a number.

- [Character & art direction](dimensions/character-art-direction.md)
- [Composition & use of space](dimensions/composition-use-of-space.md)
- [Typography & legibility](dimensions/typography-legibility.md)
- [Interaction & state clarity](dimensions/interaction-state-clarity.md)
- [Everyday usability & flow](dimensions/everyday-usability-flow.md)
- [Coherence & craft](dimensions/coherence-craft.md)

Read each guide's questions and evidence limits before scoring.

Anchors: 1-3 seriously compromised; 4-6 substantial weaknesses; 7 functional with meaningful rough edges; 8 strong with concrete refinements; 9 excellent, no material weakness in the reviewed scope; 10 exceptional. Don't invent findings to justify a low score or omit them to justify a high one.

## Design-first critique

Before listing defects, state the primary journeys and assess the whole experience. Answer three unscored prompts: **Signature** (what gives it a distinctive identity), **Strongest opportunity** (the single change that would help most) and **Lived-in test** (would the major views stay pleasant and efficient in daily use, and why). Propose a coherent direction across views rather than isolated polish, say what works, and prioritize by frequency and impact.

Common failures:
- **Generic or flat:** could this UI belong to another product? Do redundant cards, borders and equal-weight treatments bury the focal point?
- **Colored edges:** does a colored border communicate state or merely decorate the card?
- **Cognitive load:** what must the user scan, remember or reconstruct for the next common action?
- **Unnecessary UI:** what does each prominent label, icon, header, footer and status communicate or enable? Should it be persistent, contextual or absent? Flag decoration that takes persistent space, but don't hide actionable errors, important status or recovery in transient pop-ups.
- **Text as default:** would grouping, position, familiar icons, progressive disclosure or direct interaction say it better? Keep useful text, essential information, accessibility (including accessible names) and essential context.

## Project constraints

- [ ] Intended task, audience and primary content stay central.
- [ ] Agreed visual direction and named controls are respected; incidental styling may change within the user's scope.
- [ ] Artifact, build, dependency and privacy boundaries are respected.
- [ ] Required routes, viewports, themes and states are covered, exclusions explicit.
- [ ] No drift into production, services, deployment, provider changes or unrelated files.

## Design-system uniformity

- [ ] **Typography:** defined roles for body, headings, controls, labels, metadata and code, with consistent size, weight and line height. Important information isn't shrunk to fit.
- [ ] **Geometry:** shared spacing rhythm, alignment, radii, borders, control heights and icon sizes. Hit regions don't overlap.
- [ ] **Materials and color:** coherent surfaces, elevation and borders; theme counterparts keep the same hierarchy.
- [ ] **States:** one recognizable language for hover, focus, pressed, selected, disabled, busy, success and error.
- [ ] **Responsive rules:** deliberate structural adaptation, with no contradictory CSS/JS sizing, one-off microtype fixes or essential information disappearing.
- [ ] **Exceptions:** unique keys, gauges, brand marks or status displays have documented roles and fit the shared scale. Uniformity doesn't mean identical controls.
- [ ] **Implementation:** existing tokens and components are reused; dead overrides and arbitrary values are noted, with cleanup separate from visible defects.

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

Record filename, viewport, theme, state and source version in the manifest. Check changed views at full size after the final edit.

## Evidence discipline

- [ ] Native capture, source inference, coordinator-reported tests and exercised behavior are labeled as such.
- [ ] No keyboard, real-touch, software-keyboard, contrast, screen-reader or other accessibility claims from screenshots or source alone, and no clipping claims from an intentionally scrolled edge.
- [ ] Each finding names its evidence, user impact, a scoped fix, confidence, and whether it is taste.
- [ ] Inspected files and omissions are listed.
