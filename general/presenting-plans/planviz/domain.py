from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from typing import Literal, NewType


class Role(StrEnum):
    KERNEL = "kernel"
    EXTENSION = "extension"
    CLIENT = "client"
    DURABLE = "durable"
    EPHEMERAL = "ephemeral"
    BOUNDARY = "boundary"
    WARNING = "warning"
    NEUTRAL = "neutral"


class NodeState(StrEnum):
    NORMAL = "normal"
    PLANNED = "planned"
    ACTIVE = "active"
    COMPLETE = "complete"
    PENDING = "pending"
    FAILED = "failed"
    UNCERTAIN = "uncertain"


class PortSide(StrEnum):
    LEFT = "left"
    RIGHT = "right"
    TOP = "top"
    BOTTOM = "bottom"


class Route(StrEnum):
    STRAIGHT = "straight"
    ORTHOGONAL = "orthogonal"
    CURVE = "curve"
    BRANCH = "branch"


class TextStyle(StrEnum):
    PLAIN = "plain"
    STRONG = "strong"
    CODE = "code"


ViewId = NewType("ViewId", str)
EntityId = NewType("EntityId", str)
ItemId = NewType("ItemId", str)
PortId = NewType("PortId", str)
SectionId = NewType("SectionId", str)
StepId = NewType("StepId", str)


@dataclass(frozen=True, slots=True)
class Problem:
    path: str
    message: str


@dataclass(frozen=True, slots=True)
class Ok[T]:
    value: T


@dataclass(frozen=True, slots=True)
class Err:
    problems: tuple[Problem, ...]


type Result[T] = Ok[T] | Err


@dataclass(frozen=True, slots=True)
class Point:
    x: float
    y: float


@dataclass(frozen=True, slots=True)
class Port:
    id: PortId
    side: PortSide


@dataclass(frozen=True, slots=True)
class CodeDetail:
    detail: str
    path: str
    lines: str
    language: str
    snippet: str
    diff: str
    commit: str
    proposed: bool


@dataclass(frozen=True, slots=True)
class NodeItem:
    id: EntityId
    title: str
    body: str
    role: Role
    state: NodeState
    width: float | None
    ports: tuple[Port, ...]
    at: Point | None
    badge: str = ""
    code: CodeDetail | None = None
    indent: float = 0.0


@dataclass(frozen=True, slots=True)
class EdgeItem:
    id: ItemId
    from_entity: EntityId
    to_entity: EntityId
    from_port: PortId | None
    to_port: PortId | None
    route: Route
    label: str
    role: Role


@dataclass(frozen=True, slots=True)
class GroupItem:
    id: ItemId
    title: str
    members: tuple[EntityId, ...]
    role: Role
    code: CodeDetail | None = None


@dataclass(frozen=True, slots=True)
class StackSegment:
    label: str
    detail: str
    weight: float
    role: Role


@dataclass(frozen=True, slots=True)
class StackItem:
    id: ItemId
    title: str
    segments: tuple[StackSegment, ...]
    width: float
    height: float
    at: Point
    role: Role
    code: CodeDetail | None = None


@dataclass(frozen=True, slots=True)
class NoteItem:
    id: ItemId
    title: str
    body: str
    role: Role
    target: EntityId
    offset: Point


type DiagramItem = NodeItem | EdgeItem | GroupItem | NoteItem | StackItem


@dataclass(frozen=True, slots=True)
class GridLayout:
    columns: int
    gap: float
    width: float


@dataclass(frozen=True, slots=True)
class View:
    id: ViewId
    title: str
    summary: str
    layout: GridLayout
    items: tuple[DiagramItem, ...]
    compact_layout: GridLayout | None = None
    compact_items: tuple[DiagramItem, ...] = ()


@dataclass(frozen=True, slots=True)
class ProseBlock:
    text: str


@dataclass(frozen=True, slots=True)
class DiagramBlock:
    view: ViewId


@dataclass(frozen=True, slots=True)
class LinkBlock:
    label: str
    view: ViewId
    entity: EntityId


@dataclass(frozen=True, slots=True)
class TakeawayBlock:
    text: str


@dataclass(frozen=True, slots=True)
class EvidenceBlock:
    claim: str
    source: str
    status: str


@dataclass(frozen=True, slots=True)
class DepthBlock:
    label: str
    text: str


@dataclass(frozen=True, slots=True)
class CheckBlock:
    text: str


type Block = ProseBlock | DiagramBlock | LinkBlock | TakeawayBlock | EvidenceBlock | DepthBlock | CheckBlock


@dataclass(frozen=True, slots=True)
class Section:
    id: SectionId
    heading: str
    blocks: tuple[Block, ...]


@dataclass(frozen=True, slots=True)
class Step:
    id: StepId
    title: str
    focus: tuple[EntityId, ...]


@dataclass(frozen=True, slots=True)
class Plan:
    version: Literal[1]
    title: str
    summary: str
    source_note: str
    views: tuple[View, ...]
    sections: tuple[Section, ...]
    steps: tuple[Step, ...]
    status: str = ""
