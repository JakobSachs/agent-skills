# planviz

Planviz turns a technical plan into one readable document that mixes prose with explanatory diagrams. The diagrams stay beside the claims they explain, and the finished document is a single HTML file without scripts that works offline when opened or shared.

## Agent skill and CLI

[`SKILL.md`](SKILL.md) is a portable agent skill named `presenting-plans`. It tells an agent when to present a plan visually, how to choose a diagram pattern, how to keep prose to captions, and how to use the JSON contract without inventing code or behavior. Copy or symlink this directory into an agent skills directory, and expose `scripts/planviz` on `PATH`:

```sh
ln -s "$PWD/scripts/planviz" ~/.local/bin/planviz
planviz build examples/architecture-review.json -o architecture-review.html
```

The bundled script uses Python 3.12 and the standard library, so no install or network is required.

## Build a document

Planviz has no third-party runtime dependencies. With Python 3.12 or newer, run from the project directory:

```sh
python3 -m planviz build examples/atomic-handoff.json -o atomic-handoff.html
```

If you have [uv](https://docs.astral.sh/uv/), `uv sync` installs the checked tooling and the `planviz` command:

```sh
uv sync
uv run planviz build examples/task-evidence.json -o task-evidence.html
uv run planviz build examples/architecture-review.json -o architecture-review.html
```

The CLI takes a JSON source and requires `-o`/`--output` followed by the HTML destination. It prints validation or I/O errors, exits nonzero, and leaves the previous output untouched when a build fails. The build needs no browser. The [atomic handoff](examples/atomic-handoff.html), [task evidence](examples/task-evidence.html) and [architecture review](examples/architecture-review.html) documents were produced from the JSON files beside them.

## A small plan

Save this as `story.json`, then run `python3 -m planviz build story.json -o story.html`:

```json
{
  "version": 1,
  "title": "A small release, safely",
  "summary": "The explanation and diagram travel together in one file.",
  "views": [
    {
      "id": "release-flow",
      "title": "From check to release",
      "layout": {"kind": "grid", "columns": 2},
      "items": [
        {"kind": "node", "id": "check", "title": "Run checks", "role": "client"},
        {"kind": "node", "id": "release", "title": "Publish release", "role": "durable"},
        {"kind": "edge", "id": "approved", "from": "check", "to": "release", "label": "checks pass"}
      ]
    }
  ],
  "sections": [
    {
      "id": "release-story",
      "heading": "Only publish a checked build",
      "blocks": [
        {"kind": "prose", "text": "First explain what the checks establish and what they do not."},
        {"kind": "diagram", "view": "release-flow"},
        {"kind": "takeaway", "text": "A passing check is the gate, not evidence that publication itself succeeded."}
      ]
    }
  ]
}
```

A plan has version `1`, a title, one or more views, and one or more ordered editorial sections. An optional `status` line above the title says what kind of document this is. Each section has an ID, optional heading, and ordered blocks. Use `prose`, `diagram`, `takeaway`, `evidence`, `depth` and `check` blocks to shape the reading; a diagram block places a declared view at that point.

- A `link` block (`label`, `view`, and `entity`) jumps to a diagram and highlights the named entity without requiring JavaScript.
- Optional `steps` outline related entities across views.
- A `depth` block (`label`, `text`) stays collapsed until the reader opens it.
- A `check` block states the observation that would disprove the plan.
- Blank lines in prose separate paragraphs.
- Lines starting with `- ` render as a list, including directly after a lead-in line.
- Evidence blocks state a claim, source, and status.

IDs are short identifiers beginning with a letter. JSON fields are strict: unknown fields, duplicate keys, and unresolved references are errors.

## Format the reading

Headings, prose, takeaways, and evidence claims support a small Markdown-like vocabulary without embedding HTML:

- `**important**` for strong emphasis.
- `` `kernel:session` `` for code and exact event names.
- `==cancel requested==` for a highlighted phrase.
- `{{warning:source head}}` for a semantic term.

A semantic term uses the same role family as diagram nodes: `kernel`, `extension`, `client`, `durable`, `ephemeral`, `boundary`, `warning`, or `neutral`. For example:

```text
A moved {{warning:source head}} returns to the {{extension:guest step}}.
```

The term also keeps a colored border and its words, so color is never the only signal. View titles, captions, SVG labels, and source notes are plain escaped text. Node bodies also honour `**strong**` and paired backticks: each backticked term renders as a code chip inside the box.

## Compose for readers

Choose a composition that makes the reasoning visible, not one that merely lists components. Use prose before a diagram to establish the question, then a takeaway or evidence block to interpret or qualify what it shows. Reuse an entity ID across views when it is the same thing, and keep its title, body, role, state, badge and code consistent. Width, ports and position may differ per view.

Diagram items are general SVG parts:

- `node`: title, optional body, role, state, optional `width` from 140 through 400, optional ports, optional explicit position, an optional short `badge` such as `202` or `S1`, and optional `code`.
- `edge`: source and target nodes, optional named ports, `straight`, `orthogonal`, `curve` or `branch` route, optional label and role. Arrows between facing boxes run level, and shift sideways when another box blocks the middle. A `branch` route drops from the source and turns into an indented target. Labels sit beside the arrow, clear of nodes and other labels.
- `group`: a frame around named member nodes with a title, role, and optional `code`.
- `note`: an anchored annotation with title, optional body, role, and offset.
- `stack`: a proportional vertical band with a title, explicit `at`, width and height, optional `code`, and one to eight segments carrying `label`, optional `detail`, `weight`, and `role`. Use it for cross-sections and interface/implementation mass diagrams.

Diagrams are light editorial schematics: white boxes with thin role-coloured borders on a flat pale panel, sentence-case labels and dashed seams. Only the dark deep-module box, pale green durable boxes and pale red warnings are filled. Badges mark short evidence, and state marks pair symbol with color. The same role family subtly colors terms in the surrounding prose.

Routed geometry is linted during the build. An edge that crosses a node, note, stack or group title, an arrow shorter than 24 units or pointing away from its border, overlapping nodes, and edge labels colliding with a node or each other all fail the build with the view and node or edge named.

Nodes, groups and stacks can bring the diagram down to the code that makes the claim concrete:

```json
"code": {
  "detail": "An own-log head mismatch exits this step attempt; the drive loop invokes the guest again.",
  "path": "crates/wk-driver/src/session.rs",
  "lines": "464-466",
  "language": "rust",
  "snippet": "Err(StoreError::HeadMismatch { session, .. }) if session == self.id => {\n    return Ok(true);\n}"
}
```

Use `diff` instead of `snippet` to show a unified diff excerpt, including hunk headers, context, and `+`/`-` lines. Diff rows show `+N`/`-M` counts in the “In the code” summary; expanded diffs style added and removed lines in green and red. Snippet and diff code receive built-in syntax highlighting for Rust, TypeScript/JavaScript, and JSON (plain text otherwise), all generated offline with escaped HTML tokens.

Entities with a code detail get a small `</>` mark on the diagram. Under the figure an “In the code” list shows each entity, file path, and line range. Opening a row reveals the description and escaped excerpt or diff and outlines the entity in the diagram, so the reader can move between the visual claim and its implementation detail. The code travels inside the HTML; reading the document needs no repository access.

For a vertical sequence, omit coordinates and use `"layout": {"kind": "grid", "columns": 1, "width": 360}` with a consistent node width. The renderer wraps all node text at the effective width, leaves room for group frames, and aligns connectors without hand-measured gaps. Set `indent` on a node to shift it right, which leaves a lane for the main arrow to pass a side branch. Nodes placed with the same explicit `y` share one height.

Explicit coordinates (`at`) suit geometry where placement carries meaning. Add `"compact": {"layout": ..., "items": ...}` to a view when the same nodes need a different arrangement on narrow screens. The compact variant must contain the same nodes and stacks and is shown below 980px; wider screens show the main layout. Without a compact variant, an intrinsically wide drawing keeps its horizontal pan cue at narrow sizes. The examples pair wide spatial compositions with single-column compact layouts.

Ground claims in their sources and label the status accurately. Distinguish a proposed contract from behavior observed or verified. The diagram explains reasoning; it does not replace evidence.

The complete Wasmkernel-derived examples are in [`examples/`](examples/). [`ARCHITECTURE-REVIEW.md`](ARCHITECTURE-REVIEW.md) adapts Matt Pocock's architecture-review report format into a quick guide and diagram-pattern prompt. The [design](DESIGN.md) records boundaries and acceptance criteria; [implementation plan](IMPLEMENTATION-PLAN.md) and [test requirements](test-requirements.md) record how the behavior is verified.

## Checks

```sh
uv sync
uv run ruff format --check planviz tests
uv run ruff check planviz tests
uv run mypy planviz
uv run lint-imports
uv run pytest --cov=planviz --cov-report=term-missing
```

The runtime uses only the Python standard library. Development checks use the pinned `uv.lock`.

### Visual checks

With a local Playwright installation reachable from Node and Chromium available, the optional visual harness rebuilds the examples and checks 16 viewports from 320x568 through 2560x1440. Pass `--document` to check a document you built as well:

```sh
node visual/check.cjs --screenshots screenshots --document story.html
```

Set `PLANVIZ_CHROMIUM` if Chromium is not on Playwright's default path and `NODE_PATH` if Playwright is installed outside the project. The harness checks document overflow, diagram scaling and minimum text size, node/label containment, offline requests, edge labels clear of nodes and titles, collapsed controls, absence of scripts, keyboard links/steps, and reduced motion. All example diagrams render at natural scale with no text below 12px across the matrix. A synthetic interaction fixture runs alongside the examples.
