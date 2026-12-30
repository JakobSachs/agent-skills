from __future__ import annotations

import json
import re
from pathlib import Path

from planviz import build_document
from planviz.domain import Err, Ok, Plan
from planviz.layout import label_box, layout_view
from planviz.parse import parse_plan
from tests.support import plan_dict, plan_source

ROOT = Path(__file__).resolve().parents[1]


def rendered(source: str) -> str:
    result = build_document(source)
    assert isinstance(result, Ok), result
    return result.value


def parsed(source: str) -> Plan:
    result = parse_plan(source)
    assert isinstance(result, Ok), result
    return result.value


def test_examples_render_self_contained_documents() -> None:
    for name in ("atomic-handoff", "task-evidence", "architecture-review"):
        source = (ROOT / "examples" / f"{name}.json").read_text(encoding="utf-8")
        page = rendered(source)
        assert page.startswith("<!doctype html>")
        assert "Content-Security-Policy" in page
        assert "fetch(" not in page
        assert "XMLHttpRequest" not in page
        assert "WebSocket" not in page
        assert "<script" not in page
        assert "script-src" not in page
        assert "<link " not in page
        assert "<img " not in page
        assert "https://" not in page


def test_group_note_geometry_fits_viewbox_and_paints_in_order() -> None:
    source = plan_source(
        [
            {"kind": "node", "id": "actor", "title": "Actor", "body": "Starts the operation.", "at": {"x": 0, "y": 0}},
            {"kind": "node", "id": "peer", "title": "Peer", "body": "Receives the operation.", "at": {"x": 260, "y": 0}},
            {"kind": "group", "id": "boundary", "title": "Negative padded group", "members": ["actor", "peer"]},
            {"kind": "edge", "id": "flow", "from": "actor", "to": "peer", "route": "straight", "label": "durable flow"},
            {
                "kind": "note",
                "id": "evidence",
                "title": "Evidence note",
                "body": "This longer note explains why the observed result is limited.",
                "target": "actor",
                "offset": {"x": 240, "y": 0},
            },
        ]
    )
    page = rendered(source)
    svg = re.search(r'<svg viewBox="([^"]+)"', page)
    assert svg is not None
    min_x, min_y, width, height = map(float, svg.group(1).split())
    right = min_x + width
    bottom = min_y + height
    group = re.search(r'class="group role-neutral" x="(-?[0-9.]+)" y="(-?[0-9.]+)" width="([0-9.]+)" height="([0-9.]+)"', page)
    assert group is not None
    gx, gy, gw, gh = map(float, group.groups())
    assert gx <= 0
    assert gy <= 0
    assert gx + gw >= 440
    assert gy + gh >= 80
    assert min_x <= gx and min_y <= gy and gx + gw <= right and gy + gh <= bottom
    note = re.search(r'class="note role-neutral" x="([0-9.]+)" y="([0-9.]+)" width="([0-9.]+)" height="([0-9.]+)"', page)
    assert note is not None
    nx, ny, nw, nh = map(float, note.groups())
    assert min_x <= nx and min_y <= ny and nx + nw <= right and ny + nh <= bottom
    assert "This longer note explains" in page
    assert "why the observed result is" in page
    group_at = page.index('class="group role-neutral"')
    edge_at = page.index('class="edge role-neutral"')
    entity_at = page.index('class="entity role-neutral state-')
    assert group_at < edge_at < entity_at


def test_automatic_edges_end_on_node_boundaries() -> None:
    plan = parsed(
        plan_source(
            [
                {"kind": "node", "id": "above", "title": "Above", "at": {"x": 40, "y": 30}},
                {"kind": "node", "id": "below", "title": "Below", "at": {"x": 40, "y": 230}},
                {"kind": "edge", "id": "down", "from": "above", "to": "below", "route": "straight"},
            ]
        )
    )
    geometry = layout_view(plan.views[0])
    assert isinstance(geometry, Ok)
    assert geometry.value.edges[0].path == "M 130 112 L 130 230"


def test_node_width_override_wraps_all_text_and_auto_grid_caps_effective_width() -> None:
    body = "one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen endword"
    plan = parsed(
        plan_source(
            [
                {"kind": "node", "id": "narrow", "title": "Wrapped entity", "body": body, "width": 160},
                {"kind": "node", "id": "wide", "title": "Capped entity", "body": body, "width": 400},
                {"kind": "edge", "id": "e", "from": "narrow", "to": "wide"},
            ],
            layout={"kind": "grid", "columns": 1, "width": 360},
        )
    )
    page = rendered(
        json.dumps(
            plan_dict(
                [
                    {"kind": "node", "id": "narrow", "title": "Wrapped entity", "body": body, "width": 160},
                    {"kind": "node", "id": "wide", "title": "Capped entity", "body": body, "width": 400},
                    {"kind": "edge", "id": "e", "from": "narrow", "to": "wide"},
                ],
                layout={"kind": "grid", "columns": 1, "width": 360},
            )
        )
    )
    assert 'width="160"' in page
    assert 'width="288"' in page
    assert page.count("endword") == 2
    assert "…" not in page
    narrow_markup = page.split('data-entity="narrow"', 1)[1].split('data-entity="wide"', 1)[0]
    narrow_lines = re.findall(r'class="node-body"[^>]*>.*?</text>', narrow_markup, re.DOTALL)
    line_count = len({match for match in re.findall(r'<tspan x="[\d.]+" y="([\d.]+)">', " ".join(narrow_lines))})
    assert line_count > 2
    geometry = layout_view(plan.views[0])
    assert isinstance(geometry, Ok)
    boxes = {node.item.id: node.box for node in geometry.value.nodes}
    assert boxes["narrow"].width == 160
    assert boxes["wide"].width == 288


def test_ports_are_positioned_within_their_own_side() -> None:
    source = plan_source(
        [
            {
                "kind": "node",
                "id": "a",
                "title": "A",
                "at": {"x": 40, "y": 40},
                "ports": [{"id": "left", "side": "left"}, {"id": "r1", "side": "right"}, {"id": "r2"}],
            },
            {"kind": "node", "id": "b", "title": "B", "at": {"x": 300, "y": 40}, "ports": [{"id": "in", "side": "left"}]},
            {"kind": "edge", "id": "e", "from": "a", "to": "b", "from_port": "r1", "to_port": "in", "route": "straight"},
        ]
    )
    page = rendered(source)
    circles = re.findall(r'<circle class="port" cx="([0-9.]+)" cy="([0-9.]+)"', page)
    assert ("40", "81") in circles
    assert ("220", "67.33") in circles
    assert ("220", "94.67") in circles
    assert "M 220 67.33 L 300 81" in page


def test_long_edge_label_wraps_inside_computed_canvas() -> None:
    label = "this long explanation label wraps into lines without disappearing at the boundary"
    plan = parsed(
        plan_source(
            [
                {"kind": "node", "id": "a", "title": "A", "at": {"x": 40, "y": 40}},
                {"kind": "node", "id": "b", "title": "B", "at": {"x": 300, "y": 40}},
                {"kind": "edge", "id": "e", "from": "a", "to": "b", "route": "straight", "label": label},
            ]
        )
    )
    geometry = layout_view(plan.views[0])
    assert isinstance(geometry, Ok)
    edge = geometry.value.edges[0]
    assert len(edge.label_lines) > 1
    box = label_box(edge)
    assert box is not None
    assert geometry.value.min_x <= box.x and box.right <= geometry.value.min_x + geometry.value.width
    assert geometry.value.min_y <= box.y and box.bottom <= geometry.value.min_y + geometry.value.height
    page = rendered(
        plan_source(
            [
                {"kind": "node", "id": "a", "title": "A", "at": {"x": 40, "y": 40}},
                {"kind": "node", "id": "b", "title": "B", "at": {"x": 300, "y": 40}},
                {"kind": "edge", "id": "e", "from": "a", "to": "b", "route": "straight", "label": label},
            ]
        )
    )
    assert page.count("<tspan") > 1
    assert "disappearing" in page


def test_code_details_escape_code_and_keep_markup_safe() -> None:
    source = plan_source(
        [
            {
                "kind": "node",
                "id": "worker",
                "title": "Worker",
                "role": "warning",
                "code": {
                    "detail": "Uses **strong** and `cancel`.",
                    "path": "src/worker.rs",
                    "lines": "10-12",
                    "language": "rust",
                    "snippet": 'if cancel {\n    write("<script>alert(1)</script>");\n}',
                },
            },
            {"kind": "group", "id": "zone", "title": "Zone", "members": ["worker"], "code": {"path": "src/zone.rs", "snippet": "zone();"}},
        ]
    )
    page = rendered(source)
    assert 'class="figure-code"' in page
    assert "In the code" in page
    assert 'class="code-detail disclosure"' in page
    assert 'data-entity="worker"' in page
    assert 'data-code="true"' in page
    assert 'class="language-rust"' in page
    assert 'class="code-detail disclosure" data-entity="zone"' in page
    assert page.count('class="code-mark"') == 2
    assert "<strong>strong</strong>" in page
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in page
    assert "<script>alert" not in page


def test_code_diff_renders_added_removed_and_syntax_tokens() -> None:
    source = plan_source(
        [
            {
                "kind": "node",
                "id": "worker",
                "title": "Worker",
                "code": {
                    "detail": "Adds a route and drops the old check.",
                    "path": "src/lib.rs",
                    "language": "rust",
                    "diff": "@@ -1,2 +1,2 @@\n fn old() {}\n-    let visible = false;\n+    let visible = true; // <script>alert(1)</script>",
                },
            }
        ]
    )
    page = rendered(source)
    assert "code-stats" in page and "+1" in page and "-1" in page
    assert 'class="diff-hunk"' in page
    assert 'class="diff-line diff-removed"' in page
    assert 'class="diff-line diff-added"' in page
    assert '<span class="tok-keyword">let</span>' in page
    assert '<span class="tok-comment">// &lt;script&gt;alert(1)&lt;/script&gt;</span>' in page
    assert 'class="code-diff"' in page
    assert "<script>alert" not in page


def test_examples_render_wide_and_compact_variants_with_unique_ids() -> None:
    for name in ("atomic-handoff", "task-evidence", "architecture-review"):
        page = rendered((ROOT / "examples" / f"{name}.json").read_text(encoding="utf-8"))
        assert page.count('class="canvas wide-canvas') >= 1
        assert page.count('class="canvas compact-canvas') >= 1
        assert 'class="node-badge"' in page
        assert 'class="entity role-' in page
        ids = re.findall(r'\bid="([^"]+)"', page)
        assert len(ids) == len(set(ids))


def test_reused_view_gets_unique_occurrence_ids() -> None:
    data = plan_dict([{"kind": "node", "id": "x", "title": "Entity"}])
    data["sections"][0]["blocks"] = [{"kind": "diagram", "view": "main"}, {"kind": "diagram", "view": "main"}]
    page = rendered(json.dumps(data))
    ids = re.findall(r'\bid="([^"]+)"', page)
    assert len(ids) == len(set(ids))
    assert 'id="view-main-2"' in page


def test_document_starts_with_prose_and_controls_are_collapsed() -> None:
    page = rendered(plan_source([{"kind": "node", "id": "x", "title": "Entity"}]))
    assert page.index("<h1>Test plan</h1>") < page.index("<h2>Read first</h2>")
    assert page.index("<h2>Read first</h2>") < page.index("<p>A paragraph.</p>")
    assert page.index("<p>A paragraph.</p>") < page.index('<details class="explore">')
    assert "complete without interaction" not in page


def test_inline_formatting_is_safe_and_navigation_is_plain() -> None:
    data = plan_dict([{"kind": "node", "id": "x", "title": "Entity"}])
    data["sections"][0]["heading"] = "Read `202` first"
    data["sections"][0]["blocks"][0]["text"] = "**Bold** and `code` with ==highlight== and {{warning:a risk}} plus <script> and {{bogus:x}}."
    data["sections"][0]["blocks"][-1]["text"] = "Keep **this**."
    page = rendered(json.dumps(data))
    assert "<strong>Bold</strong>" in page
    assert "<code>code</code>" in page
    assert "<mark>highlight</mark>" in page
    assert 'class="term role-warning">a risk</span>' in page
    assert "&lt;script&gt;" in page
    assert "{{bogus:x}}" in page
    assert "<h2>Read <code>202</code> first</h2>" in page
    assert '<a href="#section-intro">Read 202 first</a>' in page
    assert "<strong>this</strong>" in page


def test_prose_blank_lines_create_paragraphs() -> None:
    data = plan_dict([{"kind": "node", "id": "x", "title": "Entity"}])
    data["sections"][0]["blocks"][0]["text"] = "First point.\n\nSecond point."
    page = rendered(json.dumps(data))
    assert "<p>First point.</p><p>Second point.</p>" in page


def test_typed_roles_states_and_steps_render() -> None:
    page = rendered(
        plan_source(
            [{"kind": "node", "id": "x", "title": "Entity", "role": "warning", "state": "active"}],
            steps=[{"id": "focus", "title": "Highlight it", "focus": ["x"]}],
        )
    )
    assert 'class="entity role-warning state-active"' in page
    assert 'data-state="active"' in page
    assert 'class="step" data-focus="x"' in page


def test_computed_bounds_failure_is_returned() -> None:
    source = plan_source(
        [
            {"kind": "node", "id": "a", "title": "A", "at": {"x": 0, "y": 0}},
            {"kind": "node", "id": "b", "title": "B", "at": {"x": 2190, "y": 2190}},
            {"kind": "edge", "id": "e", "from": "a", "to": "b"},
        ]
    )
    result = build_document(source)
    assert isinstance(result, Err)
    assert "computed diagram exceeds 2200 units" in result.problems[0].message


def test_curve_and_orthogonal_routes_render_both_views_and_links() -> None:
    data = plan_dict(
        [
            {"kind": "node", "id": "a", "title": "A", "at": {"x": 40, "y": 40}},
            {"kind": "node", "id": "b", "title": "B", "at": {"x": 320, "y": 220}},
            {"kind": "edge", "id": "curved", "from": "a", "to": "b", "route": "curve", "role": "warning"},
            {"kind": "edge", "id": "bent", "from": "b", "to": "a", "route": "orthogonal"},
        ]
    )
    data["views"].append(
        {
            "id": "second",
            "title": "Same entity",
            "layout": {"kind": "grid", "columns": 1},
            "items": [{"kind": "node", "id": "a", "title": "A", "at": {"x": 40, "y": 40}}],
        }
    )
    data["sections"][0]["blocks"].append({"kind": "link", "label": "Focus the shared node", "view": "second", "entity": "a"})
    data["sections"].append({"id": "other", "heading": "Second view", "blocks": [{"kind": "diagram", "view": "second"}]})
    page = rendered(json.dumps(data))
    assert " C " in page
    assert 'class="edge role-warning"' in page
    assert 'href="#view-second.a"' in page
    assert '<span id="view-second.a"></span>' in page
    assert '[id="view-second.a"]:target' in page
    assert page.count('data-entity="a"') >= 3


def test_stack_layout_and_render_proportions_and_code_focus() -> None:
    stack = {
        "kind": "stack",
        "id": "layers",
        "title": "Before layers",
        "width": 236,
        "height": 230,
        "at": {"x": 30, "y": 30},
        "segments": [
            {"label": "Interface", "detail": "small surface", "weight": 1, "role": "durable"},
            {"label": "Implementation", "detail": "hidden body", "weight": 3, "role": "kernel"},
        ],
        "code": {"path": "src/lib.rs", "snippet": "let layers = 2;"},
    }
    data = plan_dict([stack])
    source = json.dumps(data)
    plan = parsed(source)
    result = layout_view(plan.views[0])
    assert isinstance(result, Ok)
    positioned = result.value.stacks[0]
    assert len(positioned.segments) == 2
    first, second = positioned.segments
    assert second.box.height > first.box.height * 2.8
    page = rendered(source)
    assert 'class="stack role-neutral"' in page
    assert 'class="stack-seg role-durable"' in page
    assert 'class="stack-seg role-kernel"' in page
    assert 'class="stack-label"' in page and "Implementation" in page
    assert 'data-code="true"' in page
    assert 'data-entity="layers"' in page

    short = dict(stack, height=100)
    short_plan = parsed(json.dumps(plan_dict([short])))
    short_result = layout_view(short_plan.views[0])
    assert isinstance(short_result, Err)
    assert "needs" in short_result.problems[0].message and "height" in short_result.problems[0].message


def test_prose_bullet_lines_render_as_a_list() -> None:
    data = plan_dict(
        [{"kind": "node", "id": "a", "title": "A"}],
        sections=[
            {
                "id": "list",
                "heading": "List",
                "blocks": [
                    {"kind": "prose", "text": "**Wins.**\n\n- One rule\n- Two less wrappers"},
                    {"kind": "diagram", "view": "main"},
                ],
            }
        ],
    )
    page = rendered(json.dumps(data))
    assert "<p><strong>Wins.</strong></p>" in page
    assert "<ul><li>One rule</li><li>Two less wrappers</li></ul>" in page


def test_diagram_width_limits_fail_before_shrinking_text() -> None:
    wide = plan_source(
        [
            {"kind": "node", "id": "a", "title": "Left", "at": {"x": 20, "y": 20}, "width": 140},
            {"kind": "node", "id": "b", "title": "Right", "at": {"x": 900, "y": 20}, "width": 140},
        ]
    )
    result = build_document(wide)
    assert isinstance(result, Err)
    assert "keep it at or below 845" in result.problems[0].message


def test_mixed_paragraph_renders_its_lead_in_and_list() -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["sections"][0]["blocks"][0]["text"] = "**Wins.**\n- One rule\n- Two less wrappers"
    page = rendered(json.dumps(data))
    assert "<p><strong>Wins.</strong></p><ul><li>One rule</li><li>Two less wrappers</li></ul>" in page


def test_status_depth_and_check_blocks_render() -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["status"] = "Proposal <draft>"
    data["sections"][0]["blocks"] += [
        {"kind": "depth", "label": "Capacity & refusal", "text": "First.\n\nThen `refuse`."},
        {"kind": "check", "text": "If it **blocks**, stop."},
    ]
    page = rendered(json.dumps(data))
    assert '<p class="status">Proposal &lt;draft&gt;</p><h1>' in page
    assert '<details class="depth disclosure"><summary><span class="summary-text"><strong>Capacity &amp; refusal</strong>' in page
    assert "<p>First.</p><p>Then <code>refuse</code>.</p>" in page
    assert '<aside class="check"><strong>Disproving check</strong><p>If it <strong>blocks</strong>, stop.</p></aside>' in page


def test_node_body_keeps_word_runs_whole_and_styles_code_and_strong() -> None:
    page = rendered(plan_source([{"kind": "node", "id": "a", "title": "A", "body": "private `edit` candidate\n**Exit:** measured costs", "width": 240}]))
    assert re.search(r'<tspan x="50" y="[\d.]+" textLength="[\d.]+">private</tspan><tspan class="node-code"[^>]*>edit</tspan>', page)
    assert re.search(r'<tspan class="node-strong"[^>]*>Exit:</tspan><tspan[^>]*>measured costs</tspan>', page)


def test_code_excerpt_drops_shared_indentation_for_display() -> None:
    code = {"path": "src/lib.rs", "lines": "3-4", "snippet": "        if ready {\n            go();\n"}
    page = rendered(plan_source([{"kind": "node", "id": "a", "title": "A", "code": code}]))
    assert '<code class="language-text"><span class="code-line">if ready {</span>' in page
    assert '<span class="code-line">    go();</span></code>' in page
