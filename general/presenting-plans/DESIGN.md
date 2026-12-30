# planviz design

Status: approved direction from the design conversation, implemented in a standalone experiment at wasmkernel commit `24a16c7141c0965bdde63a033facfc7ddf6645b5` (2026-12-30). All implementation and evidence live in `.wt/planviz/`; no maintained checkout file changes.

## Goal and definition of done

`planviz` converts one declarative technical plan into one self-contained offline HTML editorial document. The reader should follow the argument from top to bottom through connected prose, diagrams, takeaways, and grounded evidence. Interaction helps trace a case; it is not needed to find the explanation.

The goal is met when the CLI builds both Wasmkernel-derived examples and an independently authored composition, a reader can distinguish the intended concepts on desktop and mobile without clipped labels or horizontal page overflow, text formatting connects terms to diagram roles, and failed input leaves no partial output.

## Scope and exclusions

Included: a portable JSON source format, a general-purpose SVG component vocabulary, deterministic layout and rendering, controlled textual emphasis, and a small local CLI.

Excluded: hosted operation, user accounts, multiplayer editing, a browser editor, arbitrary HTML/SVG/script in sources, a fixed catalog of diagram types, plugins, automatic graph optimization, deployment, and proprietary conversion.

## Acceptance criteria

| ID | Criterion | Observable evidence |
|---|---|---|
| planviz.AC1.1 | Strict versioned input becomes typed records; malformed JSON, duplicate keys, wrong types, unknown fields, invalid references, duplicate IDs, invalid roles/states, and over-limit data return actionable problems. | Parser tests inspect `Err` paths/messages; CLI returns exit 2 and writes no output. |
| planviz.AC1.2 | Input and output are bounded. Reads stop past 250000 bytes, text is bounded and checked for control characters/surrogates, item/view/block/section/step counts are bounded, and rendered HTML is capped at 2000000 bytes. | Named boundary tests and property runs on valid plans. |
| planviz.AC2.1 | Layout works for automatic gridded flow and explicit coordinates. Effective node widths cap wrapped text, all text is retained, and groups/notes share the geometry used by rendering. | Layout tests cover grid caps, explicit width, wrapped words, group padding, note bodies, and shared bounds. |
| planviz.AC2.2 | Edges connect real boundaries or named ports, use deterministic straight/orthogonal/curve/branch routes, and labels wrap inside the SVG viewBox. Components paint groups behind edges and nodes. | Geometry assertions and rendered-order checks; browser BBox inspection. |
| planviz.AC2.3 | Invalid or oversized computed geometry returns `Err`, never silently clips or mutates authored positions. | Oversize layout regression. |
| planviz.AC3.1 | Renderer produces one standalone HTML page with inline CSS and SVG, no scripts, no network runtime, and a restrictive CSP. All authored text is escaped; inline formatting emits only declared tags. | Static output checks, injection examples, Hypothesis formatting property, offline browser requests check. |
| planviz.AC3.2 | Documents mix prose and visuals with leading summary, strong/code/highlight formatting, role-colored terms, takeaways, evidence, and collapsed interaction controls after the document. | Example source assertions and inspected desktop/mobile screenshots. |
| planviz.AC3.3 | Links and steps use valid semantic IDs, repeated views receive unique SVG IDs, and keyboard/offline interactions outline the named entities without JavaScript. | Browser keyboard check plus unique-ID regression/property. |
| planviz.AC4.1 | CLI reads UTF-8, calls the pure build core, returns typed problems, and atomically replaces the output only on success. Rebuilds from the same source are byte-identical. | CLI tests for success/failure/determinism/limits and explicit cleanup. |
| planviz.AC4.2 | The project has reproducible developer tooling: locked `uv` environment, Ruff format/lint, strict mypy, pytest + Hypothesis, import-linter layers, and coverage report. | Commands and fresh results recorded below. |
| planviz.AC5.1 | Two genuinely different Wasmkernel plans explain the atomic cross-log commit/retry distinction and the parent-request versus worker-evidence distinction, with source paths and planned-contract status. | Tracked source excerpts and rendered examples. |
| planviz.AC5.2 | Visual legibility from 320px phones to desktop: first screen is summary plus prose, diagrams remain at readable natural scale without pane overflow, labels stay inside bounds, and controls do not crowd the opening. | `visual/check.cjs` across 16 viewport sizes plus screenshots and DOM measurements. |

## Architecture and boundaries

The module boundary separates pure decisions from the file-writing shell. Jakob's standing preference forbids code comments, so file classifications live here rather than in source comments.

| Path | Classification | Responsibility |
|---|---|---|
| `planviz/domain.py` | Type-only definitions | Frozen slotted records, enums, typed IDs, `Ok`/`Err` result union. No I/O. |
| `planviz/markup.py` | Functional Core | Safe inline token rendering and plain-text label extraction. |
| `planviz/metrics.py` | Functional Core | Glyph advance tables for text measurement without a rasterizer. |
| `planviz/parse.py` | Functional Core | JSON boundary parsing and validation into domain records. Returns `Result[Plan]`. |
| `planviz/layout.py` | Functional Core | Text wrapping, boxes, ports, routing, bounds, and `Result[ViewGeometry]`. |
| `planviz/highlight.py` | Functional Core | Escaped syntax highlighting for code excerpts and unified diffs. |
| `planviz/render.py` | Functional Core | Deterministic SVG and HTML generation from typed plans and geometry. |
| `planviz/__init__.py` | Functional Core facade | Composes parse and render as `build_document(source) -> Result[str]`. |
| `planviz/cli.py` | Imperative Shell | Filesystem reads, atomic writes, error printing, exit status. No layout or validation policy. |
| `planviz/__main__.py` | Imperative Shell launcher | Runs the CLI entrypoint. |
| `tests/` | Test code, exempt | Named examples, regressions, properties, CLI integration. |

Dependency direction is enforced by `import-linter`: `cli -> render -> layout -> highlight -> parse -> markup -> metrics -> domain`, with `__init__` as a narrow facade. `parse` consumes JSON scalars without leaking dictionaries into the rest of the core. `layout` computes every box used by itself for bounds and by `render` for drawing, avoiding two copies of geometry.

### Public calls

```python
parse_plan(source: str) -> Result[Plan]
render_plan(plan: Plan) -> Result[str]
build_document(source: str) -> Result[str]
build_file(source_path: Path, output_path: Path) -> Result[str]
main(argv: list[str] | None = None) -> int
```

Expected failures are values (`Err` with one or more `Problem(path, message)`) until the CLI edge converts them to stderr and exit 2. Infrastructure write failures are returned by the shell; the process never starts.

## Source contract: version 1 JSON

Top-level keys: `version` (integer 1), `title`, optional `status` up to 120 characters, optional `summary`, optional `source_note`, `views`, `sections`, optional `steps`. Unknown keys are errors.

Views have `id`, `title`, optional `summary`, optional `layout` (`kind: grid`, columns 1-5, gap 8-100, width 360-1800; grid cells must be at least 270 units wide), and `items`. A view may also have `compact`, with its own `layout` and `items` for viewports below 980px. A compact variant must contain the same nodes with the same title, body, role, state, badge and code, and the same stacks with the same segments, dimensions, role and code, but may arrange hubs, groups, notes, and edges differently. Items are records discriminated by `kind`:

- `node`: `id`, `title`, optional `body` with paired backtick code and `**strong**`, role, state, optional `width` 140-400, optional `ports`, optional `at`, optional `indent` 0-160 (grid placement only), optional `badge` up to 12 single-line characters, optional `code`.
- `edge`: `id`, `from`, `to`, optional `from_port`/`to_port`, `route`, optional `label`, optional role.
- `group`: `id`, `title`, `members`, optional role, optional `code`. Groups take geometry from members.
- `note`: `id`, `title`, optional `body`, `target`, optional `offset`, optional role.
- `stack`: `id`, optional caption `title`, optional `role`, explicit `at`, `width` 140-500 (default 280), `height` 100-420 (default 220), optional `code`, and 1-8 `segments`. Each segment has `label`, optional `detail`, `weight` 0.2-12, and optional `role`. Segment heights are proportional to weight and the layout rejects any segment too short for its wrapped label and detail.

A `code` detail has optional inline `detail`, required single-line `path`, optional `lines` as a number or range, optional `language` (default `text`), optional `snippet` up to 4000 characters, and optional unified `diff` up to 12000 characters. At least one of `snippet` or `diff` is required. Code details are copied into the offline document; there is no filesystem or network lookup at read time. Snippets and diff content receive built-in, escaped syntax highlighting on a light paper code panel for Rust, TypeScript/JavaScript, and JSON with a plain-text fallback.

Roles are `kernel`, `extension`, `client`, `durable`, `ephemeral`, `boundary`, `warning`, `neutral`. Node states are `normal`, `planned`, `active`, `complete`, `pending`, `failed`, `uncertain`. Routes are `straight`, `orthogonal`, `curve`, `branch`. Port sides are `left`, `right`, `top`, `bottom` and default to `right`.

An entity may occur in several views, where title, body, role, state, badge and code must agree; width, ports, indent and position belong to each layout. A port is a named attachment on a fixed side; its position is distributed among ports sharing that side. An edge without a named port runs level between facing boxes through the centre of their shared span, or through the widest clear lane when another box blocks the centre. An orthogonal edge that would cross a box tries the other pair of sides. A `branch` edge drops from the source's left lane and turns into the left side of an indented target.

Editorial sections have `id`, optional `heading`, and ordered `blocks`: `prose`, `diagram`, `link`, `takeaway`, `evidence`, `depth`, `check`. A `depth` block has a `label` up to 90 characters and `text` up to 1500, collapsed by default. A `check` block holds the disproving check. Every declared view must be placed by a diagram or link block.

## Editorial and visual language

The renderer owns palette, typography, spacing, semantic role colors, state borders, SVG markers, responsive fitting, and interaction behavior. Authors choose what to claim, the evidence status, semantic roles/states, composition and order. This keeps documents visibly related without forcing one diagram template.

- Stone-paper page with light bordered candidate cards, serif headings, concise sans prose and monospace only for code and file paths. This adapts the editorial report style of Matt Pocock's `improve-codebase-architecture` skill instead of using a dark dashboard palette. A small `2 / 4` beside each heading shows how much remains.
- Prose uses a 16px measure of at most 73ch. Section headings separate the argument. Takeaways are larger serif lines without a box; tinted panels are reserved for evidence and disproving checks, which carry their label in words. `depth` blocks and code details share one disclosure row style.
- Emphasis vocabulary is text-only: `**strong**`, `` `code` ``, `==mark==`, and `{{role:term}}`. Unknown markup is shown literally rather than executed. Formatting applies to headings, prose, takeaways, depth text, checks and evidence claims; node bodies accept only strong and code. Consecutive `- ` lines render as a list. Inline code up to 27 characters never breaks across lines. View captions, other SVG strings, status and source notes are escaped plain text.
- Role terms use a restrained tint and colored bottom border with readable words, matching diagram role accents without pill-heavy decoration or relying on color alone.
- Diagrams sit on a flat pale panel that spans the card. Each figure has a quiet `Figure n`, a direct title, and its explanatory summary above the panel. Nodes are white boxes with thin role-coloured borders, 14px bold sentence-case titles and 13px sans bodies. `kernel` nodes use a dark fill as deep modules; only `durable` and `warning` carry a pale tint. Code terms inside a node keep the prose chip on every role. Groups use dashed seam outlines, warning edges use red dashes, and notes use pale amber. Badges are small outlined tags; state marks pair symbol with color.
- Entities with a code detail carry a small `</>` mark on the plate. Beneath the figure, an “In the code” list shows the entity title, a `Proposed` label for sketches, file path and line range. Expanding a row reveals the plain-language detail, highlighted code excerpt or unified diff, and for diffs the added/removed line counts (`+N`/`-M`) in the summary. Excerpts drop shared leading indentation for display; the JSON keeps the exact bytes. Opening the row also outlines that entity in the diagram. `</>` on a group points to the batch-level rule, while node marks point to their concrete call sites.
- Diagrams are authored twice only when composition must change: wide pages use spatial lanes, aligned phases, and side-by-side comparisons; compact pages use the same entities in a single readable column. The 980px CSS breakpoint swaps the prepared SVG without JavaScript. A view with no compact variant keeps the intrinsic wide drawing and horizontal pan cue when needed. Port labels, edge labels, group titles, stack labels/details, and note bodies all contribute to the computed viewBox.
- Narrow sequences use automatic single-column flow with a shared `width`. The renderer wraps every title/body word at the node's effective width, balances the lines, and keeps separators such as `·` at line ends. Nodes sharing a top edge share a height and title baseline. Diagram text is 12px or larger, and compact figures may grow to 1.25 times their natural size on wider phones. Explicitly positioned drawings remain fixed within each variant and are never silently reflowed.
- Contents and steps live in a closed disclosure after the document. Cross-links are real anchors. There is no JavaScript: per-document CSS rules using `:has()`, `:target` and radio inputs outline entities. A browser without `:has()` still shows every figure, excerpt and link, without the outline. Reduced motion disables smooth scrolling. The HTML includes a CSP that permits inline styles only.

## Examples

1. `examples/atomic-handoff.json` uses wasmkernel `docs/PLAN.md` at baseline `24a16c7` (`kernel:session`, `Session loop` step 5). It names concrete records and values: `step-started` (`source A · step 3`), `effect-started` (`send-1`), `effect-ended` (`ok {seq: 12}`), and destination `input` (`B logs "run tests"`). All four sit inside one commit, then two conflict panels show the different return targets (`YES` and `NO` guest calls) and replacement work. Code details point to the same baseline’s `session.rs` step call, write-loop mismatch branches and `plan.rs` write batching. It distinguishes planned contract from test evidence.
2. `examples/task-evidence.json` uses `docs/implementation-plans/2026-12-29-native-session-web/PLAN.md` and `HTTP.md` at the same baseline. Its concrete path is `Cancel task t-42`: the parent records the request (`202`, `seq 14`), binding and coordinator route cancel to the worker, and the worker log records `session-cancelled` (`own log`). Code details connect those claims to the baseline log-owned terminal event plus uncommitted working-tree diff excerpts adding the task-action endpoint (`+44 -0`) and event-lineage filter (`+3 -1`). The compact view keeps the same four entities in one reading column. The task binding and coordinator remain labelled as proposed contracts, and the working-tree diffs are not claimed as shipped.
3. `examples/architecture-review.json` adapts the architecture-review structure from Matt Pocock's `improve-codebase-architecture` skill and [`ARCHITECTURE-REVIEW.md`](ARCHITECTURE-REVIEW.md), with a deeper evidence layer. It presents three Wasmkernel deepening candidates: session command intake (graph collapse), task lineage (four-layer cross-section to one ledger) and session timeline reads (wide interface/implementation mass diagram to a thin interface). Each carries strength, files, problem, solution, wins, a preserving risk, and real current-code excerpts. The after diagrams are explicit proposals.

All examples were composed through the public JSON contract; there are no fixture branches in the renderer.

## Tooling and verification choices

Python 3.12 or newer with `uv`, a committed lockfile, Ruff formatting/lint, strict mypy over the source package, pytest, Hypothesis for text/escaping/determinism invariants, import-linter for core layer direction, and `pytest-cov` for line/branch inspection. Runtime needs only the standard library, so `python3 -m planviz` also works from a source directory without installation. Pydantic was rejected as a runtime dependency for this small offline CLI; the boundary parser validates strictly into frozen records instead. The previous untyped dictionary renderer was replaced after a skill-driven review found weak boundaries and incomplete tests.

## Trade-offs and limits

- Text wrapping uses a built-in table of Noto Sans advance widths because no font rasterizer runs during the build. Narrower system fonts leave slack; a noticeably wider font such as DejaVu Sans eats into the box padding.
- Authored geometry adapts only when the view declares a compact variant; the two variants must share all node definitions but may change positions, grouping, and edge routes. A plan that needs a different claim, not just a different arrangement, still needs separate views.
- The geometry linter rejects overlaps and crossings, but resolving them is the author's responsibility; the library does not solve general graph layout.
- Readability limits are enforced before rendering: wide diagrams may be at most 845 units wide and compact diagrams at most 272 units wide. Wider geometry fails with a view path so desktop or 320px mobile text is never scaled below its full size.
- Code excerpts are copied from one baseline and can age if the code moves; each carries its path and line range so a reader can recheck it. No automatic source sync is attempted.
- Browser evidence covers the installed Chromium on Linux across 16 viewports from 320x568 through 2560x1440, including reduced-motion keyboard interaction and code-detail focus. Other browsers and operating systems remain unverified.
