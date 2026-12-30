from __future__ import annotations

import json

from planviz.domain import Err, Ok
from planviz.layout import layout_view
from planviz.parse import parse_plan
from tests.support import plan_dict


def _geometry(items: list[dict[str, object]], layout: dict[str, object] | None = None):
    plan = parse_plan(json.dumps(plan_dict(items, layout=layout)))
    assert isinstance(plan, Ok)
    return layout_view(plan.value.views[0])


def _messages(result: object) -> str:
    assert isinstance(result, Err)
    return " ".join(problem.message for problem in result.problems)


def test_edge_through_a_middle_node_is_rejected() -> None:
    items = [
        {"kind": "node", "id": "top", "title": "Top"},
        {"kind": "node", "id": "middle", "title": "Middle"},
        {"kind": "node", "id": "bottom", "title": "Bottom"},
        {"kind": "edge", "id": "skip", "from": "top", "to": "bottom"},
    ]
    assert "crosses" in _messages(_geometry(items, layout={"kind": "grid", "columns": 1, "width": 360}))


def test_arrow_shorter_than_its_own_head_is_rejected() -> None:
    items = [
        {"kind": "node", "id": "a", "title": "A", "at": {"x": 40, "y": 40}},
        {"kind": "node", "id": "b", "title": "B", "at": {"x": 230, "y": 40}},
        {"kind": "edge", "id": "stub", "from": "a", "to": "b", "route": "straight"},
    ]
    assert "shorter than 24" in _messages(_geometry(items))


def test_arrow_entering_against_its_border_is_rejected() -> None:
    items = [
        {"kind": "node", "id": "a", "title": "A", "at": {"x": 40, "y": 40}, "ports": [{"id": "out", "side": "right"}]},
        {"kind": "node", "id": "b", "title": "B", "at": {"x": 340, "y": 40}, "ports": [{"id": "in", "side": "right"}]},
        {"kind": "edge", "id": "back", "from": "a", "to": "b", "from_port": "out", "to_port": "in", "route": "straight"},
    ]
    assert "pointing away" in _messages(_geometry(items))


def test_adjacent_flow_passes_the_linter() -> None:
    items = [
        {"kind": "node", "id": "first", "title": "First", "body": "one"},
        {"kind": "node", "id": "second", "title": "Second", "body": "two"},
        {"kind": "edge", "id": "flow", "from": "first", "to": "second", "label": "hands over"},
    ]
    result = _geometry(items, layout={"kind": "grid", "columns": 1, "width": 360})
    assert isinstance(result, Ok)


def test_node_body_code_terms_render_as_chips() -> None:
    items = [
        {"kind": "node", "id": "store", "title": "Store", "body": "uses `Map<K,V>` and `Log<T>` today"},
        {"kind": "node", "id": "next", "title": "Next", "body": "plain gloss only"},
    ]
    from planviz import build_document

    page = build_document(json.dumps(plan_dict(items)))
    assert isinstance(page, Ok)
    assert page.value.count('class="node-code-chip"') == 2
    assert page.value.count('class="node-code"') == 2
    assert "&lt;K,V&gt;" in page.value
    assert ">plain gloss only<" in page.value


def test_unpaired_backtick_in_body_is_rejected() -> None:
    from planviz import build_document
    from planviz.domain import Err

    result = build_document(json.dumps(plan_dict([{"kind": "node", "id": "broken", "title": "Broken", "body": "uses `Map only"}])))
    assert isinstance(result, Err)
    assert "unpaired backtick" in result.problems[0].message


COLUMN: dict[str, object] = {"kind": "grid", "columns": 1, "width": 360}


def test_neighbours_of_different_height_share_a_level_arrow_and_row_height() -> None:
    items = [
        {"kind": "node", "id": "short", "title": "Short", "at": {"x": 20, "y": 40}, "width": 160},
        {"kind": "node", "id": "tall", "title": "Tall", "body": "one\ntwo\nthree\nfour", "at": {"x": 260, "y": 40}, "width": 160},
        {"kind": "node", "id": "low", "title": "Low", "at": {"x": 500, "y": 60}, "width": 160},
        {"kind": "edge", "id": "same-row", "from": "short", "to": "tall", "route": "straight"},
        {"kind": "edge", "id": "offset-row", "from": "tall", "to": "low", "route": "straight"},
    ]
    result = _geometry(items)
    assert isinstance(result, Ok)
    short, tall, _ = result.value.nodes
    assert short.box.height == tall.box.height
    assert short.text_top == tall.text_top
    for edge in result.value.edges:
        assert edge.points[0].y == edge.points[-1].y


def test_straight_edge_takes_the_clear_lane_past_an_indented_branch() -> None:
    items = [
        {"kind": "node", "id": "check", "title": "Check", "width": 248},
        {"kind": "node", "id": "refuse", "title": "Refuse", "width": 184, "indent": 64},
        {"kind": "node", "id": "land", "title": "Land", "width": 248},
        {"kind": "edge", "id": "ok", "from": "check", "to": "land", "route": "straight", "label": "matches"},
        {"kind": "edge", "id": "stale", "from": "check", "to": "refuse", "route": "straight", "label": "stale"},
    ]
    result = _geometry(items, layout=COLUMN)
    assert isinstance(result, Ok)
    refuse = next(node for node in result.value.nodes if node.item.id == "refuse")
    passing, branching = result.value.edges
    assert {point.x for point in passing.points} == {68.0}
    assert passing.points[0].x < refuse.box.x < branching.points[0].x
    assert result.value.width == 272


def test_branch_route_shares_one_trunk_into_indented_targets() -> None:
    items = [
        {"kind": "node", "id": "owner", "title": "Owner", "width": 248},
        {"kind": "node", "id": "commit", "title": "Commit", "width": 200, "indent": 48},
        {"kind": "node", "id": "fence", "title": "Fence", "width": 200, "indent": 48},
        {"kind": "edge", "id": "first", "from": "owner", "to": "commit", "route": "branch"},
        {"kind": "edge", "id": "second", "from": "owner", "to": "fence", "route": "branch"},
    ]
    result = _geometry(items, layout=COLUMN)
    assert isinstance(result, Ok)
    first, second = result.value.edges
    assert first.points[0] == second.points[0]
    commit = next(node for node in result.value.nodes if node.item.id == "commit")
    assert first.points[-1].x == commit.box.x and first.points[-1].y == commit.box.center_y


def test_grid_leaves_room_for_group_frames() -> None:
    items = [
        {"kind": "node", "id": "before", "title": "Before", "width": 248},
        {"kind": "node", "id": "inside", "title": "Inside", "width": 212, "indent": 18},
        {"kind": "node", "id": "after", "title": "After", "width": 248},
        {"kind": "group", "id": "frame", "title": "Frame", "members": ["inside"]},
    ]
    result = _geometry(items, layout={"kind": "grid", "columns": 1, "gap": 20, "width": 360})
    assert isinstance(result, Ok)
    before, _, after = result.value.nodes
    frame = result.value.groups[0].box
    assert frame.y - before.box.bottom >= 14
    assert after.box.y - frame.bottom >= 14


def test_edge_through_a_group_title_is_rejected() -> None:
    items = [
        {"kind": "node", "id": "a", "title": "A", "width": 248},
        {"kind": "node", "id": "b", "title": "B", "width": 212, "indent": 18},
        {"kind": "group", "id": "frame", "title": "A title that reaches the middle", "members": ["b"]},
        {"kind": "edge", "id": "e", "from": "a", "to": "b", "route": "straight"},
    ]
    assert "runs through the title of group 'frame'" in _messages(_geometry(items, layout=COLUMN))


def test_orthogonal_route_switches_sides_to_avoid_a_node() -> None:
    items = [
        {"kind": "node", "id": "start", "title": "Start", "at": {"x": 620, "y": 40}, "width": 160},
        {"kind": "node", "id": "middle", "title": "Middle", "at": {"x": 320, "y": 40}, "width": 160},
        {"kind": "node", "id": "next", "title": "Next", "at": {"x": 20, "y": 200}, "width": 160},
        {"kind": "edge", "id": "return", "from": "start", "to": "next"},
    ]
    result = _geometry(items)
    assert isinstance(result, Ok)
    points = result.value.edges[0].points
    assert points[0].y == 122 and points[-1].y == 200
