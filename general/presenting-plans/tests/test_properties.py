from __future__ import annotations

import html
import json
import re

from hypothesis import given, settings
from hypothesis import strategies as st

from planviz import build_document
from planviz.domain import Err, NodeState, Ok, Role
from planviz.layout import wrap_text
from planviz.markup import plain_inline, render_inline

ROLE_NAMES = sorted(role.value for role in Role)
STATE_NAMES = sorted(state.value for state in NodeState)
WORD = st.text(alphabet="abcdefghijklmnopqrstuvwxyz", min_size=1, max_size=10)
PHRASE = st.lists(WORD, min_size=1, max_size=5).map(" ".join)
RAW = st.text(alphabet="abcXYZ 012<>\"'&=*`{}:", min_size=1, max_size=36).filter(
    lambda value: bool(value.strip()) and all(line.count("`") % 2 == 0 for line in value.splitlines())
)


@st.composite
def plans(draw: st.DrawFn) -> dict[str, object]:
    count = draw(st.integers(min_value=1, max_value=4))
    items: list[dict[str, object]] = []
    for index in range(count):
        node: dict[str, object] = {
            "kind": "node",
            "id": f"n{index}",
            "title": draw(PHRASE),
            "body": draw(RAW),
            "role": draw(st.sampled_from(ROLE_NAMES)),
            "state": draw(st.sampled_from(STATE_NAMES)),
        }
        width = draw(st.sampled_from([None, 160, 228, 300]))
        if width is not None:
            node["width"] = width
        items.append(node)
    if count > 1:
        adjacent = draw(st.integers(min_value=0, max_value=count - 2))
        items.append(
            {
                "kind": "edge",
                "id": "e0",
                "from": f"n{adjacent}",
                "to": f"n{adjacent + 1}",
                "label": draw(RAW),
                "route": draw(st.sampled_from(["straight", "orthogonal", "curve"])),
            }
        )
        items.append({"kind": "group", "id": "g0", "title": draw(PHRASE), "members": ["n0", f"n{count - 1}"]})
    steps = [{"id": "s0", "title": draw(PHRASE), "focus": ["n0"]}] if draw(st.booleans()) else []
    return {
        "version": 1,
        "title": draw(PHRASE),
        "summary": draw(RAW),
        "source_note": "Synthetic.",
        "views": [
            {
                "id": "main",
                "title": draw(PHRASE),
                "summary": draw(RAW),
                "layout": {"kind": "grid", "columns": 1, "width": 360},
                "items": items,
            }
        ],
        "sections": [
            {
                "id": "read",
                "heading": draw(PHRASE),
                "blocks": [
                    {"kind": "prose", "text": draw(RAW)},
                    {"kind": "diagram", "view": "main"},
                    {"kind": "takeaway", "text": draw(RAW)},
                ],
            }
        ],
        "steps": steps,
    }


@settings(max_examples=45, deadline=None)
@given(plans())
def test_valid_plans_build_deterministically_with_unique_ids_and_no_raw_markup(plan: dict[str, object]) -> None:
    source = json.dumps(plan)
    first = build_document(source)
    second = build_document(source)
    assert isinstance(first, Ok), first
    assert isinstance(second, Ok), second
    assert first.value == second.value
    assert first.value.startswith("<!doctype html>")
    assert first.value.endswith("</body></html>")
    ids = re.findall(r'\bid="([^"]+)"', first.value)
    assert len(ids) == len(set(ids))
    assert "<img" not in first.value
    assert "<script>alert" not in first.value
    assert "javascript:" not in first.value


@settings(max_examples=120, deadline=None)
@given(st.text(max_size=160), st.integers(min_value=4, max_value=60))
def test_wrapping_preserves_all_non_whitespace_text_and_respects_limit(value: str, limit: int) -> None:
    wrapped = wrap_text(value, limit)
    assert wrapped
    assert all(len(line) <= limit for line in wrapped)
    assert "".join(wrapped).replace(" ", "") == "".join(value.split())


ALLOWED_TAG = re.compile(
    r'^(?:</?(?:strong|mark|code|span)>|<code class="long">|<span class="term role-(?:kernel|extension|client|durable|ephemeral|boundary|warning|neutral)">)$'
)


@settings(max_examples=180, deadline=None)
@given(st.text(alphabet="abXY 012<>\"'&=*`{}:!-\n", max_size=80))
def test_inline_formatting_emits_only_declared_markup_and_matches_plain_text(value: str) -> None:
    formatted = render_inline(value)
    tags = re.findall(r"<[^>]*>", formatted)
    assert all(ALLOWED_TAG.fullmatch(tag) for tag in tags)
    text = html.unescape(re.sub(r"<[^>]*>", "", formatted))
    assert text == plain_inline(value)


JSON_SCALAR = (
    st.none()
    | st.booleans()
    | st.integers(min_value=-10_000, max_value=10_000)
    | st.floats(allow_nan=False, allow_infinity=False, width=32)
    | st.text(max_size=12)
)
JSON_VALUE = st.recursive(
    JSON_SCALAR,
    lambda children: st.lists(children, max_size=3) | st.dictionaries(st.text(max_size=4), children, max_size=3),
    max_leaves=20,
)


@settings(max_examples=220, deadline=None)
@given(JSON_VALUE)
def test_arbitrary_json_value_never_raises_from_the_parser(value: object) -> None:
    from planviz.parse import parse_plan

    result = parse_plan(json.dumps(value))
    assert isinstance(result, (Ok, Err))
