from __future__ import annotations

import html
import textwrap
from itertools import groupby

from .domain import (
    CheckBlock,
    CodeDetail,
    DepthBlock,
    DiagramBlock,
    Err,
    EvidenceBlock,
    GroupItem,
    LinkBlock,
    NodeItem,
    Ok,
    Plan,
    Problem,
    ProseBlock,
    Result,
    Role,
    Section,
    StackItem,
    TakeawayBlock,
    TextStyle,
    View,
    ViewId,
)
from .highlight import render_diff, render_snippet
from .layout import (
    BODY_GAP,
    BODY_LINE,
    CHIP_PAD,
    TITLE_LINE,
    BodyLine,
    PositionedNode,
    PositionedStack,
    RoutedEdge,
    ViewGeometry,
    format_number,
    layout_view,
)
from .markup import plain_inline, render_inline

MAX_OUTPUT_BYTES = 2_000_000
MAX_WIDE_DIAGRAM_WIDTH = 845.0
MAX_COMPACT_DIAGRAM_WIDTH = 272.0
COMPACT_MAX_SCALE = 1.25

_CSS = """
:root {
  --ink: #1f2c27;
  --text: #34423b;
  --muted: #5f6c65;
  --rule: #e6e0d4;
  --panel: #f5f2ea;
  --mono: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
  --sans: ui-sans-serif, system-ui, -apple-system, "Segoe UI", sans-serif;
  --serif: ui-serif, Georgia, "Iowan Old Style", serif;
  font-family: var(--sans);
  color: var(--text);
  background: #f1eee6;
}
* { box-sizing: border-box; }
body { margin: 0; }
header, main, footer, .explore { max-width: 980px; margin: auto; padding: 0 clamp(16px, 4vw, 40px); }
header { padding-top: 44px; padding-bottom: 28px; }
.status { margin: 0 0 10px; font-size: .88rem; line-height: 1.45; font-weight: 600; color: #2f6f5a; }
h1, h2 { font-family: var(--serif); color: var(--ink); text-wrap: balance; }
h1 { font-size: clamp(1.9rem, 4vw, 2.6rem); line-height: 1.1; margin: 0 0 12px; letter-spacing: -.02em; }
header > .lede { margin: 0; max-width: 62ch; font-size: 1.12rem; line-height: 1.5; color: #46534c; text-wrap: pretty; }
h2 { font-size: 1.5rem; line-height: 1.24; margin: 0 0 12px; letter-spacing: -.011em; }
.editorial { margin: 0 0 24px; padding: 30px 32px; background: #fffefb; border: 1px solid #e2dccf; border-radius: 12px; }
.editorial > :last-child, .editorial > .prose:last-child > :last-child { margin-bottom: 0; }
.section-place { float: right; margin: 6px 0 0 18px; font-size: .8rem; line-height: 1.4; color: #6d7972; font-variant-numeric: tabular-nums; }
.prose { max-width: 73ch; font-size: 1rem; line-height: 1.62; }
.prose p { margin: 0 0 .85em; text-wrap: pretty; }
.prose p:has(+ ul) { margin-bottom: .3em; }
.prose ul { margin: 0 0 .95em; padding-left: 1.2em; }
.prose li { margin: .25em 0; }
.prose li::marker { color: #8c9891; }
strong { color: #1a352d; font-weight: 700; }
code {
  font-family: var(--mono);
  font-size: .87em;
  background: #f4eee0;
  border: 1px solid #ddd3bb;
  border-radius: 4px;
  padding: .06em .32em;
  color: #2a4039;
  box-decoration-break: clone;
  -webkit-box-decoration-break: clone;
  white-space: nowrap;
}
code.long, h2 code { white-space: normal; overflow-wrap: anywhere; }
mark { background: linear-gradient(transparent 42%, #efd68c 0); color: #28312c; padding: 0 .06em; }
.term {
  padding: 0 .12em;
  border-radius: 2px;
  border-bottom: 2px solid #9aa79f;
  font-weight: 650;
  box-decoration-break: clone;
  -webkit-box-decoration-break: clone;
}
.term.role-kernel, .term.role-durable { background: #e9f4ef; border-color: #3c8f76; color: #194d3c; }
.term.role-extension { background: #f7f0dc; border-color: #b08a2f; color: #56400d; }
.term.role-client { background: #edf4f8; border-color: #5b89a6; color: #234b63; }
.term.role-ephemeral { background: #f3eef7; border-color: #8c6da1; color: #4d335e; }
.term.role-warning { background: #faece5; border-color: #c65c36; color: #6d301a; }
.term.role-boundary { background: #f2eee5; border-color: #9b8c6c; color: #4a3a1e; }
a { color: #295f4d; text-underline-offset: 3px; }
.cross-link { margin: 14px 0; }
.cross-link a { font-weight: 650; }
:focus-visible { outline: 3px solid #b45309; outline-offset: 3px; border-radius: 4px; }
.view { margin: 24px 0; scroll-margin-top: 16px; }
.view figcaption { margin: 0 0 12px; line-height: 1.5; }
.figure-kicker { margin-right: 9px; font-size: .88rem; color: #6d7972; white-space: nowrap; }
.view figcaption strong { font-size: 1.02rem; color: var(--ink); }
.view-summary { display: block; margin-top: 1px; font-size: .94rem; color: var(--muted); text-wrap: pretty; }
.canvas {
  margin-inline: -16px;
  padding: 10px 7px;
  overflow: auto;
  overscroll-behavior-x: contain;
  border-radius: 8px;
  background: var(--panel);
}
.compact-canvas { display: none; }
svg { display: block; height: auto; margin: 0 auto; font-family: var(--sans); }
.node-box { fill: #fffefb; stroke: #8f9b94; stroke-width: 1.3; }
.role-kernel > .node-box { fill: #173d33; stroke: #173d33; }
.role-durable > .node-box { fill: #eef6f1; stroke: #4c9880; }
.role-extension > .node-box { stroke: #b3934a; }
.role-client > .node-box { stroke: #6a93ad; }
.role-ephemeral > .node-box { stroke: #9478a8; }
.role-warning > .node-box { fill: #fcf0ea; stroke: #c9663f; }
.role-boundary > .node-box { stroke: #9b8c6c; }
.state-planned > .node-box, .state-pending > .node-box, .state-uncertain > .node-box { stroke-dasharray: 5 3; }
.role-kernel.state-planned > .node-box, .role-kernel.state-pending > .node-box, .role-kernel.state-uncertain > .node-box { stroke: #9cc3b3; }
.state-active > .node-box, .state-complete > .node-box { stroke-width: 2.3; }
.state-failed > .node-box { stroke: #b44725; stroke-width: 2.3; }
.node-title { font-size: 14px; font-weight: 700; fill: #22302a; }
.node-body { font-size: 13px; font-weight: 450; fill: #4d5a53; }
.node-strong { font-weight: 700; fill: #22302a; }
.node-code { font-family: var(--mono); font-size: 12px; font-weight: 450; fill: #2a4039; }
.node-code-chip { fill: #f4eee0; stroke: #ddd3bb; stroke-width: 1; }
.role-kernel > .node-title, .role-kernel .node-strong { fill: #fff; }
.role-kernel > .node-body { fill: #d3e4dc; }
.role-warning > .node-title, .role-warning .node-strong { fill: #7a2f16; }
.role-warning > .node-body { fill: #6d4a3d; }
.port-label { font-size: 12px; font-weight: 600; fill: #334155; paint-order: stroke; stroke: #f5f2ea; stroke-width: 4px; stroke-linejoin: round; }
.edge { fill: none; stroke: #66776f; stroke-width: 1.7; stroke-linejoin: round; }
.edge.role-warning { stroke: #bf4a1f; stroke-width: 1.4; stroke-dasharray: 5 3; }
.edge.role-extension { stroke: #a87a1c; }
.edge.role-client { stroke: #3b6f91; }
.edge.role-kernel, .edge.role-durable { stroke: #2f7f68; }
.edge.role-ephemeral { stroke: #7d5a9a; }
.edge.role-boundary { stroke: #8a7a5b; stroke-dasharray: 4 4; }
.edge-label { font-size: 12px; font-weight: 600; fill: #4a5851; paint-order: stroke; stroke: #f5f2ea; stroke-width: 3px; stroke-linejoin: round; }
.edge-label.role-warning { fill: #9c3a16; }
.group { fill: #fff; fill-opacity: .5; stroke: #93a69c; stroke-width: 1.2; stroke-dasharray: 5 4; }
.group.role-durable, .group.role-kernel { stroke: #4c9880; }
.group.role-extension { stroke: #b6964f; }
.group.role-warning { fill: #fdf3ee; stroke: #cc775b; }
.group.role-client { stroke: #7398b0; }
.group-title, .stack-title { font-size: 12.5px; font-weight: 700; fill: #52645b; }
.group-title.role-durable, .group-title.role-kernel, .stack-title.role-durable, .stack-title.role-kernel { fill: #2f6f5a; }
.group-title.role-extension, .stack-title.role-extension { fill: #7b5d18; }
.group-title.role-warning, .stack-title.role-warning { fill: #963e24; }
.group-title.role-client, .stack-title.role-client { fill: #325f7a; }
.stack-seg rect { fill: #fffefb; stroke: #8f9b94; stroke-width: 1.3; }
.stack-seg.role-kernel rect { fill: #173d33; stroke: #173d33; }
.stack-seg.role-durable rect { fill: #eef6f1; stroke: #4c9880; }
.stack-seg.role-extension rect { stroke: #b3934a; }
.stack-seg.role-client rect { stroke: #6a93ad; }
.stack-seg.role-ephemeral rect { stroke: #9478a8; }
.stack-seg.role-warning rect { fill: #fcf0ea; stroke: #c9663f; }
.stack-seg.role-boundary rect { stroke: #9b8c6c; }
.stack-label { font-size: 13px; font-weight: 700; fill: #22302a; }
.stack-detail { font-size: 12px; font-weight: 450; fill: #4d5a53; }
.stack-seg.role-kernel .stack-label { fill: #fff; }
.stack-seg.role-kernel .stack-detail { fill: #d3e4dc; }
.stack-seg.role-warning .stack-label { fill: #7a2f16; }
.stack-seg.role-warning .stack-detail { fill: #6d4a3d; }
.note { fill: #fff6df; stroke: #d6aa55; stroke-width: 1.2; }
.note-text { font-size: 12px; font-weight: 700; fill: #5b400e; }
.note-body { font-size: 12px; fill: #5b400e; }
.note-link { stroke: #c39139; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none; }
.port { fill: #f4d27a; stroke: #475569; stroke-width: 1.3; }
.node-badge rect { fill: #fffdf9; stroke: #66776f; stroke-width: 1.1; }
.node-badge text { font-family: var(--mono); font-size: 12px; font-weight: 700; fill: #334155; text-anchor: middle; letter-spacing: .03em; }
.state-mark > .state-disc { stroke: #475569; stroke-width: 1.4; fill: #fffdf9; }
.state-mark.complete > .state-disc { fill: #2f7f68; }
.state-mark.failed > .state-disc { fill: #b44725; }
.state-mark.pending > .state-disc { fill: #b07a18; }
.state-mark.uncertain > .state-disc { fill: #fffdf9; stroke: #7d5a9a; }
.state-mark.planned > .state-disc { stroke-dasharray: 3 2; }
.state-glyph { fill: none; stroke: #f8f6ef; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
.state-dot { fill: #475569; }
.state-text { font-size: 12px; font-weight: 700; fill: #5f3f7b; text-anchor: middle; }
.code-mark-bg { fill: #fffdf9; stroke: #7d8a83; stroke-width: 1; }
.code-mark-glyph { fill: none; stroke: #42524a; stroke-width: 1.2; stroke-linecap: round; stroke-linejoin: round; }
.figure-code { margin: 16px 0 0; min-width: 0; }
.figure-code-head { margin: 0; font-size: .84rem; font-weight: 600; color: var(--muted); padding-bottom: 7px; }
.disclosure { border-top: 1px solid var(--rule); min-width: 0; }
.disclosure:last-child, .disclosure:has(+ :not(.disclosure)) { border-bottom: 1px solid var(--rule); }
.disclosure > summary {
  display: flex;
  align-items: baseline;
  gap: 10px;
  min-height: 44px;
  padding: 11px 2px;
  cursor: pointer;
  list-style: none;
  line-height: 1.4;
}
.disclosure > summary::-webkit-details-marker { display: none; }
.disclosure > summary:hover { background: #faf7f0; }
.disclosure > summary::after { content: "+"; margin-left: auto; padding-left: 6px; flex: 0 0 auto; font: 500 1.1rem/1 var(--mono); color: #65726c; }
.disclosure[open] > summary::after { content: "−"; }
.summary-text { display: flex; flex-wrap: wrap; gap: 2px 12px; align-items: baseline; min-width: 0; }
.summary-text strong { font-size: .96rem; font-weight: 650; color: #25332d; }
.code-place { font: .8rem/1.45 var(--mono); color: var(--muted); overflow-wrap: anywhere; }
.unbroken { white-space: nowrap; }
.code-proposed { font-size: .8rem; font-weight: 600; color: #7b5d18; }
.disclosure-body { padding: 2px 2px 18px; min-width: 0; }
.disclosure-body > p { margin: 0 0 12px; max-width: 70ch; font-size: .96rem; line-height: 1.58; }
.depth .prose { font-size: .96rem; }
.depth .prose > :last-child { margin-bottom: 0; }
.prose + .depth, .check + .depth, .takeaway + .depth { margin-top: 20px; }
.depth + :not(.depth) { margin-top: 22px; }
pre {
  margin: 0;
  max-width: 100%;
  overflow-x: auto;
  background: var(--panel);
  color: #26332f;
  border-radius: 8px;
  padding: 13px 15px;
  font: 13px/1.6 var(--mono);
  tab-size: 2;
}
pre code {
  display: block;
  background: transparent;
  padding: 0;
  border: 0;
  color: inherit;
  font: inherit;
  overflow-wrap: normal;
  white-space: pre;
}
pre + pre { margin-top: 10px; }
pre.code-diff { max-height: 460px; overflow: auto; }
.code-line, .diff-line, .diff-hunk, .diff-meta { display: block; min-height: 1.6em; }
.diff-line { width: max-content; min-width: 100%; }
.diff-sign { display: inline-block; width: 1.5em; user-select: none; }
.tok-keyword, .tok-literal { color: #8a3f19; font-weight: 650; }
.tok-string { color: #1f6b54; }
.tok-comment { color: #68726c; font-style: italic; }
.tok-number { color: #85540c; }
.tok-type, .tok-property { color: #2c5f82; }
.tok-function { color: #6b3a75; }
.tok-macro { color: #97431d; }
.diff-meta { color: #5f6c65; }
.diff-hunk { color: #475d54; background: #e8eee9; width: max-content; min-width: 100%; }
.diff-added { background: #e3f1e8; color: #1c513d; }
.diff-added .diff-sign { color: #1f7a5f; }
.diff-removed { background: #f8e5de; color: #6e2b1b; }
.diff-removed .diff-sign { color: #b44725; }
.code-stats { display: inline-flex; gap: 5px; font: 700 .76rem/1.4 var(--mono); }
.code-add { color: #1b6b53; background: #e1efe6; border-radius: 3px; padding: 0 4px; }
.code-del { color: #a33e1f; background: #f8e4da; border-radius: 3px; padding: 0 4px; }
.takeaway {
  max-width: 60ch;
  margin: 22px 0;
  font-family: var(--serif);
  font-size: 1.16rem;
  line-height: 1.45;
  font-weight: 600;
  color: #1a4a3b;
  text-wrap: pretty;
}
.takeaway strong { color: inherit; }
.takeaway code { font-size: .8em; }
.check, .evidence { max-width: 72ch; margin: 22px 0; padding: 14px 18px 15px; background: #f8f1e2; border-radius: 8px; line-height: 1.58; }
.check > strong, .evidence > strong { font-size: .9rem; color: #6a5117; }
.check p, .evidence p { margin: 3px 0 0; font-size: .97rem; text-wrap: pretty; }
cite { display: block; color: var(--muted); font-size: .86rem; margin-top: 8px; }
.explore { padding-bottom: 20px; }
.explore > summary { cursor: pointer; color: var(--muted); font-size: .92rem; }
.section-nav { margin: 12px 0; padding-left: 1.4em; line-height: 1.7; font-size: .95rem; }
.steps { display: flex; gap: 8px; flex-wrap: wrap; margin: 16px 0; padding: 0; border: 0; }
.steps legend { font-size: .88rem; font-weight: 650; margin-bottom: 8px; }
.steps label { position: relative; padding: 8px 12px; background: #fffdf9; border: 1px solid #c9c2b5; border-radius: 7px; cursor: pointer; }
.steps input { position: absolute; opacity: 0; inset: 0; margin: 0; cursor: pointer; }
.steps label:has(:checked) { border-color: #b45309; background: #fef6e4; }
.steps label:has(:focus-visible) { outline: 3px solid #b45309; outline-offset: 3px; }
footer { color: var(--muted); font-size: .88rem; line-height: 1.55; overflow-wrap: anywhere; padding-bottom: 40px; }
@media (max-width: 979px) {
  .wide-canvas { display: none; }
  .compact-canvas { display: block; }
  .canvas.wide::after { content: "Swipe the diagram sideways to see the rest"; display: block; font-size: .8rem; color: var(--muted); padding: 7px 9px 0; }
}
@media (max-width: 600px) {
  header { padding-top: 26px; padding-bottom: 20px; }
  header > .lede { font-size: 1.05rem; }
  main { padding-inline: 10px; }
  .editorial { padding: 22px 16px; margin-bottom: 16px; }
  h2 { font-size: 1.32rem; }
  .takeaway { font-size: 1.1rem; }
  .prose ul { padding-left: 1.05em; }
  pre { font-size: 12.5px; padding: 12px; }
}
@media (prefers-reduced-motion: no-preference) {
  html { scroll-behavior: smooth; }
}
@media print {
  .wide-canvas { display: block !important; }
  .compact-canvas { display: none !important; }
  .canvas, .check, .evidence { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
  .editorial { break-inside: auto; }
  .view { break-inside: avoid; }
}
"""


def _highlight_rule(condition: str, scope: str, entities: tuple[str, ...]) -> str:
    names = ",".join(f'[data-entity="{entity}"]' for entity in entities)
    host = f"{scope}:has({condition}) :is({names})"
    return f"{host} > .node-box, {host} > .stack-seg > rect, {host}.group {{ stroke: #b45309; stroke-width: 3; }}\n"


def _esc(value: str) -> str:
    return html.escape(value, quote=True)


def _n(value: float) -> str:
    return format_number(value)


_STATE_GLYPHS = {
    "complete": '<path class="state-glyph" d="M -3.4 0.2 L -0.8 2.8 L 3.8 -2.8"/>',
    "failed": '<path class="state-glyph" d="M -3 -3 L 3 3 M 3 -3 L -3 3"/>',
    "pending": '<path class="state-glyph" d="M 0 -3.4 V 0 L 2.4 1.4"/>',
    "active": '<circle class="state-dot" cx="0" cy="0" r="2.6"/>',
    "uncertain": '<text class="state-text" x="0" y="4.2">?</text>',
    "planned": '<circle class="state-dot" cx="0" cy="0" r="2.1"/>',
}


_CODE_GLYPH = '<path class="code-mark-glyph" d="M -3.5 -2.5 L -6 0 L -3.5 2.5 M 3.5 -2.5 L 6 0 L 3.5 2.5 M 1 -3.5 L -1 3.5"/>'


def _code_mark(x: float, y: float) -> str:
    return (
        f'<g class="code-mark" transform="translate({_n(x)} {_n(y)})">'
        f'<rect class="code-mark-bg" x="-11" y="-8" width="24" height="16" rx="4"/>{_CODE_GLYPH}</g>'
    )


def _render_body_line(line: BodyLine, x: float, y: float) -> str:
    chips: list[str] = []
    spans: list[str] = []
    for index, run in enumerate(line):
        left = x + run.x
        if run.style is TextStyle.CODE:
            chips.append(f'<rect class="node-code-chip" x="{_n(left)}" y="{_n(y - 12)}" width="{_n(run.width)}" height="16.5" rx="3.5"/>')
            spans.append(f'<tspan class="node-code" x="{_n(left + CHIP_PAD / 2)}" y="{_n(y)}">{_esc(run.text)}</tspan>')
            continue
        strong = ' class="node-strong"' if run.style is TextStyle.STRONG else ""
        pinned = f' textLength="{_n(run.width)}"' if index + 1 < len(line) and len(run.text) > 1 else ""
        spans.append(f'<tspan{strong} x="{_n(left)}" y="{_n(y)}"{pinned}>{_esc(run.text)}</tspan>')
    return f'{"".join(chips)}<text class="node-body">{"".join(spans)}</text>'


def _render_node(node: PositionedNode, view_index: int, item_index: int, variant: str) -> str:
    item = node.item
    box = node.box
    occurrence = f"entity-{view_index}-{variant}-{item_index}-{item.id}"
    out = [
        f'<g id="{_esc(occurrence)}" class="entity role-{item.role.value} state-{item.state.value}" '
        f'data-entity="{_esc(item.id)}" data-state="{item.state.value}" data-title="{_esc(item.title)}"'
        + (' data-code="true"' if item.code is not None else "")
        + ">",
        f'<rect class="node-box" x="{_n(box.x)}" y="{_n(box.y)}" width="{_n(box.width)}" height="{_n(box.height)}" rx="6"/>',
    ]
    if item.badge:
        badge_width = max(30.0, len(item.badge) * 7.6 + 14.0)
        badge_x = box.right - 10 - badge_width
        out.append(
            f'<g class="node-badge"><rect x="{_n(badge_x)}" y="{_n(box.y - 10)}" width="{_n(badge_width)}" height="20" rx="10"/>'
            f'<text x="{_n(badge_x + badge_width / 2)}" y="{_n(box.y + 4.2)}">{_esc(item.badge.upper())}</text></g>'
        )
    if item.state.value in _STATE_GLYPHS:
        out.append(
            f'<g class="state-mark {item.state.value}" transform="translate({_n(box.right - 10)} {_n(box.bottom)})">'
            f'<circle class="state-disc" r="8.8"/>{_STATE_GLYPHS[item.state.value]}</g>'
        )
    if item.code is not None:
        out.append(_code_mark(box.right - (42 if item.state.value in _STATE_GLYPHS else 20), box.bottom))
    for line_index, line in enumerate(node.title_lines):
        baseline = node.text_top + 14 + line_index * TITLE_LINE
        out.append(f'<text class="node-title" x="{_n(box.x + 14)}" y="{_n(baseline)}">{_esc(line)}</text>')
    body_top = node.text_top + len(node.title_lines) * TITLE_LINE + BODY_GAP + 13.5
    for line_index, body_line in enumerate(node.body_lines):
        if body_line:
            out.append(_render_body_line(body_line, box.x + 14, body_top + line_index * BODY_LINE))
    for port_id, point in node.ports:
        out.append(
            f'<circle class="port" cx="{_n(point.x)}" cy="{_n(point.y)}" r="4"/>'
            f'<text class="port-label" x="{_n(point.x + 6)}" y="{_n(point.y - 4)}">{_esc(port_id)}</text>'
        )
    out.append("</g>")
    return "".join(out)


def _render_edge(edge: RoutedEdge, view_index: int, variant: str) -> str:
    item = edge.item
    out = [
        f'<path id="edge-{view_index}-{variant}-{_esc(item.id)}" class="edge role-{item.role.value}" '
        f'd="{_esc(edge.path)}" marker-end="url(#arrow-{view_index}-{variant})"/>'
    ]
    if edge.label_lines:
        spans = "".join(
            f'<tspan x="{_n(edge.label_x)}" y="{_n(edge.label_first_y + line_index * 14)}">{_esc(line)}</tspan>'
            for line_index, line in enumerate(edge.label_lines)
        )
        out.append(f'<text class="edge-label role-{item.role.value}" x="{_n(edge.label_x)}" y="{_n(edge.label_first_y)}" text-anchor="middle">{spans}</text>')
    return "".join(out)


def _render_stack(stack: PositionedStack, view_index: int, variant: str) -> str:
    item = stack.item
    box = stack.box
    occurrence = f"stack-{view_index}-{variant}-{item.id}"
    out = [
        f'<g id="{_esc(occurrence)}" class="stack role-{item.role.value}" '
        f'data-entity="{_esc(item.id)}" data-title="{_esc(item.title or str(item.id))}"' + (' data-code="true"' if item.code is not None else "") + ">"
    ]
    if item.code is not None:
        out.append(_code_mark(box.right - 16, box.y))
    for line_index, line in enumerate(stack.title_lines):
        out.append(f'<text class="stack-title role-{item.role.value}" x="{_n(box.x)}" y="{_n(box.y + 11 + line_index * 15)}">{_esc(line)}</text>')
    for segment in stack.segments:
        seg_box = segment.box
        role = segment.segment.role.value
        out.append(f'<g class="stack-seg role-{role}">')
        out.append(f'<rect x="{_n(seg_box.x)}" y="{_n(seg_box.y)}" width="{_n(seg_box.width)}" height="{_n(seg_box.height)}" rx="4"/>')
        block_height = len(segment.label_lines) * 14 + ((2 + len(segment.detail_lines) * 14) if segment.detail_lines else 0)
        offset = max(8.0, (seg_box.height - block_height) / 2)
        label_start = seg_box.y + offset + 10
        for line_index, line in enumerate(segment.label_lines):
            out.append(f'<text class="stack-label" x="{_n(seg_box.x + 10)}" y="{_n(label_start + line_index * 14)}">{_esc(line)}</text>')
        detail_start = seg_box.y + offset + len(segment.label_lines) * 14 + 2 + 10
        for line_index, line in enumerate(segment.detail_lines):
            out.append(f'<text class="stack-detail" x="{_n(seg_box.x + 10)}" y="{_n(detail_start + line_index * 14)}">{_esc(line)}</text>')
        out.append("</g>")
    out.append("</g>")
    return "".join(out)


def _render_canvas(
    view: View,
    geometry: ViewGeometry,
    view_index: int,
    variant: str,
) -> str:
    title_id = f"vt-{view_index}-{variant}"
    description_id = f"vd-{view_index}-{variant}"
    wide = geometry.width > 470
    classes = f"canvas {variant}-canvas" + (" wide" if wide else "")
    if variant == "compact":
        sizing = f"width:100%;max-width:{_n(geometry.width * COMPACT_MAX_SCALE)}px"
    else:
        sizing = f"width:{_n(geometry.width)}px;max-width:100%;min-width:{470 if wide else 0}px"
    marker_id = f"arrow-{view_index}-{variant}"
    out = [
        f'<div class="{classes}">'
        f'<svg viewBox="{_n(geometry.min_x)} {_n(geometry.min_y)} {_n(geometry.width)} {_n(geometry.height)}" '
        f'style="{sizing}" '
        f'role="img" aria-labelledby="{title_id} {description_id}" xmlns="http://www.w3.org/2000/svg">'
        f'<title id="{title_id}">{_esc(view.title)}</title>'
        f'<desc id="{description_id}">{_esc(view.summary or view.title)}</desc>'
        f'<defs><marker id="{marker_id}" viewBox="0 0 10 10" refX="8.6" refY="5" '
        f'markerWidth="6" markerHeight="6" orient="auto-start-reverse">'
        '<path d="M 1.4 1 L 8.6 5 L 1.4 9 z" fill="context-stroke" stroke="context-stroke" stroke-linejoin="round"/></marker></defs>'
    ]
    for group in geometry.groups:
        box = group.box
        out.append(
            f'<rect class="group role-{group.item.role.value}" x="{_n(box.x)}" y="{_n(box.y)}" width="{_n(box.width)}" height="{_n(box.height)}" rx="12" '
            f'data-entity="{_esc(group.item.id)}" data-title="{_esc(group.item.title)}"/>'
        )
        if group.item.code is not None:
            out.append(_code_mark(box.right - 16, box.y))
        for line_index, line in enumerate(group.title_lines):
            out.append(
                f'<text class="group-title role-{group.item.role.value}" x="{_n(box.x + 12)}" y="{_n(box.y + 20 + line_index * 15)}">{_esc(line)}</text>'
            )
    warnings_first = sorted(geometry.edges, key=lambda edge: edge.item.role is not Role.WARNING)
    out.extend(_render_edge(edge, view_index, variant) for edge in warnings_first)
    out.extend(_render_stack(stack, view_index, variant) for stack in geometry.stacks)
    item_indices = {id(item): index for index, item in enumerate(view.compact_items if variant == "compact" else view.items)}
    out.extend(_render_node(node, view_index, item_indices[id(node.item)], variant) for node in geometry.nodes)
    for note in geometry.notes:
        item = note.item
        box = note.box
        target = next(node.box for node in geometry.nodes if node.item.id == item.target)
        out.append(
            f'<path class="note-link" d="M {_n(target.right)} {_n(target.y + 20)} L {_n(box.x)} {_n(box.y + 10)}"/>'
            f'<rect class="note role-{item.role.value}" x="{_n(box.x)}" y="{_n(box.y)}" '
            f'width="{_n(box.width)}" height="{_n(box.height)}" rx="8"/>'
        )
        for line_index, line in enumerate(note.title_lines):
            out.append(f'<text class="note-text" x="{_n(box.x + 10)}" y="{_n(box.y + 19 + line_index * 15)}">{_esc(line)}</text>')
        body_offset = 19 + len(note.title_lines) * 15
        for line_index, line in enumerate(note.body_lines):
            out.append(f'<text class="note-body" x="{_n(box.x + 10)}" y="{_n(box.y + body_offset + line_index * 15)}">{_esc(line)}</text>')
    out.append("</svg></div>")
    return "".join(out)


def _code_place(code: CodeDetail) -> str:
    path = _esc(code.path).replace("/", "/<wbr>")
    lines = f'<span class="unbroken">:{_esc(code.lines)}</span>' if code.lines else ""
    commit = f' <span class="unbroken">@ {_esc(code.commit)}</span>' if code.commit else ""
    return f'<span class="code-place">{path}{lines}{commit}</span>'


def _code_details(view: View) -> str:
    rows: list[tuple[str, str, CodeDetail]] = []
    seen: set[str] = set()
    blocks = [view.items]
    if view.compact_items:
        blocks.append(view.compact_items)
    for items in blocks:
        for item in items:
            if not isinstance(item, (NodeItem, GroupItem, StackItem)) or item.code is None:
                continue
            identifier = str(item.id)
            if identifier in seen:
                continue
            seen.add(identifier)
            rows.append((identifier, item.title, item.code))
    if not rows:
        return ""
    markup: list[str] = []
    for identifier, title, code in rows:
        proposed = '<span class="code-proposed">Proposed</span>' if code.proposed else ""
        detail = f"<p>{render_inline(code.detail)}</p>" if code.detail else ""
        code_blocks: list[str] = []
        stats = ""
        if code.snippet:
            shown = textwrap.dedent(code.snippet).strip("\n")
            code_blocks.append(f'<pre class="code-snippet"><code class="language-{_esc(code.language)}">{render_snippet(shown, code.language)}</code></pre>')
        if code.diff:
            diff_html, added, removed = render_diff(code.diff, code.language)
            stats = f'<span class="code-stats"><span class="code-add">+{added}</span><span class="code-del">-{removed}</span></span>'
            code_blocks.append(f'<pre class="code-diff"><code class="language-{_esc(code.language)}">{diff_html}</code></pre>')
        markup.append(
            f'<details class="code-detail disclosure" data-entity="{_esc(identifier)}">'
            f'<summary><span class="summary-text"><strong>{_esc(title)}</strong>{proposed}'
            f"{_code_place(code)}{stats}</span></summary>"
            f'<div class="disclosure-body">{detail}{"".join(code_blocks)}</div></details>'
        )
    return f'<div class="figure-code"><p class="figure-code-head">In the code</p>{"".join(markup)}</div>'


def _focus_id(view: ViewId, entity: str) -> str:
    return f"view-{view}.{entity}"


def render_view(
    view: View,
    geometry: ViewGeometry,
    compact_geometry: ViewGeometry | None,
    view_index: int,
    occurrence_id: str,
    linked: tuple[str, ...] = (),
) -> str:
    summary = f'<span class="view-summary">{_esc(view.summary)}</span>' if view.summary else ""
    canvases = _render_canvas(view, geometry, view_index, "wide")
    if compact_geometry is not None:
        canvases += _render_canvas(view, compact_geometry, view_index, "compact")
    anchors = "".join(f'<span id="{_esc(_focus_id(view.id, entity))}"></span>' for entity in linked)
    return (
        f'<figure class="view" id="view-{_esc(occurrence_id)}" data-view="{_esc(view.id)}">{anchors}'
        f'<figcaption><span class="figure-kicker">Figure {view_index + 1}</span>'
        f"<strong>{_esc(view.title)}</strong>{summary}</figcaption>{canvases}{_code_details(view)}</figure>"
    )


def _render_prose(text: str) -> str:
    out: list[str] = []
    for paragraph in text.split("\n\n"):
        lines = [line.strip() for line in paragraph.splitlines() if line.strip()]
        for is_list, chunk in groupby(lines, key=lambda line: line.startswith("- ")):
            if is_list:
                out.append(f"<ul>{''.join(f'<li>{render_inline(line[2:])}</li>' for line in chunk)}</ul>")
            else:
                out.append(f"<p>{render_inline(chr(10).join(chunk))}</p>")
    return f'<div class="prose">{"".join(out)}</div>'


def _linked_entities(plan: Plan) -> dict[ViewId, tuple[str, ...]]:
    linked: dict[ViewId, dict[str, None]] = {}
    for section in plan.sections:
        for block in section.blocks:
            if isinstance(block, LinkBlock):
                linked.setdefault(block.view, {})[str(block.entity)] = None
    return {view: tuple(entities) for view, entities in linked.items()}


def _focus_rules(plan: Plan, linked: dict[ViewId, tuple[str, ...]]) -> str:
    rules: list[str] = []
    for view in plan.views:
        rules.extend(
            _highlight_rule(f'.code-detail[data-entity="{item.id}"][open]', f'.view[data-view="{view.id}"]', (str(item.id),))
            for item in view.items
            if isinstance(item, (NodeItem, GroupItem, StackItem)) and item.code is not None
        )
        rules.extend(_highlight_rule(f'[id="{_focus_id(view.id, entity)}"]:target', "body", (entity,)) for entity in linked.get(view.id, ()))
    rules.extend(_highlight_rule(f"#step-{step.id}:checked", "body", tuple(str(entity) for entity in step.focus)) for step in plan.steps)
    return "".join(rules)


def _render_section(
    section: Section,
    place: str,
    views: dict[ViewId, View],
    geometries: dict[ViewId, tuple[ViewGeometry, ViewGeometry | None]],
    linked: dict[ViewId, tuple[str, ...]],
    occurrences: dict[ViewId, int],
    view_index: list[int],
) -> str:
    heading = f"<h2>{render_inline(section.heading)}</h2>" if section.heading else ""
    content: list[str] = []
    for block in section.blocks:
        if isinstance(block, DiagramBlock):
            view = views[block.view]
            geometry, compact_geometry = geometries[block.view]
            occurrence = occurrences.get(block.view, 0) + 1
            occurrences[block.view] = occurrence
            occurrence_id = str(block.view) if occurrence == 1 else f"{block.view}-{occurrence}"
            anchors = linked.get(block.view, ()) if occurrence == 1 else ()
            content.append(render_view(view, geometry, compact_geometry, view_index[0], occurrence_id, anchors))
            view_index[0] += 1
        elif isinstance(block, LinkBlock):
            content.append(f'<p class="cross-link"><a href="#{_esc(_focus_id(block.view, str(block.entity)))}">{_esc(block.label)}</a></p>')
        elif isinstance(block, ProseBlock):
            content.append(_render_prose(block.text))
        elif isinstance(block, TakeawayBlock):
            content.append(f'<p class="takeaway">{render_inline(block.text)}</p>')
        elif isinstance(block, DepthBlock):
            content.append(
                f'<details class="depth disclosure"><summary><span class="summary-text"><strong>{_esc(block.label)}</strong></span></summary>'
                f'<div class="disclosure-body">{_render_prose(block.text)}</div></details>'
            )
        elif isinstance(block, CheckBlock):
            content.append(f'<aside class="check"><strong>Disproving check</strong><p>{render_inline(block.text)}</p></aside>')
        elif isinstance(block, EvidenceBlock):
            content.append(
                f'<aside class="evidence"><strong>Evidence · {_esc(block.status)}</strong>'
                f"<p>{render_inline(block.claim)}</p><cite>{_esc(block.source)}</cite></aside>"
            )
    return f'<section class="editorial" id="section-{_esc(section.id)}">{place}{heading}{"".join(content)}</section>'


def render_plan(plan: Plan) -> Result[str]:
    views = {view.id: view for view in plan.views}
    geometries: dict[ViewId, tuple[ViewGeometry, ViewGeometry | None]] = {}
    problems: list[Problem] = []
    for view in plan.views:
        result = layout_view(view)
        if isinstance(result, Ok):
            compact_geometry: ViewGeometry | None = None
            if view.compact_layout is not None:
                compact_result = layout_view(view, compact=True)
                if isinstance(compact_result, Ok):
                    compact_geometry = compact_result.value
                else:
                    problems.extend(compact_result.problems)
                    continue
            if result.value.width > MAX_WIDE_DIAGRAM_WIDTH:
                problems.append(
                    Problem(
                        f"/views/{view.id}",
                        f"wide diagram is {result.value.width:.0f} units wide; keep it at or below "
                        f"{MAX_WIDE_DIAGRAM_WIDTH:.0f} so desktop text stays full size",
                    )
                )
            if compact_geometry is not None and compact_geometry.width > MAX_COMPACT_DIAGRAM_WIDTH:
                problems.append(
                    Problem(
                        f"/views/{view.id}/compact",
                        f"compact diagram is {compact_geometry.width:.0f} units wide; keep it at or below "
                        f"{MAX_COMPACT_DIAGRAM_WIDTH:.0f} so 320px mobile text stays full size",
                    )
                )
            if problems:
                continue
            geometries[view.id] = (result.value, compact_geometry)
        else:
            problems.extend(result.problems)
    if problems:
        return Err(tuple(problems))
    occurrences: dict[ViewId, int] = {}
    view_index = [0]
    linked = _linked_entities(plan)
    total = len(plan.sections)
    sections = [
        _render_section(
            section,
            f'<span class="section-place" aria-label="Section {index} of {total}">{index} / {total}</span>' if total > 1 else "",
            views,
            geometries,
            linked,
            occurrences,
            view_index,
        )
        for index, section in enumerate(plan.sections, start=1)
    ]
    section_nav = "".join(
        f'<li><a href="#section-{_esc(section.id)}">{_esc(plain_inline(section.heading or str(section.id)))}</a></li>' for section in plan.sections
    )
    steps_markup = ""
    if plan.steps:
        choices = "".join(
            f'<label class="step" data-focus="{_esc(",".join(step.focus))}"><input type="radio" name="step" id="step-{_esc(step.id)}">'
            f"{index}. {_esc(step.title)}</label>"
            for index, step in enumerate(plan.steps, start=1)
        )
        steps_markup = f'<fieldset class="steps"><legend>Outline in the figures</legend>{choices}</fieldset>'
    status = f'<p class="status">{_esc(plan.status)}</p>' if plan.status.strip() else ""
    page = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<meta name="color-scheme" content="light">'
        "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'none'; style-src 'unsafe-inline'\">"
        f"<title>{_esc(plan.title)}</title><style>{_CSS}{_focus_rules(plan, linked)}</style></head><body>"
        f'<header>{status}<h1>{_esc(plan.title)}</h1><p class="lede">{_esc(plan.summary)}</p></header>'
        f"<main>{''.join(sections)}</main>"
        f'<details class="explore"><summary>Contents</summary>'
        f'<nav aria-label="In this document"><ol class="section-nav">{section_nav}</ol></nav>{steps_markup}</details>'
        f"<footer>{_esc(plan.source_note)}</footer></body></html>"
    )
    if len(page.encode("utf-8")) > MAX_OUTPUT_BYTES:
        return Err((Problem("/", f"rendered HTML exceeds {MAX_OUTPUT_BYTES} bytes"),))
    return Ok(page)
