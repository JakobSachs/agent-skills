from __future__ import annotations

import json
import math
import re
from dataclasses import dataclass
from typing import Never, cast

from .domain import (
    Block,
    CheckBlock,
    CodeDetail,
    DepthBlock,
    DiagramBlock,
    DiagramItem,
    EdgeItem,
    EntityId,
    Err,
    EvidenceBlock,
    GridLayout,
    GroupItem,
    ItemId,
    LinkBlock,
    NodeItem,
    NodeState,
    NoteItem,
    Ok,
    Plan,
    Point,
    Port,
    PortId,
    PortSide,
    Problem,
    ProseBlock,
    Result,
    Role,
    Route,
    Section,
    SectionId,
    StackItem,
    StackSegment,
    Step,
    StepId,
    TakeawayBlock,
    View,
    ViewId,
)

MAX_SOURCE_BYTES = 250_000
MAX_VIEWS = 12
MAX_ITEMS = 160
MAX_TEXT = 500
MAX_DEPTH_TEXT = 1500
MAX_SECTIONS = 40
MAX_BLOCKS = 40
MAX_STEPS = 40
MAX_PORTS = 12
ID_RE = re.compile(r"[A-Za-z][A-Za-z0-9_-]{0,47}")
ROLE_BY_VALUE = {role.value: role for role in Role}
STATE_BY_VALUE = {state.value: state for state in NodeState}
SIDE_BY_VALUE = {side.value: side for side in PortSide}
ROUTE_BY_VALUE = {route.value: route for route in Route}

type JsonScalar = bool | int | float | str | None
type JsonValue = JsonScalar | list[JsonValue] | dict[str, JsonValue]


class _Reject(Exception):
    def __init__(self, problem: Problem) -> None:
        super().__init__(problem.message)
        self.problem = problem


@dataclass(frozen=True, slots=True)
class _EntityShape:
    title: str
    body: str
    role: Role
    state: NodeState
    badge: str
    code: CodeDetail | None


def _reject(path: str, message: str) -> Never:
    raise _Reject(Problem(path, message))


def _unique_object(pairs: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in pairs:
        if key in result:
            _reject("/", f"duplicate JSON object key {key!r}")
        result[key] = value
    return result


def _bad_constant(token: str) -> Never:
    _reject("/", f"invalid number {token}")


def _object(value: JsonValue, path: str) -> dict[str, JsonValue]:
    if not isinstance(value, dict):
        _reject(path, "expected an object")
    return value


def _array(value: JsonValue | None, path: str, maximum: int) -> list[JsonValue]:
    if not isinstance(value, list):
        _reject(path, "expected an array")
    if len(value) > maximum:
        _reject(path, f"contains more than {maximum} entries")
    return value


def _keys(value: dict[str, JsonValue], allowed: set[str], path: str) -> None:
    unknown = sorted(set(value) - allowed)
    if unknown:
        _reject(path, "unknown field(s): " + ", ".join(unknown))


def _text(value: JsonValue | None, path: str, required: bool = True, limit: int = MAX_TEXT) -> str:
    if not isinstance(value, str):
        _reject(path, "expected a string")
    if required and not value.strip():
        _reject(path, "must not be empty")
    if len(value) > limit:
        _reject(path, f"exceeds {limit} characters")
    if any((ord(character) < 32 and character not in "\n\t") or 0xD800 <= ord(character) <= 0xDFFF for character in value):
        _reject(path, "contains a control character or invalid Unicode surrogate")
    return value


def _ident(value: JsonValue | None, path: str) -> str:
    if not isinstance(value, str) or ID_RE.fullmatch(value) is None:
        _reject(path, "expected an identifier matching [A-Za-z][A-Za-z0-9_-]{0,47}")
    return value


def _number(value: JsonValue | None, path: str, low: float, high: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not low <= value <= high:
        _reject(path, f"expected a finite number from {low:g} through {high:g}")
    return float(value)


def _choice[E](value: JsonValue | None, path: str, choices: dict[str, E]) -> E:
    if not isinstance(value, str):
        _reject(path, f"expected one of {', '.join(sorted(choices))}")
    if value not in choices:
        _reject(path, f"expected one of {', '.join(sorted(choices))}")
    return choices[value]


def _role(value: dict[str, JsonValue], path: str) -> Role:
    return _choice(value.get("role", Role.NEUTRAL.value), path + "/role", ROLE_BY_VALUE)


def _point(value: JsonValue | None, path: str, low: float, high: float) -> Point:
    point = _object(value, path)
    _keys(point, {"x", "y"}, path)
    return Point(_number(point.get("x"), path + "/x", low, high), _number(point.get("y"), path + "/y", low, high))


def _parse_layout(raw: JsonValue, path: str) -> GridLayout:
    layout = _object(raw, path)
    _keys(layout, {"kind", "columns", "gap", "width"}, path)
    kind = layout.get("kind", "grid")
    if kind != "grid":
        _reject(path + "/kind", "expected 'grid'; position items explicitly with at")
    columns_value = layout.get("columns", 2)
    if isinstance(columns_value, bool) or not isinstance(columns_value, int) or not 1 <= columns_value <= 5:
        _reject(path + "/columns", "expected an integer from 1 through 5")
    gap = _number(layout.get("gap", 46), path + "/gap", 8, 100)
    width = _number(layout.get("width", 900), path + "/width", 360, 1800)
    if (width - 72 - gap * (columns_value - 1)) / columns_value < 270:
        _reject(path, "grid cells must be at least 270 units wide; reduce columns or gap")
    return GridLayout(columns=columns_value, gap=gap, width=width)


def _badge(value: JsonValue | None, path: str) -> str:
    text = _text(value, path, required=False).strip()
    if any(character in "\n\t" for character in text):
        _reject(path, "must be a single line")
    if len(text) > 12:
        _reject(path, "exceeds 12 characters")
    return text


def _parse_code(raw: JsonValue | None, path: str) -> CodeDetail | None:
    if raw is None:
        return None
    code = _object(raw, path)
    _keys(code, {"detail", "path", "lines", "language", "snippet", "diff", "commit", "proposed"}, path)
    file_path = _text(code.get("path"), path + "/path", limit=300)
    if any(character in "\n\t" for character in file_path):
        _reject(path + "/path", "must be a single line")
    lines = _text(code.get("lines", ""), path + "/lines", required=False)
    if lines and re.fullmatch(r"[0-9]+(-[0-9]+)?", lines) is None:
        _reject(path + "/lines", "expected a line number or range such as 42 or 42-51")
    language = _text(code.get("language", "text"), path + "/language").strip()
    if re.fullmatch(r"[A-Za-z0-9_+.#-]{1,24}", language) is None:
        _reject(path + "/language", "expected a short language name")
    snippet = _text(code.get("snippet", ""), path + "/snippet", required=False, limit=4000)
    diff = _text(code.get("diff", ""), path + "/diff", required=False, limit=12000)
    commit = _text(code.get("commit", ""), path + "/commit", required=False, limit=64)
    if commit:
        if any(character in "\n\t" for character in commit):
            _reject(path + "/commit", "must be a single line")
        if re.fullmatch(r"[0-9a-fA-F]{4,64}", commit) is None:
            _reject(path + "/commit", "expected a git commit hash")
    proposed = code.get("proposed", False)
    if not isinstance(proposed, bool):
        _reject(path + "/proposed", "expected true or false")
    if proposed and commit:
        _reject(path, "a proposed excerpt cannot cite a commit")
    if not snippet and not diff:
        _reject(path, "expected snippet or diff")
    return CodeDetail(
        detail=_text(code.get("detail", ""), path + "/detail", required=False),
        path=file_path,
        lines=lines,
        language=language,
        snippet=snippet,
        diff=diff,
        commit=commit,
        proposed=proposed,
    )


def _parse_ports(raw: dict[str, JsonValue], path: str) -> tuple[Port, ...]:
    values = _array(raw.get("ports", []), path, MAX_PORTS)
    ports: list[Port] = []
    seen: set[str] = set()
    for index, value in enumerate(values):
        port_path = f"{path}/{index}"
        port = _object(value, port_path)
        _keys(port, {"id", "side"}, port_path)
        identifier = _ident(port.get("id"), port_path + "/id")
        if identifier in seen:
            _reject(port_path + "/id", f"duplicate port {identifier!r}")
        seen.add(identifier)
        side = _choice(port.get("side", PortSide.RIGHT.value), port_path + "/side", SIDE_BY_VALUE)
        ports.append(Port(PortId(identifier), side))
    return tuple(ports)


def _parse_node(raw: dict[str, JsonValue], path: str) -> NodeItem:
    _keys(raw, {"kind", "id", "title", "body", "role", "state", "width", "ports", "at", "badge", "code", "indent"}, path)
    identifier = EntityId(_ident(raw.get("id"), path + "/id"))
    width = _number(raw["width"], path + "/width", 140, 400) if "width" in raw else None
    at = _point(raw["at"], path + "/at", 0, 4000) if "at" in raw else None
    if at is not None and "indent" in raw:
        _reject(path + "/indent", "indent applies to grid placement; drop it or drop at")
    indent = _number(raw["indent"], path + "/indent", 0, 160) if "indent" in raw else 0.0
    body = _text(raw.get("body", ""), path + "/body", required=False)
    if any(line.count("`") % 2 for line in body.splitlines()):
        _reject(path + "/body", "unpaired backtick; wrap code terms in matched backticks")
    return NodeItem(
        id=identifier,
        title=_text(raw.get("title"), path + "/title"),
        body=body,
        role=_role(raw, path),
        state=_choice(raw.get("state", NodeState.NORMAL.value), path + "/state", STATE_BY_VALUE),
        width=width,
        ports=_parse_ports(raw, path + "/ports"),
        at=at,
        badge=_badge(raw.get("badge", ""), path + "/badge"),
        code=_parse_code(raw.get("code"), path + "/code"),
        indent=indent,
    )


def _parse_edge(raw: dict[str, JsonValue], path: str) -> EdgeItem:
    _keys(raw, {"kind", "id", "from", "to", "from_port", "to_port", "route", "label", "role"}, path)
    from_port = PortId(_ident(raw["from_port"], path + "/from_port")) if "from_port" in raw else None
    to_port = PortId(_ident(raw["to_port"], path + "/to_port")) if "to_port" in raw else None
    return EdgeItem(
        id=ItemId(_ident(raw.get("id"), path + "/id")),
        from_entity=EntityId(_ident(raw.get("from"), path + "/from")),
        to_entity=EntityId(_ident(raw.get("to"), path + "/to")),
        from_port=from_port,
        to_port=to_port,
        route=_choice(raw.get("route", Route.ORTHOGONAL.value), path + "/route", ROUTE_BY_VALUE),
        label=_text(raw.get("label", ""), path + "/label", required=False),
        role=_role(raw, path),
    )


def _parse_group(raw: dict[str, JsonValue], path: str) -> GroupItem:
    _keys(raw, {"kind", "id", "title", "members", "role", "code"}, path)
    members_raw = _array(raw.get("members"), path + "/members", MAX_ITEMS)
    if not members_raw:
        _reject(path + "/members", "group must contain at least one node")
    members = tuple(EntityId(_ident(value, f"{path}/members/{index}")) for index, value in enumerate(members_raw))
    if len(set(members)) != len(members):
        _reject(path + "/members", "group contains a duplicate member")
    return GroupItem(
        id=ItemId(_ident(raw.get("id"), path + "/id")),
        title=_text(raw.get("title"), path + "/title"),
        members=members,
        role=_role(raw, path),
        code=_parse_code(raw.get("code"), path + "/code"),
    )


def _parse_stack(raw: JsonValue | None, path: str) -> StackItem:
    stack = _object(raw, path)
    _keys(stack, {"kind", "id", "title", "segments", "width", "height", "at", "role", "code"}, path)
    if "at" not in stack:
        _reject(path + "/at", "stack requires explicit at coordinates")
    segments_raw = _array(stack.get("segments"), path + "/segments", 8)
    if not segments_raw:
        _reject(path + "/segments", "stack must contain at least one segment")
    segments: list[StackSegment] = []
    for index, raw_segment in enumerate(segments_raw):
        segment_path = f"{path}/segments/{index}"
        segment = _object(raw_segment, segment_path)
        _keys(segment, {"label", "detail", "weight", "role"}, segment_path)
        segments.append(
            StackSegment(
                label=_text(segment.get("label"), segment_path + "/label"),
                detail=_text(segment.get("detail", ""), segment_path + "/detail", required=False),
                weight=_number(segment.get("weight", 1), segment_path + "/weight", 0.2, 12),
                role=_role(segment, segment_path),
            )
        )
    return StackItem(
        id=ItemId(_ident(stack.get("id"), path + "/id")),
        title=_text(stack.get("title", ""), path + "/title", required=False),
        segments=tuple(segments),
        width=_number(stack.get("width", 280), path + "/width", 140, 500),
        height=_number(stack.get("height", 220), path + "/height", 100, 420),
        at=_point(stack["at"], path + "/at", 0, 4000),
        role=_role(stack, path),
        code=_parse_code(stack.get("code"), path + "/code"),
    )


def _parse_note(raw: dict[str, JsonValue], path: str) -> NoteItem:
    _keys(raw, {"kind", "id", "title", "body", "target", "offset", "role"}, path)
    return NoteItem(
        id=ItemId(_ident(raw.get("id"), path + "/id")),
        title=_text(raw.get("title"), path + "/title"),
        body=_text(raw.get("body", ""), path + "/body", required=False),
        role=_role(raw, path),
        target=EntityId(_ident(raw.get("target"), path + "/target")),
        offset=_point(raw["offset"], path + "/offset", -4000, 4000) if "offset" in raw else Point(14, -24),
    )


def _parse_items(
    raw_items: list[JsonValue],
    path: str,
    identifier: str,
    entity_shapes: dict[EntityId, _EntityShape],
    entity_views: dict[EntityId, set[str]],
    item_count: int,
) -> tuple[tuple[DiagramItem, ...], int]:
    item_count += len(raw_items)
    if item_count > MAX_ITEMS:
        _reject("/views", f"contains more than {MAX_ITEMS} items total")
    local_ids: set[str] = set()
    parsed: list[DiagramItem] = []
    for index, raw_item in enumerate(raw_items):
        item_path = f"{path}/{index}"
        item_obj = _object(raw_item, item_path)
        kind = item_obj.get("kind")
        item: DiagramItem
        if kind == "node":
            item = _parse_node(item_obj, item_path)
            shape = _EntityShape(item.title, item.body, item.role, item.state, item.badge, item.code)
            existing = entity_shapes.get(item.id)
            if existing is not None and existing != shape:
                _reject(item_path + "/id", f"entity {item.id!r} differs from its other view occurrence")
            entity_shapes.setdefault(item.id, shape)
            entity_views.setdefault(item.id, set()).add(identifier)
            local_id = str(item.id)
        elif kind == "edge":
            item = _parse_edge(item_obj, item_path)
            local_id = str(item.id)
        elif kind == "group":
            item = _parse_group(item_obj, item_path)
            local_id = str(item.id)
        elif kind == "note":
            item = _parse_note(item_obj, item_path)
            local_id = str(item.id)
        elif kind == "stack":
            item = _parse_stack(item_obj, item_path)
            local_id = str(item.id)
        else:
            _reject(item_path + "/kind", "expected node, edge, group, note, or stack")
        if local_id in local_ids:
            _reject(item_path + "/id", f"duplicate ID {local_id!r} in this view")
        local_ids.add(local_id)
        parsed.append(item)
    nodes = {item.id: item for item in parsed if isinstance(item, NodeItem)}
    for index, item in enumerate(parsed):
        item_path = f"{path}/{index}"
        if isinstance(item, EdgeItem):
            for field, entity, port in (
                ("from", item.from_entity, item.from_port),
                ("to", item.to_entity, item.to_port),
            ):
                if entity not in nodes:
                    _reject(f"{item_path}/{field}", f"unknown node {entity!r}")
                if port is not None and port not in {entry.id for entry in nodes[entity].ports}:
                    _reject(f"{item_path}/{field}_port", f"node {entity!r} has no such port")
        elif isinstance(item, GroupItem):
            for member_index, member in enumerate(item.members):
                if member not in nodes:
                    _reject(f"{item_path}/members/{member_index}", f"unknown node {member!r} in this view")
        elif isinstance(item, NoteItem) and item.target not in nodes:
            _reject(f"{item_path}/target", f"unknown node {item.target!r} in this view")
    return tuple(parsed), item_count


def _parse_view(
    raw: JsonValue,
    path: str,
    view_ids: set[str],
    entity_shapes: dict[EntityId, _EntityShape],
    entity_views: dict[EntityId, set[str]],
    item_count: int,
) -> tuple[View, int]:
    view_obj = _object(raw, path)
    _keys(view_obj, {"id", "title", "summary", "layout", "items", "compact"}, path)
    identifier = ViewId(_ident(view_obj.get("id"), path + "/id"))
    if identifier in view_ids:
        _reject(path + "/id", f"duplicate ID {identifier!r}")
    view_ids.add(identifier)
    title = _text(view_obj.get("title"), path + "/title")
    summary = _text(view_obj.get("summary", ""), path + "/summary", required=False)
    layout = _parse_layout(view_obj.get("layout", {"kind": "grid"}), path + "/layout")
    raw_items = _array(view_obj.get("items"), path + "/items", MAX_ITEMS)
    parsed, item_count = _parse_items(raw_items, path + "/items", str(identifier), entity_shapes, entity_views, item_count)
    compact_layout: GridLayout | None = None
    compact_items: tuple[DiagramItem, ...] = ()
    if "compact" in view_obj:
        compact_path = path + "/compact"
        compact_obj = _object(view_obj["compact"], compact_path)
        _keys(compact_obj, {"layout", "items"}, compact_path)
        compact_layout = _parse_layout(compact_obj.get("layout", {"kind": "grid"}), compact_path + "/layout")
        raw_compact = _array(compact_obj.get("items"), compact_path + "/items", MAX_ITEMS)
        compact_items, item_count = _parse_items(raw_compact, compact_path + "/items", str(identifier), entity_shapes, entity_views, item_count)
        wide_nodes = {item.id for item in parsed if isinstance(item, NodeItem)}
        compact_nodes = {item.id for item in compact_items if isinstance(item, NodeItem)}
        if compact_nodes != wide_nodes:
            missing = ", ".join(sorted(str(node) for node in wide_nodes - compact_nodes)) or "none"
            extra = ", ".join(sorted(str(node) for node in compact_nodes - wide_nodes)) or "none"
            _reject(compact_path + "/items", f"compact view must contain the same nodes; missing: {missing}; extra: {extra}")
        wide_stacks = {item.id: item for item in parsed if isinstance(item, StackItem)}
        compact_stacks = {item.id: item for item in compact_items if isinstance(item, StackItem)}
        if set(wide_stacks) != set(compact_stacks):
            missing = ", ".join(sorted(str(stack) for stack in set(wide_stacks) - set(compact_stacks))) or "none"
            extra = ", ".join(sorted(str(stack) for stack in set(compact_stacks) - set(wide_stacks))) or "none"
            _reject(compact_path + "/items", f"compact view must contain the same stacks; missing: {missing}; extra: {extra}")
        for stack_id, wide_stack in wide_stacks.items():
            compact_stack = compact_stacks[stack_id]
            if (
                wide_stack.title,
                wide_stack.segments,
                wide_stack.width,
                wide_stack.height,
                wide_stack.role,
                wide_stack.code,
            ) != (
                compact_stack.title,
                compact_stack.segments,
                compact_stack.width,
                compact_stack.height,
                compact_stack.role,
                compact_stack.code,
            ):
                _reject(compact_path + "/items", f"stack {stack_id!r} differs from its other view occurrence")
    view = View(identifier, title, summary, layout, parsed, compact_layout, compact_items)
    return view, item_count


def _parse_block(
    raw: JsonValue,
    path: str,
    view_ids: set[str],
    entity_views: dict[EntityId, set[str]],
    used_views: set[str],
) -> Block:
    block = _object(raw, path)
    kind = block.get("kind")
    if kind == "diagram":
        _keys(block, {"kind", "view"}, path)
        view = ViewId(_ident(block.get("view"), path + "/view"))
        if view not in view_ids:
            _reject(path + "/view", f"unknown view {view!r}")
        used_views.add(str(view))
        return DiagramBlock(view)
    if kind == "link":
        _keys(block, {"kind", "label", "view", "entity"}, path)
        label = _text(block.get("label"), path + "/label")
        view = ViewId(_ident(block.get("view"), path + "/view"))
        entity = EntityId(_ident(block.get("entity"), path + "/entity"))
        if view not in view_ids:
            _reject(path + "/view", f"unknown view {view!r}")
        if str(view) not in entity_views.get(entity, set()):
            _reject(path + "/entity", f"entity {entity!r} does not occur in view {view!r}")
        used_views.add(str(view))
        return LinkBlock(label, view, entity)
    if kind in {"prose", "takeaway"}:
        _keys(block, {"kind", "text"}, path)
        text = _text(block.get("text"), path + "/text")
        return ProseBlock(text) if kind == "prose" else TakeawayBlock(text)
    if kind == "depth":
        _keys(block, {"kind", "label", "text"}, path)
        label = _text(block.get("label"), path + "/label", limit=90)
        if any(character in "\n\t" for character in label):
            _reject(path + "/label", "must be a single line")
        return DepthBlock(label, _text(block.get("text"), path + "/text", limit=MAX_DEPTH_TEXT))
    if kind == "check":
        _keys(block, {"kind", "text"}, path)
        return CheckBlock(_text(block.get("text"), path + "/text"))
    if kind == "evidence":
        _keys(block, {"kind", "claim", "source", "status"}, path)
        return EvidenceBlock(
            _text(block.get("claim"), path + "/claim"),
            _text(block.get("source"), path + "/source"),
            _text(block.get("status"), path + "/status"),
        )
    _reject(path + "/kind", "expected prose, diagram, link, takeaway, evidence, depth, or check")


def _parse_section(
    raw: JsonValue,
    path: str,
    view_ids: set[str],
    entity_views: dict[EntityId, set[str]],
    used_views: set[str],
    section_ids: set[str],
) -> Section:
    section = _object(raw, path)
    _keys(section, {"id", "heading", "blocks"}, path)
    identifier = SectionId(_ident(section.get("id"), path + "/id"))
    if identifier in section_ids:
        _reject(path + "/id", f"duplicate ID {identifier!r}")
    section_ids.add(identifier)
    heading = _text(section.get("heading", ""), path + "/heading", required=False)
    blocks_raw = _array(section.get("blocks"), path + "/blocks", MAX_BLOCKS)
    if not blocks_raw:
        _reject(path + "/blocks", "must contain at least one block")
    blocks = tuple(_parse_block(block, f"{path}/blocks/{index}", view_ids, entity_views, used_views) for index, block in enumerate(blocks_raw))
    return Section(identifier, heading, blocks)


def parse_plan(source: str) -> Result[Plan]:
    try:
        byte_length = len(source.encode("utf-8"))
    except UnicodeEncodeError:
        return Err((Problem("/", "source contains an invalid Unicode surrogate"),))
    if byte_length > MAX_SOURCE_BYTES:
        return Err((Problem("/", f"source exceeds {MAX_SOURCE_BYTES} bytes"),))
    try:
        wild = json.loads(
            source,
            object_pairs_hook=_unique_object,
            parse_constant=_bad_constant,
        )
        raw = cast(JsonValue, wild)
        root = _object(raw, "/")
        _keys(root, {"version", "title", "status", "summary", "source_note", "views", "sections", "steps"}, "/")
        version = root.get("version")
        if not isinstance(version, int) or isinstance(version, bool) or version != 1:
            _reject("/version", "expected version 1")
        title = _text(root.get("title"), "/title")
        summary = _text(root.get("summary", ""), "/summary", required=False)
        status = _text(root.get("status", ""), "/status", required=False, limit=120)
        source_note = _text(root.get("source_note", ""), "/source_note", required=False)
        raw_views = _array(root.get("views"), "/views", MAX_VIEWS)
        if not raw_views:
            _reject("/views", "must contain at least one view")
        view_ids: set[str] = set()
        entity_shapes: dict[EntityId, _EntityShape] = {}
        entity_views: dict[EntityId, set[str]] = {}
        views: list[View] = []
        item_count = 0
        for index, raw_view in enumerate(raw_views):
            view, item_count = _parse_view(raw_view, f"/views/{index}", view_ids, entity_shapes, entity_views, item_count)
            views.append(view)
        raw_sections = _array(root.get("sections"), "/sections", MAX_SECTIONS)
        if not raw_sections:
            _reject("/sections", "must contain at least one editorial section")
        used_views: set[str] = set()
        section_ids: set[str] = set()
        sections = tuple(
            _parse_section(raw_section, f"/sections/{index}", view_ids, entity_views, used_views, section_ids) for index, raw_section in enumerate(raw_sections)
        )
        unused = sorted(view_ids - used_views)
        if unused:
            _reject("/views", "unplaced view(s) in sections: " + ", ".join(unused))
        raw_steps = _array(root.get("steps", []), "/steps", MAX_STEPS)
        step_ids: set[str] = set()
        steps: list[Step] = []
        for index, raw_step in enumerate(raw_steps):
            path = f"/steps/{index}"
            step_obj = _object(raw_step, path)
            _keys(step_obj, {"id", "title", "focus"}, path)
            identifier = StepId(_ident(step_obj.get("id"), path + "/id"))
            if identifier in step_ids:
                _reject(path + "/id", f"duplicate ID {identifier!r}")
            step_ids.add(identifier)
            focus_raw = _array(step_obj.get("focus", []), path + "/focus", MAX_ITEMS)
            if not focus_raw:
                _reject(path + "/focus", "must focus at least one entity")
            focus: list[EntityId] = []
            for focus_index, raw_entity in enumerate(focus_raw):
                entity = EntityId(_ident(raw_entity, f"{path}/focus/{focus_index}"))
                if entity not in entity_shapes:
                    _reject(f"{path}/focus/{focus_index}", f"unknown entity {entity!r}")
                focus.append(entity)
            steps.append(Step(identifier, _text(step_obj.get("title"), path + "/title"), tuple(focus)))
        return Ok(Plan(1, title, summary, source_note, tuple(views), sections, tuple(steps), status))
    except _Reject as rejected:
        return Err((rejected.problem,))
    except json.JSONDecodeError as error:
        return Err((Problem("/", f"line {error.lineno}, column {error.colno}: {error.msg}"),))
    except RecursionError:
        return Err((Problem("/", "JSON nesting is too deep"),))
    except ValueError as error:
        return Err((Problem("/", str(error)),))
