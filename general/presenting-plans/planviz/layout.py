from __future__ import annotations

import math
from dataclasses import dataclass, replace
from itertools import pairwise

from .domain import (
    DiagramItem,
    EdgeItem,
    EntityId,
    Err,
    GroupItem,
    NodeItem,
    NoteItem,
    Ok,
    PortId,
    PortSide,
    Problem,
    Result,
    Route,
    StackItem,
    StackSegment,
    TextStyle,
    View,
)
from .markup import split_styled_segments
from .metrics import mono_width, text_width

MAX_DIAGRAM_UNITS = 2200.0
NODE_PADDING = 28.0
MIN_NODE_WIDTH = 180.0
MAX_AUTO_NODE_WIDTH = 340.0
MIN_NODE_HEIGHT = 82.0
TITLE_SIZE = 14.0
TITLE_LINE = 19.0
BODY_SIZE = 13.0
BODY_LINE = 19.0
BODY_GAP = 4.0
NODE_PAD_Y = 13.0
CODE_SIZE = 12.0
CHIP_PAD = 8.0
LABEL_SIZE = 12.0
GROUP_TITLE_SIZE = 12.5
LANE_INSET = 10.0
CORNER_RADIUS = 7.0
GROUP_CLEARANCE = 14.0


@dataclass(frozen=True, slots=True)
class BodyRun:
    text: str
    style: TextStyle
    x: float
    width: float


type BodyLine = tuple[BodyRun, ...]


@dataclass(frozen=True, slots=True)
class Box:
    x: float
    y: float
    width: float
    height: float

    @property
    def right(self) -> float:
        return self.x + self.width

    @property
    def bottom(self) -> float:
        return self.y + self.height

    @property
    def center_x(self) -> float:
        return self.x + self.width / 2

    @property
    def center_y(self) -> float:
        return self.y + self.height / 2


@dataclass(frozen=True, slots=True)
class Point:
    x: float
    y: float


@dataclass(frozen=True, slots=True)
class PositionedNode:
    item: NodeItem
    box: Box
    title_lines: tuple[str, ...]
    body_lines: tuple[BodyLine, ...]
    ports: tuple[tuple[PortId, Point], ...]
    text_top: float


@dataclass(frozen=True, slots=True)
class PositionedGroup:
    item: GroupItem
    box: Box
    title_lines: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class PositionedNote:
    item: NoteItem
    box: Box
    title_lines: tuple[str, ...]
    body_lines: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class PositionedStackSegment:
    segment: StackSegment
    box: Box
    label_lines: tuple[str, ...]
    detail_lines: tuple[str, ...]


@dataclass(frozen=True, slots=True)
class PositionedStack:
    item: StackItem
    box: Box
    title_lines: tuple[str, ...]
    segments: tuple[PositionedStackSegment, ...]


@dataclass(frozen=True, slots=True)
class RoutedEdge:
    item: EdgeItem
    path: str
    points: tuple[Point, ...]
    label_lines: tuple[str, ...]
    label_x: float
    label_first_y: float


@dataclass(frozen=True, slots=True)
class ViewGeometry:
    view_id: str
    min_x: float
    min_y: float
    width: float
    height: float
    nodes: tuple[PositionedNode, ...]
    groups: tuple[PositionedGroup, ...]
    notes: tuple[PositionedNote, ...]
    stacks: tuple[PositionedStack, ...]
    edges: tuple[RoutedEdge, ...]


def wrap_text(value: str, limit: int) -> tuple[str, ...]:
    result: list[str] = []
    for paragraph in value.splitlines() or [""]:
        row = ""
        for word in paragraph.split():
            chunks = [word[start : start + limit] for start in range(0, len(word), limit)] or [""]
            for chunk in chunks:
                candidate = chunk if not row else row + " " + chunk
                if len(candidate) > limit and row:
                    result.append(row)
                    row = chunk
                else:
                    row = candidate
        result.append(row)
    return tuple(result)


def run_width(text: str, style: TextStyle) -> float:
    if style is TextStyle.CODE:
        return mono_width(text, CODE_SIZE) + CHIP_PAD
    return text_width(text, BODY_SIZE, bold=style is TextStyle.STRONG)


SPACE_WIDTH = text_width(" ", BODY_SIZE)


@dataclass(frozen=True, slots=True)
class _Token:
    text: str
    style: TextStyle
    spaced: bool
    width: float


def _split_to_fit(text: str, style: TextStyle, limit: float) -> list[str]:
    pieces: list[str] = []
    current = ""
    for character in text:
        if current and run_width(current + character, style) > limit:
            pieces.append(current)
            current = character
        else:
            current += character
    if current:
        pieces.append(current)
    return pieces


def _tokens(paragraph: str, limit: float) -> list[_Token]:
    raw: list[tuple[str, TextStyle, bool]] = []
    spaced = False
    for text, style in split_styled_segments(paragraph):
        if style is TextStyle.CODE:
            raw.append((text, style, spaced))
            spaced = False
            continue
        spaced = spaced or text[:1].isspace()
        for word in text.split():
            if word in ("·", "+", "→") and raw and raw[-1][1] is style:
                before = raw[-1]
                raw[-1] = (f"{before[0]} {word}", style, before[2])
            else:
                raw.append((word, style, spaced))
            spaced = True
        spaced = text[-1:].isspace()
    tokens: list[_Token] = []
    for text, style, has_space in raw:
        for index, piece in enumerate(_split_to_fit(text, style, limit)):
            tokens.append(_Token(piece, style, has_space and index == 0, run_width(piece, style)))
    return tokens


def _fill(tokens: list[_Token], limit: float) -> list[list[_Token]]:
    lines: list[list[_Token]] = [[]]
    used = 0.0
    for token in tokens:
        space = SPACE_WIDTH if lines[-1] and token.spaced else 0.0
        if lines[-1] and used + space + token.width > limit:
            lines.append([])
            used = space = 0.0
        lines[-1].append(token)
        used += space + token.width
    return lines


def _balanced(tokens: list[_Token], limit: float) -> list[list[_Token]]:
    best = _fill(tokens, limit)
    if len(best) == 1:
        return best
    narrower = limit - 4
    while narrower > limit / 2:
        attempt = _fill(tokens, narrower)
        if len(attempt) > len(best):
            break
        best = attempt
        narrower -= 4
    return best


def _join_runs(tokens: list[_Token]) -> BodyLine:
    runs: list[BodyRun] = []
    x = 0.0
    for token in tokens:
        gap = SPACE_WIDTH if runs and token.spaced else 0.0
        last = runs[-1] if runs else None
        if last is not None and last.style is token.style and token.style is not TextStyle.CODE:
            joined = f"{last.text}{' ' if gap else ''}{token.text}"
            runs[-1] = replace(last, text=joined, width=last.width + gap + token.width)
        else:
            runs.append(BodyRun(token.text, token.style, x + gap, token.width))
        x += gap + token.width
    return tuple(runs)


def wrap_body(value: str, limit: float) -> tuple[BodyLine, ...]:
    """Wrap body text into lines of styled runs, breaking only between words when they fit."""
    lines: list[BodyLine] = []
    for paragraph in value.splitlines() or [""]:
        lines.extend(_join_runs(line) for line in _balanced(_tokens(paragraph, limit), limit))
    return tuple(lines)


def wrap_title(value: str, limit: float) -> tuple[str, ...]:
    result: list[str] = []
    for paragraph in value.splitlines() or [""]:
        words: list[str] = []
        for word in paragraph.split():
            current = ""
            for character in word:
                if current and text_width(current + character, TITLE_SIZE, bold=True) > limit:
                    words.append(current)
                    current = ""
                current += character
            words.append(current)
        row = ""
        for word in words:
            candidate = f"{row} {word}" if row else word
            if row and text_width(candidate, TITLE_SIZE, bold=True) > limit:
                result.append(row)
                row = word
            else:
                row = candidate
        result.append(row)
    return tuple(result)


def natural_node_width(item: NodeItem) -> float:
    longest = max(len(item.title), len(item.body))
    return min(MAX_AUTO_NODE_WIDTH, max(MIN_NODE_WIDTH, 48 + longest * 7.8))


def node_text(item: NodeItem, width: float) -> tuple[tuple[str, ...], tuple[BodyLine, ...]]:
    limit = max(24.0, width - NODE_PADDING)
    return wrap_title(item.title, limit), wrap_body(item.body, limit) if item.body else ()


def text_block_height(title_lines: tuple[str, ...], body_lines: tuple[BodyLine, ...]) -> float:
    return len(title_lines) * TITLE_LINE + (BODY_GAP + len(body_lines) * BODY_LINE if body_lines else 0.0)


def node_height(item: NodeItem, title_lines: tuple[str, ...], body_lines: tuple[BodyLine, ...]) -> float:
    port_height = 14 if item.ports else 0
    return max(MIN_NODE_HEIGHT, 2 * NODE_PAD_Y + text_block_height(title_lines, body_lines) + port_height)


def port_placements(item: NodeItem, box: Box) -> tuple[tuple[PortId, Point], ...]:
    placements: list[tuple[PortId, Point]] = []
    for side in PortSide:
        on_side = [port for port in item.ports if port.side == side]
        for index, port in enumerate(on_side):
            fraction = (index + 1) / (len(on_side) + 1)
            if side == PortSide.LEFT:
                point = Point(box.x, box.y + box.height * fraction)
            elif side == PortSide.RIGHT:
                point = Point(box.right, box.y + box.height * fraction)
            elif side == PortSide.TOP:
                point = Point(box.x + box.width * fraction, box.y)
            else:
                point = Point(box.x + box.width * fraction, box.bottom)
            placements.append((port.id, point))
    return tuple(placements)


def group_bounds(item: GroupItem, node_boxes: dict[EntityId, Box]) -> tuple[Box, tuple[str, ...]]:
    members = [node_boxes[member] for member in item.members]
    title_lines = wrap_text(item.title, 36)
    x = min(box.x for box in members) - 18
    y = min(box.y for box in members) - 18 - 15 * len(title_lines)
    title_width = max(text_width(line, GROUP_TITLE_SIZE, bold=True) for line in title_lines) + 24
    right = max(max(box.right for box in members) + 18, x + title_width)
    bottom = max(box.bottom for box in members) + 18
    return Box(x, y, right - x, bottom - y), title_lines


def group_title_box(group: PositionedGroup) -> Box:
    width = max(text_width(line, GROUP_TITLE_SIZE, bold=True) for line in group.title_lines)
    return Box(group.box.x + 12, group.box.y + 9, width, 15.0 * len(group.title_lines))


def note_dimensions(item: NoteItem) -> tuple[float, float, tuple[str, ...], tuple[str, ...]]:
    title_lines = wrap_text(item.title, 22)
    body_lines = wrap_text(item.body, 26) if item.body else ()
    lines = title_lines + body_lines
    width = min(300.0, max(180.0, 24 + max(len(line) for line in lines) * 7.8))
    height = 14 + len(title_lines) * 16 + len(body_lines) * 15
    return width, height, title_lines, body_lines


def note_box(item: NoteItem, node_boxes: dict[EntityId, Box]) -> tuple[Box, tuple[str, ...], tuple[str, ...]]:
    target = node_boxes[item.target]
    width, height, title_lines, body_lines = note_dimensions(item)
    return (
        Box(target.right + 8 + item.offset.x, max(16.0, target.y + item.offset.y), width, height),
        title_lines,
        body_lines,
    )


def auto_side(source: Box, target: Box) -> PortSide:
    dx = target.center_x - source.center_x
    dy = target.center_y - source.center_y
    if abs(dx) >= abs(dy):
        return PortSide.RIGHT if dx >= 0 else PortSide.LEFT
    return PortSide.BOTTOM if dy >= 0 else PortSide.TOP


def point_on_side(box: Box, side: PortSide, index: int, count: int) -> Point:
    fraction = (index + 1) / (count + 1)
    if side == PortSide.LEFT:
        return Point(box.x, box.y + box.height * fraction)
    if side == PortSide.RIGHT:
        return Point(box.right, box.y + box.height * fraction)
    if side == PortSide.TOP:
        return Point(box.x + box.width * fraction, box.y)
    return Point(box.x + box.width * fraction, box.bottom)


def format_number(value: float) -> str:
    rounded = round(value, 2)
    if rounded == 0:
        rounded = 0.0
    return f"{rounded:.2f}".rstrip("0").rstrip(".")


def _clean_polyline(points: tuple[Point, ...]) -> tuple[Point, ...]:
    cleaned: list[Point] = []
    for point in points:
        if cleaned and abs(cleaned[-1].x - point.x) < 0.01 and abs(cleaned[-1].y - point.y) < 0.01:
            continue
        cleaned.append(point)
    merged: list[Point] = []
    for point in cleaned:
        if len(merged) >= 2:
            last, before = merged[-1], merged[-2]
            collinear = (abs(before.x - last.x) < 0.01 and abs(last.x - point.x) < 0.01) or (abs(before.y - last.y) < 0.01 and abs(last.y - point.y) < 0.01)
            if collinear:
                merged[-1] = point
                continue
        merged.append(point)
    return tuple(merged)


def _free_lane(low: float, high: float, blocked: list[tuple[float, float]]) -> float | None:
    low, high = low + LANE_INSET, high - LANE_INSET
    if high <= low:
        return None
    centre = (low + high) / 2
    if not any(start < centre < end for start, end in blocked):
        return centre
    lanes: list[tuple[float, float]] = []
    cursor = low
    for start, end in sorted(blocked):
        if start > cursor:
            lanes.append((cursor, min(start, high)))
        cursor = max(cursor, end)
        if cursor >= high:
            break
    if cursor < high:
        lanes.append((cursor, high))
    if not lanes:
        return None
    start, end = max(lanes, key=lambda lane: lane[1] - lane[0])
    return (start + end) / 2


def _aligned_points(source: Box, target: Box, obstacles: tuple[Box, ...]) -> tuple[Point, ...] | None:
    margin = LANE_INSET
    if target.y >= source.bottom or target.bottom <= source.y:
        top, bottom = (source.bottom, target.y) if target.y >= source.bottom else (target.bottom, source.y)
        blocked = [(box.x - margin, box.right + margin) for box in obstacles if box.y < bottom and box.bottom > top]
        x = _free_lane(max(source.x, target.x), min(source.right, target.right), blocked)
        if x is None:
            return None
        return (Point(x, source.bottom), Point(x, target.y)) if target.y >= source.bottom else (Point(x, source.y), Point(x, target.bottom))
    if target.x >= source.right or target.right <= source.x:
        left, right = (source.right, target.x) if target.x >= source.right else (target.right, source.x)
        blocked = [(box.y - margin, box.bottom + margin) for box in obstacles if box.x < right and box.right > left]
        y = _free_lane(max(source.y, target.y), min(source.bottom, target.bottom), blocked)
        if y is None:
            return None
        return (Point(source.right, y), Point(target.x, y)) if target.x >= source.right else (Point(source.x, y), Point(target.right, y))
    return None


def _branch_points(source: Box, target: Box) -> tuple[Point, ...] | None:
    inset = target.x - source.x
    if inset < 24 or target.center_y <= source.bottom:
        return None
    lane = source.x + min(24.0, inset / 2)
    return (Point(lane, source.bottom), Point(lane, target.center_y), Point(target.x, target.center_y))


def _bent_points(start: Point, end: Point, across: bool) -> tuple[Point, ...]:
    if abs(end.x - start.x) < 2.0 or abs(end.y - start.y) < 2.0:
        return (start, end)
    if across:
        middle_x = (start.x + end.x) / 2
        return _clean_polyline((start, Point(middle_x, start.y), Point(middle_x, end.y), end))
    middle_y = (start.y + end.y) / 2
    return _clean_polyline((start, Point(start.x, middle_y), Point(end.x, middle_y), end))


def _points_clear(points: tuple[Point, ...], obstacles: tuple[Box, ...]) -> bool:
    return not any(_segment_hits_box_interior(first, second, box, 0.0) for first, second in pairwise(points) for box in obstacles)


def _bent_around(source: Box, target: Box, obstacles: tuple[Box, ...]) -> tuple[Point, ...]:
    side = auto_side(source, target)
    default_across = side in (PortSide.LEFT, PortSide.RIGHT)
    options: list[tuple[Point, ...]] = []
    for across in (default_across, not default_across):
        if across:
            forward = target.center_x >= source.center_x
            clear_of_each_other = target.x >= source.right if forward else target.right <= source.x
            sides = (PortSide.RIGHT, PortSide.LEFT) if forward else (PortSide.LEFT, PortSide.RIGHT)
        else:
            forward = target.center_y >= source.center_y
            clear_of_each_other = target.y >= source.bottom if forward else target.bottom <= source.y
            sides = (PortSide.BOTTOM, PortSide.TOP) if forward else (PortSide.TOP, PortSide.BOTTOM)
        points = _bent_points(point_on_side(source, sides[0], 0, 1), point_on_side(target, sides[1], 0, 1), across)
        if not options or clear_of_each_other:
            options.append(points)
    return next((points for points in options if _points_clear(points, obstacles)), options[0])


def _polyline_path(points: tuple[Point, ...]) -> str:
    parts = [f"M {format_number(points[0].x)} {format_number(points[0].y)}"]
    for before, corner, after in zip(points, points[1:], points[2:], strict=False):
        lead = math.hypot(corner.x - before.x, corner.y - before.y)
        tail = math.hypot(after.x - corner.x, after.y - corner.y)
        radius = min(CORNER_RADIUS, lead / 2, tail / 2)
        enter = Point(corner.x + (before.x - corner.x) * radius / lead, corner.y + (before.y - corner.y) * radius / lead)
        leave = Point(corner.x + (after.x - corner.x) * radius / tail, corner.y + (after.y - corner.y) * radius / tail)
        parts.append(f"L {format_number(enter.x)} {format_number(enter.y)}")
        parts.append(f"Q {format_number(corner.x)} {format_number(corner.y)} {format_number(leave.x)} {format_number(leave.y)}")
    parts.append(f"L {format_number(points[-1].x)} {format_number(points[-1].y)}")
    return " ".join(parts)


def _curve_path(start: Point, end: Point) -> str:
    if abs(end.x - start.x) >= abs(end.y - start.y):
        middle_x = (start.x + end.x) / 2
        first, second = Point(middle_x, start.y), Point(middle_x, end.y)
    else:
        middle_y = (start.y + end.y) / 2
        first, second = Point(start.x, middle_y), Point(end.x, middle_y)
    return (
        f"M {format_number(start.x)} {format_number(start.y)} C {format_number(first.x)} {format_number(first.y)} "
        f"{format_number(second.x)} {format_number(second.y)} {format_number(end.x)} {format_number(end.y)}"
    )


def route_edge(item: EdgeItem, nodes: dict[EntityId, PositionedNode], obstacles: tuple[Box, ...] = ()) -> RoutedEdge:
    source = nodes[item.from_entity]
    target = nodes[item.to_entity]

    def endpoint(node: PositionedNode, other: PositionedNode, port_id: PortId | None) -> Point:
        for declared, point in node.ports:
            if declared == port_id:
                return point
        return point_on_side(node.box, auto_side(node.box, other.box), 0, 1)

    start = endpoint(source, target, item.from_port)
    end = endpoint(target, source, item.to_port)
    automatic = item.from_port is None and item.to_port is None
    points: tuple[Point, ...] | None = None
    if automatic and item.route == Route.BRANCH:
        points = _branch_points(source.box, target.box)
    elif automatic and item.route in (Route.STRAIGHT, Route.ORTHOGONAL):
        points = _aligned_points(source.box, target.box, obstacles)
    if points is None:
        if item.route in (Route.STRAIGHT, Route.CURVE):
            points = (start, end)
        elif automatic:
            points = _bent_around(source.box, target.box, obstacles)
        else:
            points = _bent_points(start, end, abs(end.x - start.x) >= abs(end.y - start.y))
    path = _curve_path(start, end) if item.route == Route.CURVE else _polyline_path(points)
    label_lines = wrap_text(item.label, 24) if item.label else ()
    label_x = (points[0].x + points[-1].x) / 2
    label_first_y = (points[0].y + points[-1].y) / 2 - 7 - (len(label_lines) - 1) * 7
    return RoutedEdge(item, path, points, label_lines, label_x, label_first_y)


def label_box(edge: RoutedEdge) -> Box | None:
    if not edge.label_lines:
        return None
    width = _label_width(edge)
    return Box(edge.label_x - width / 2, edge.label_first_y - 11, width, _label_height(edge))


def _label_width(edge: RoutedEdge) -> float:
    return max(text_width(line, LABEL_SIZE, bold=True) for line in edge.label_lines) + 4


def _label_height(edge: RoutedEdge) -> float:
    return (len(edge.label_lines) - 1) * 14 + 14


def _boxes_overlap(first: Box, second: Box, margin: float) -> bool:
    return (
        first.x < second.x + second.width + margin
        and first.x + first.width > second.x - margin
        and first.y < second.y + second.height + margin
        and first.y + first.height > second.y - margin
    )


def _label_candidates(edge: RoutedEdge, width: float, height: float) -> list[Box]:
    segments = sorted(
        pairwise(edge.points),
        key=lambda pair: abs(pair[1].x - pair[0].x) + abs(pair[1].y - pair[0].y),
        reverse=True,
    )
    beside: list[Box] = []
    on_line: list[Box] = []
    lifted: list[Box] = []
    for start, end in segments:
        upright = abs(end.x - start.x) < abs(end.y - start.y)
        length = abs(end.x - start.x) + abs(end.y - start.y)
        for fraction in (0.5, 0.35, 0.65):
            left = start.x + (end.x - start.x) * fraction - width / 2
            top = start.y + (end.y - start.y) * fraction - height / 2
            if upright:
                beside.append(Box(left + width / 2 + 7, top, width, height))
                beside.append(Box(left - width / 2 - 7, top, width, height))
            else:
                beside.append(Box(left, top - height / 2 - 5, width, height))
                beside.append(Box(left, top + height / 2 + 6, width, height))
            if length >= (height if upright else width) + 36:
                on_line.append(Box(left, top, width, height))
            for lift in (height / 2 + 7, width / 2 + 10, 46.0, 74.0, 110.0):
                lifted.append(Box(left, top - lift, width, height))
                lifted.append(Box(left, top + lift, width, height))
                lifted.append(Box(left - lift, top, width, height))
                lifted.append(Box(left + lift, top, width, height))
    return beside + on_line + lifted


def place_edge_labels(
    edges: tuple[RoutedEdge, ...],
    obstacles: tuple[Box, ...],
) -> tuple[RoutedEdge, ...]:
    """Place each edge label at the first collision-free spot along its path.

    A spot inside the bounds of the drawn boxes wins over one that would widen
    the diagram. If nothing is free, the on-path midpoint stays and the geometry
    linter reports the overlap.
    """
    placed: list[RoutedEdge] = []
    taken: list[Box] = []
    left = min((box.x for box in obstacles), default=0.0)
    right = max((box.right for box in obstacles), default=0.0)
    for edge in edges:
        if not edge.label_lines:
            placed.append(edge)
            continue
        width, height = _label_width(edge), _label_height(edge)
        lines = tuple(pair for other in edges if other is not edge for pair in pairwise(other.points))

        def is_free(box: Box, lines: tuple[tuple[Point, Point], ...] = lines) -> bool:
            return not any(_boxes_overlap(box, other, 2.0) for other in (*obstacles, *taken)) and not any(
                _segment_hits_box_interior(start, end, box, 0.0) for start, end in lines
            )

        free = [box for box in _label_candidates(edge, width, height) if is_free(box)]
        chosen = next((box for box in free if box.x >= left - 8 and box.right <= right + 8), free[0] if free else None)
        if chosen is None:
            placed.append(edge)
            fallback = label_box(edge)
            if fallback is not None:
                taken.append(fallback)
            continue
        placed.append(replace(edge, label_x=chosen.x + width / 2, label_first_y=chosen.y + 11))
        taken.append(chosen)
    return tuple(placed)


def _segment_hits_box_interior(start: Point, end: Point, box: Box, margin: float) -> bool:
    steps = max(2, int((abs(end.x - start.x) + abs(end.y - start.y)) / 4))
    for step in range(1, steps):
        fraction = step / steps
        x = start.x + (end.x - start.x) * fraction
        y = start.y + (end.y - start.y) * fraction
        if box.x + margin < x < box.x + box.width - margin and box.y + margin < y < box.y + box.height - margin:
            return True
    return False


def _border_normal(point: Point, box: Box) -> tuple[float, float] | None:
    on_left = abs(point.x - box.x) < 2
    on_right = abs(point.x - box.right) < 2
    on_top = abs(point.y - box.y) < 2
    on_bottom = abs(point.y - box.bottom) < 2
    if on_left and not on_top and not on_bottom:
        return (-1.0, 0.0)
    if on_right and not on_top and not on_bottom:
        return (1.0, 0.0)
    if on_top and not on_left and not on_right:
        return (0.0, -1.0)
    if on_bottom and not on_left and not on_right:
        return (0.0, 1.0)
    return None


def _enters_backwards(end: Point, previous: Point, box: Box) -> bool:
    normal = _border_normal(end, box)
    if normal is None:
        return False
    dx = end.x - previous.x
    dy = end.y - previous.y
    return dx * normal[0] + dy * normal[1] > 0.5


def _exits_backwards(start: Point, second: Point, box: Box) -> bool:
    normal = _border_normal(start, box)
    if normal is None:
        return False
    dx = second.x - start.x
    dy = second.y - start.y
    return dx * normal[0] + dy * normal[1] < -0.5


def _polyline_length(points: tuple[Point, ...]) -> float:
    return sum(abs(points[index + 1].x - points[index].x) + abs(points[index + 1].y - points[index].y) for index in range(len(points) - 1))


def lint_geometry(view: View, geometry: ViewGeometry) -> tuple[Problem, ...]:
    """Check routed geometry for the defects a reader sees as broken arrows."""
    problems: list[Problem] = []
    node_boxes = {entry.item.id: entry.box for entry in geometry.nodes}
    for entry in geometry.nodes:
        for other in geometry.nodes:
            if str(entry.item.id) >= str(other.item.id):
                continue
            if _boxes_overlap(entry.box, other.box, 1.0):
                problems.append(Problem(f"/views/{view.id}", f"node {entry.item.id!r} overlaps node {other.item.id!r}"))
    obstacles: dict[str, Box] = {}
    obstacles.update({str(entry.item.id): entry.box for entry in geometry.nodes})
    obstacles.update({str(note.item.id): note.box for note in geometry.notes})
    obstacles.update({str(stack.item.id): stack.box for stack in geometry.stacks})
    for edge in geometry.edges:
        source = node_boxes.get(edge.item.from_entity)
        target = node_boxes.get(edge.item.to_entity)
        for index in range(len(edge.points) - 1):
            start_point, end_point = edge.points[index], edge.points[index + 1]
            for obstacle_id, box in obstacles.items():
                if _segment_hits_box_interior(start_point, end_point, box, 4.0):
                    problems.append(
                        Problem(f"/views/{view.id}", f"edge {edge.item.id!r} crosses {obstacle_id!r}; move the nodes, pick ports or a different route")
                    )
        if _polyline_length(edge.points) < 24.0:
            problems.append(Problem(f"/views/{view.id}", f"edge {edge.item.id!r} is shorter than 24 units; give the arrow room to render"))
        if len(edge.points) >= 2 and source is not None and _exits_backwards(edge.points[0], edge.points[1], source):
            problems.append(
                Problem(f"/views/{view.id}", f"edge {edge.item.id!r} starts by pointing back into {edge.item.from_entity!r}; check its ports or positions")
            )
        if len(edge.points) >= 2 and target is not None and _enters_backwards(edge.points[-1], edge.points[-2], target):
            problems.append(
                Problem(f"/views/{view.id}", f"edge {edge.item.id!r} enters {edge.item.to_entity!r} pointing away from it; check its ports or positions")
            )
        crossed_titles = (
            group.item.id
            for group in geometry.groups
            if any(_segment_hits_box_interior(first, second, group_title_box(group), 0.0) for first, second in pairwise(edge.points))
        )
        problems.extend(
            Problem(f"/views/{view.id}", f"edge {edge.item.id!r} runs through the title of group {title!r}; shorten the title or move the nodes")
            for title in crossed_titles
        )
        label = label_box(edge)
        if label is not None:
            for node_id, box in node_boxes.items():
                if _boxes_overlap(label, box, 1.0):
                    problems.append(
                        Problem(
                            f"/views/{view.id}",
                            f"edge {edge.item.id!r} label {edge.item.label[:24]!r} overlaps node {node_id!r}; shorten the label, move the nodes or drop it",
                        )
                    )
    labels = [label_box(edge) for edge in geometry.edges]
    labeled = [(edge, box) for edge, box in zip(geometry.edges, labels, strict=True) if box is not None]
    for index, (edge, box) in enumerate(labeled):
        for other_edge, other_box in labeled[index + 1 :]:
            if _boxes_overlap(box, other_box, 1.0):
                problems.append(Problem(f"/views/{view.id}", f"edge labels {edge.item.id!r} and {other_edge.item.id!r} overlap"))
    return tuple(problems)


def position_stack(item: StackItem, view_id: str) -> Result[PositionedStack]:
    box = Box(item.at.x, item.at.y, item.width, item.height)
    title_limit = max(8, int((item.width - 20 - (34 if item.code is not None else 0)) / 7.4))
    title_lines = wrap_text(item.title, title_limit) if item.title else ()
    title_height = len(title_lines) * 15 + (6 if title_lines else 0)
    gaps = 4 * (len(item.segments) - 1)
    usable = item.height - title_height - gaps
    total_weight = sum(segment.weight for segment in item.segments)
    if usable <= 0 or total_weight <= 0:
        return Err((Problem(f"/views/{view_id}", f"stack {item.id!r} has no height for its segments"),))
    label_limit = max(6, int((item.width - 20) / 7.3))
    detail_limit = max(8, int((item.width - 20) / 7.3))
    cursor = box.y + title_height
    positioned: list[PositionedStackSegment] = []
    for index, segment in enumerate(item.segments):
        height = usable * segment.weight / total_weight
        segment_box = Box(box.x, cursor, box.width, height)
        label_lines = wrap_text(segment.label, label_limit)
        detail_lines = wrap_text(segment.detail, detail_limit) if segment.detail else ()
        needed = 8 + len(label_lines) * 14 + ((2 + len(detail_lines) * 14) if detail_lines else 0) + 4
        if needed > height + 0.01:
            return Err(
                (
                    Problem(
                        f"/views/{view_id}",
                        f"stack {item.id!r} segment {index} needs {needed:g} units of height but has {height:.2f}",
                    ),
                )
            )
        positioned.append(PositionedStackSegment(segment, segment_box, label_lines, detail_lines))
        cursor += height + 4
    return Ok(PositionedStack(item, box, title_lines, tuple(positioned)))


def group_leads(items: tuple[DiagramItem, ...]) -> dict[EntityId, float]:
    order = [item.id for item in items if isinstance(item, NodeItem)]
    leads: dict[EntityId, float] = {}
    for group in items:
        if not isinstance(group, GroupItem):
            continue
        positions = sorted(order.index(member) for member in group.members)
        first, after = order[positions[0]], positions[-1] + 1
        leads[first] = leads.get(first, 0.0) + 18 + 15 * len(wrap_text(group.title, 36))
        if after < len(order):
            leads[order[after]] = leads.get(order[after], 0.0) + 18
    return {key: lead + GROUP_CLEARANCE for key, lead in leads.items()}


def level_rows(nodes: list[PositionedNode]) -> list[PositionedNode]:
    levelled: list[PositionedNode] = []
    for node in nodes:
        row = [other for other in nodes if abs(other.box.y - node.box.y) < 0.01]
        box = replace(node.box, height=max(other.box.height for other in row))
        text_top = min(other.text_top for other in row)
        levelled.append(replace(node, box=box, text_top=text_top, ports=port_placements(node.item, box)))
    return levelled


def layout_view(view: View, compact: bool = False) -> Result[ViewGeometry]:
    layout = view.compact_layout if compact and view.compact_layout is not None else view.layout
    items = view.compact_items if compact and view.compact_layout is not None else view.items
    node_layouts: list[PositionedNode] = []
    node_boxes: dict[EntityId, Box] = {}
    cell_width = (layout.width - 72 - layout.gap * (layout.columns - 1)) / layout.columns
    leads = group_leads(items)
    cursor_y = 40.0
    row_height = 0.0
    column = 0
    for item in items:
        if not isinstance(item, NodeItem):
            continue
        if item.at is not None:
            width = item.width if item.width is not None else natural_node_width(item)
            box = Box(item.at.x, item.at.y, width, 80)
        else:
            if layout.columns == 1 and cursor_y > 40.0:
                cursor_y += max(0.0, leads.get(item.id, 0.0) - layout.gap)
            wanted = item.width if item.width is not None else natural_node_width(item)
            width = min(wanted, cell_width - item.indent)
            box = Box(36 + column * (cell_width + layout.gap) + item.indent, cursor_y, width, 80)
        title_lines, body_lines = node_text(item, width)
        height = node_height(item, title_lines, body_lines)
        box = Box(box.x, box.y, box.width, height)
        text_top = box.y + (height - text_block_height(title_lines, body_lines)) / 2
        positioned = PositionedNode(item, box, title_lines, body_lines, port_placements(item, box), text_top)
        node_layouts.append(positioned)
        node_boxes[item.id] = box
        if item.at is None:
            row_height = max(row_height, height)
            column += 1
            if column >= layout.columns:
                column = 0
                cursor_y += row_height + layout.gap
                row_height = 0
    node_layouts = level_rows(node_layouts)
    node_boxes = {entry.item.id: entry.box for entry in node_layouts}
    nodes_by_id = {entry.item.id: entry for entry in node_layouts}
    groups: list[PositionedGroup] = []
    notes: list[PositionedNote] = []
    stacks: list[PositionedStack] = []
    for item in items:
        if isinstance(item, GroupItem):
            box, title_lines = group_bounds(item, node_boxes)
            groups.append(PositionedGroup(item, box, title_lines))
        elif isinstance(item, NoteItem):
            note_box_value, note_title, note_body = note_box(item, node_boxes)
            notes.append(PositionedNote(item, note_box_value, note_title, note_body))
        elif isinstance(item, StackItem):
            positioned_stack = position_stack(item, str(view.id))
            if not isinstance(positioned_stack, Ok):
                return positioned_stack
            stacks.append(positioned_stack.value)
    solid = node_boxes | {entry.item.id: entry.box for entry in stacks} | {entry.item.id: entry.box for entry in notes}
    edges = tuple(
        route_edge(item, nodes_by_id, tuple(box for key, box in solid.items() if key not in (item.from_entity, item.to_entity)))
        for item in items
        if isinstance(item, EdgeItem)
    )
    edges = place_edge_labels(edges, tuple(node_boxes.values()))
    boxes: list[Box] = [entry.box for entry in node_layouts]
    boxes.extend(entry.box for entry in groups)
    boxes.extend(entry.box for entry in notes)
    boxes.extend(entry.box for entry in stacks)
    for edge in edges:
        computed_label = label_box(edge)
        if computed_label is not None:
            boxes.append(replace(computed_label, x=computed_label.x + 8, width=max(0.0, computed_label.width - 16)))
    for node in node_layouts:
        for port_id, point in node.ports:
            boxes.append(Box(point.x - 5, point.y - 16, 12 + len(port_id) * 8, 22))
    left = min((box.x for box in boxes), default=0)
    top = min((box.y for box in boxes), default=0)
    right = max((box.right for box in boxes), default=layout.width)
    bottom = max((box.bottom for box in boxes), default=100)
    min_x = left - 12
    min_y = top - 12
    width = right - min_x + 12
    height = bottom - min_y + 12
    if width > MAX_DIAGRAM_UNITS or height > MAX_DIAGRAM_UNITS:
        return Err((Problem(f"/views/{view.id}", f"computed diagram exceeds {MAX_DIAGRAM_UNITS:g} units"),))
    geometry = ViewGeometry(str(view.id), min_x, min_y, width, height, tuple(node_layouts), tuple(groups), tuple(notes), tuple(stacks), edges)
    linted = lint_geometry(view, geometry)
    if linted:
        return Err(linted)
    return Ok(geometry)
