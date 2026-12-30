from __future__ import annotations

import json
from pathlib import Path

import pytest

from planviz.domain import (
    DiagramBlock,
    EdgeItem,
    Err,
    EvidenceBlock,
    GroupItem,
    LinkBlock,
    NodeItem,
    NoteItem,
    Ok,
    Plan,
    PortSide,
    ProseBlock,
    Route,
    StackItem,
    TakeawayBlock,
)
from planviz.parse import parse_plan
from tests.support import plan_dict

ROOT = Path(__file__).resolve().parents[1]


def parsed(source: str) -> Plan:
    result = parse_plan(source)
    assert isinstance(result, Ok), result
    return result.value


def rejected(source: str) -> str:
    result = parse_plan(source)
    assert isinstance(result, Err)
    return "; ".join(f"{problem.path}: {problem.message}" for problem in result.problems)


def test_examples_parse_into_typed_semantic_models() -> None:
    atomic = parsed((ROOT / "examples" / "atomic-handoff.json").read_text(encoding="utf-8"))
    task = parsed((ROOT / "examples" / "task-evidence.json").read_text(encoding="utf-8"))
    review = parsed((ROOT / "examples" / "architecture-review.json").read_text(encoding="utf-8"))
    assert [view.id for view in review.views] == ["command-intake", "task-lineage", "session-timeline"]
    assert len(atomic.views) == 2
    assert isinstance(atomic.views[0].items[1], GroupItem)
    assert isinstance(atomic.sections[0].blocks[0], ProseBlock)
    assert isinstance(atomic.sections[0].blocks[1], DiagramBlock)
    assert isinstance(atomic.sections[0].blocks[2], TakeawayBlock)
    assert isinstance(atomic.sections[1].blocks[-1], EvidenceBlock)
    assert isinstance(task.views[0].items[0], GroupItem)
    assert isinstance(task.views[0].items[3], NodeItem)
    assert task.views[0].compact_layout is not None
    assert len(task.views[0].compact_items) == 7
    assert isinstance(task.views[0].items[-1], EdgeItem)
    assert task.views[0].items[-1].route == Route.STRAIGHT


def test_ports_notes_links_and_steps_are_typed() -> None:
    source = plan_dict(
        [
            {"kind": "node", "id": "a", "title": "A", "ports": [{"id": "out", "side": "left"}, {"id": "next"}]},
            {"kind": "node", "id": "b", "title": "B"},
            {"kind": "edge", "id": "e", "from": "a", "to": "b", "from_port": "out", "label": "to B"},
            {"kind": "note", "id": "n", "title": "Note", "body": "Body", "target": "a"},
        ],
        sections=[
            {
                "id": "read",
                "blocks": [
                    {"kind": "prose", "text": "Intro."},
                    {"kind": "diagram", "view": "main"},
                    {"kind": "link", "label": "Focus B", "view": "main", "entity": "b"},
                ],
            }
        ],
        steps=[{"id": "focus-b", "title": "Highlight B", "focus": ["b"]}],
    )
    plan = parsed(json.dumps(source))
    nodes = [item for item in plan.views[0].items if isinstance(item, NodeItem)]
    assert nodes[0].ports[0].side == PortSide.LEFT
    assert nodes[0].ports[1].side == PortSide.RIGHT
    assert isinstance(plan.views[0].items[2], EdgeItem)
    assert isinstance(plan.views[0].items[3], NoteItem)
    assert isinstance(plan.sections[0].blocks[2], LinkBlock)
    assert plan.steps[0].focus == ("b",)


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("{", "line 1, column 2"),
        ('{"version":1,"version":1}', "duplicate JSON object key"),
        ('{"version":1,"x":NaN}', "invalid number NaN"),
        ('{"version":1,"title":1e9999}', "expected a string"),
        ("[]", "expected an object"),
        ('{"version":true}', "expected version 1"),
        ('{"version":2}', "expected version 1"),
    ],
)
def test_malformed_json_is_rejected_at_the_boundary(source: str, expected: str) -> None:
    assert expected in rejected(source)


def test_unknown_fields_duplicate_keys_and_control_characters_are_rejected() -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "extra": 1}])
    assert "unknown field(s): extra" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "bad\x00title"}])
    assert "control character" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A" * 501}])
    assert "exceeds 500 characters" in rejected(json.dumps(data))


def test_layout_and_coordinate_bounds_are_actionable() -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}], layout={"kind": "grid", "columns": 5, "gap": 30, "width": 900})
    assert "grid cells must be at least 270 units wide" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "at": {"x": 4001, "y": 0}}])
    assert "finite number from 0 through 4000" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "width": 120}])
    assert "/views/0/items/0/width" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}, {"kind": "group", "id": "g", "title": "G", "members": ["a"], "width": 200}])
    assert "unknown field(s): width" in rejected(json.dumps(data))


def test_references_ports_and_membership_are_checked() -> None:
    data = plan_dict([{"kind": "edge", "id": "e", "from": "missing", "to": "missing"}])
    assert "/views/0/items/0/from" in rejected(json.dumps(data))
    assert "unknown node 'missing'" in rejected(json.dumps(data))

    data = plan_dict(
        [
            {"kind": "node", "id": "a", "title": "A"},
            {"kind": "edge", "id": "e", "from": "a", "to": "a", "from_port": "missing"},
        ]
    )
    assert "has no such port" in rejected(json.dumps(data))

    data = plan_dict(
        [
            {"kind": "node", "id": "a", "title": "A"},
            {"kind": "group", "id": "g", "title": "G", "members": ["a", "a"]},
        ]
    )
    assert "duplicate member" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}, {"kind": "note", "id": "n", "title": "N", "target": "b"}])
    assert "unknown node 'b'" in rejected(json.dumps(data))


def test_duplicate_ids_and_inconsistent_entity_occurrences_are_rejected() -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}, {"kind": "node", "id": "a", "title": "A"}])
    assert "duplicate ID 'a'" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["views"].append(
        {
            "id": "second",
            "title": "Second",
            "layout": {"kind": "grid", "columns": 1},
            "items": [{"kind": "node", "id": "a", "title": "Changed"}],
        }
    )
    data["sections"][0]["blocks"].append({"kind": "diagram", "view": "second"})
    assert "differs from its other view occurrence" in rejected(json.dumps(data))


def test_sections_links_and_view_usage_are_checked() -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["sections"][0]["blocks"] = [{"kind": "prose", "text": "No diagram."}]
    assert "unplaced view(s)" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["sections"][0]["blocks"].append({"kind": "link", "label": "Go", "view": "main", "entity": "missing"})
    assert "/sections/0/blocks/3/entity" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}], steps=[{"id": "s", "title": "Go", "focus": ["missing"]}])
    assert "unknown entity 'missing'" in rejected(json.dumps(data))


def test_source_size_and_utf8_invalid_unicode_are_bounded() -> None:
    assert "source exceeds 250000 bytes" in rejected(" " * 250_001)
    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    source = json.dumps(data).replace("A", "\\ud800")
    assert "invalid Unicode surrogate" in rejected(source)


@pytest.mark.parametrize(
    ("patch", "expected"),
    [
        ({"version": 1.0}, "expected version 1"),
        ({"title": None}, "expected a string"),
        ({"views": 3}, "expected an array"),
        ({"summary": 3}, "expected a string"),
        ({"sections": []}, "must contain at least one editorial section"),
    ],
)
def test_root_field_types_are_strict(patch: dict[str, object], expected: str) -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data.update(patch)
    assert expected in rejected(json.dumps(data))


def test_view_item_and_choice_variants_are_validated() -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "role": "bogus"}])
    assert "expected one of" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "state": "sleeping"}])
    assert "expected one of" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "ports": [{"id": "p", "side": "auto"}]}])
    assert "/side" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "ports": [{"id": "p"}, {"id": "p"}]}])
    assert "duplicate port" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "mystery", "id": "a"}])
    assert "expected node, edge, group, note, or stack" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "edge", "id": "e", "from": "a", "to": "a", "route": "zigzag"}])
    assert "/route" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "group", "id": "g", "title": "G", "members": []}])
    assert "group must contain at least one node" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "at": {"x": True, "y": 1}}])
    assert "expected a finite number" in rejected(json.dumps(data))


def test_section_block_and_step_shape_errors() -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["sections"][0]["blocks"] = []
    assert "must contain at least one block" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["sections"][0]["blocks"].append({"kind": "mystery"})
    assert "expected prose, diagram, link, takeaway, evidence, depth, or check" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["sections"][0]["blocks"].append({"kind": "link", "label": "Go", "view": "absent", "entity": "a"})
    assert "unknown view 'absent'" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["sections"][0]["blocks"].append({"kind": "evidence", "claim": "c", "source": "s"})
    assert "/status" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["sections"].append(data["sections"][0])
    assert "duplicate ID 'intro'" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}], steps=[{"id": "s", "title": "Go", "focus": []}])
    assert "must focus at least one entity" in rejected(json.dumps(data))


def test_python_surrogate_input_is_rejected_as_a_value() -> None:
    result = parse_plan('{"version":1,"title":"\ud800"}')
    assert isinstance(result, Err)
    assert "invalid Unicode surrogate" in result.problems[0].message


def test_compact_variants_require_matching_nodes_and_valid_badges() -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "badge": "S1"}])
    data["views"][0]["compact"] = {"layout": {"kind": "grid", "columns": 1}, "items": []}
    assert "compact view must contain the same nodes" in rejected(json.dumps(data))
    assert "missing: a" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["views"][0]["compact"] = {"layout": {"kind": "grid", "columns": 1}, "items": [{"kind": "node", "id": "a", "title": "Changed"}]}
    assert "differs from its other view occurrence" in rejected(json.dumps(data))

    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "badge": "1234567890123"}])
    assert "exceeds 12 characters" in rejected(json.dumps(data))
    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "badge": "two\nlines"}])
    assert "must be a single line" in rejected(json.dumps(data))


def test_code_details_are_validated() -> None:
    code = {
        "detail": "Calls the guest step.",
        "path": "crates/wk-driver/src/session.rs",
        "lines": "391-411",
        "language": "rust",
        "snippet": "let invoke = invoker.invoke(...);",
    }
    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "code": code}])
    result = parse_plan(json.dumps(data))
    assert isinstance(result, Ok)
    node = result.value.views[0].items[0]
    assert isinstance(node, NodeItem)
    assert node.code is not None
    assert node.code.path == code["path"]
    assert node.code.lines == "391-411"

    group = plan_dict([{"kind": "node", "id": "a", "title": "A"}, {"kind": "group", "id": "g", "title": "G", "members": ["a"], "code": code}])
    assert isinstance(parse_plan(json.dumps(group)), Ok)

    for patch, expected in (
        ({"path": "two\nlines"}, "must be a single line"),
        ({"lines": "12,14"}, "line number or range"),
        ({"snippet": "x" * 4001}, "exceeds 4000 characters"),
        ({"language": "bad language"}, "short language name"),
        ({"extra": 1}, "unknown field(s): extra"),
    ):
        bad = dict(code, **patch)
        if "extra" in patch:
            bad = {**code, "extra": 1}
        data = plan_dict([{"kind": "node", "id": "a", "title": "A", "code": bad}])
        assert expected in rejected(json.dumps(data))
    missing = plan_dict([{"kind": "node", "id": "a", "title": "A", "code": {"path": "x"}}])
    assert "/views/0/items/0/code: expected snippet or diff" in rejected(json.dumps(missing))
    diff_code = {"path": "src/worker.rs", "language": "rust", "diff": "@@ -1 +1 @@\n-old\n+new"}
    diff_plan = plan_dict([{"kind": "node", "id": "a", "title": "A", "code": diff_code}])
    diff_result = parse_plan(json.dumps(diff_plan))
    assert isinstance(diff_result, Ok)
    diff_node = diff_result.value.views[0].items[0]
    assert isinstance(diff_node, NodeItem)
    assert diff_node.code is not None
    assert diff_node.code.diff == diff_code["diff"]
    assert diff_node.code.snippet == ""
    oversized = dict(diff_code, diff="x" * 12001)
    bad_diff = plan_dict([{"kind": "node", "id": "a", "title": "A", "code": oversized}])
    assert "exceeds 12000 characters" in rejected(json.dumps(bad_diff))


def test_stack_items_validate_and_keep_compact_shape() -> None:
    stack = {
        "kind": "stack",
        "id": "layers",
        "title": "Layers",
        "width": 236,
        "height": 230,
        "at": {"x": 30, "y": 30},
        "segments": [
            {"label": "Interface", "weight": 1, "role": "durable"},
            {"label": "Implementation", "detail": "hidden body", "weight": 2, "role": "kernel"},
        ],
        "code": {"path": "src/lib.rs", "snippet": "let layers = 2;"},
    }
    data = plan_dict([stack])
    compact = dict(stack, at={"x": 30, "y": 290})
    data["views"][0]["compact"] = {"layout": {"kind": "grid", "columns": 1}, "items": [compact]}
    result = parse_plan(json.dumps(data))
    assert isinstance(result, Ok)
    item = result.value.views[0].items[0]
    assert isinstance(item, StackItem)
    assert item.segments[0].label == "Interface"
    assert item.segments[1].weight == 2
    assert item.code is not None

    changed = dict(stack, segments=[{"label": "Changed", "weight": 1}])
    data["views"][0]["compact"] = {"layout": {"kind": "grid", "columns": 1}, "items": [changed]}
    assert "stack 'layers' differs from its other view occurrence" in rejected(json.dumps(data))

    for patch, expected in (
        ({"at": None}, "stack requires explicit at coordinates"),
        ({"segments": []}, "stack must contain at least one segment"),
        ({"segments": [{"label": "X", "weight": 0.1}]}, "expected a finite number from 0.2 through 12"),
        ({"height": 50}, "expected a finite number from 100 through 420"),
    ):
        bad = {**stack, **patch}
        if "at" in patch and patch["at"] is None:
            bad.pop("at", None)
        assert expected in rejected(json.dumps(plan_dict([bad])))


def test_node_width_ports_and_indent_are_layout_not_identity() -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "width": 160}])
    data["views"][0]["compact"] = {
        "layout": {"kind": "grid", "columns": 1, "width": 360},
        "items": [{"kind": "node", "id": "a", "title": "A", "width": 230, "indent": 18, "ports": [{"id": "in", "side": "top"}]}],
    }
    plan = parse_plan(json.dumps(data))
    assert isinstance(plan, Ok)
    compact = plan.value.views[0].compact_items[0]
    assert isinstance(compact, NodeItem)
    assert compact.width == 230 and compact.indent == 18


def test_indent_and_depth_shapes_are_checked() -> None:
    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "at": {"x": 0, "y": 0}, "indent": 10}])
    assert "/views/0/items/0/indent" in rejected(json.dumps(data))
    data = plan_dict([{"kind": "node", "id": "a", "title": "A", "indent": 161}])
    assert "/views/0/items/0/indent" in rejected(json.dumps(data))
    data = plan_dict([{"kind": "node", "id": "a", "title": "A"}])
    data["sections"][0]["blocks"].append({"kind": "depth", "label": "two\nlines", "text": "Body."})
    assert "must be a single line" in rejected(json.dumps(data))
