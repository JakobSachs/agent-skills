from __future__ import annotations

import json
from typing import Any


def plan_dict(
    items: list[dict[str, Any]],
    sections: list[dict[str, Any]] | None = None,
    steps: list[dict[str, Any]] | None = None,
    layout: dict[str, Any] | None = None,
) -> dict[str, Any]:
    return {
        "version": 1,
        "title": "Test plan",
        "summary": "A small composition.",
        "source_note": "Synthetic evidence.",
        "views": [
            {
                "id": "main",
                "title": "Main view",
                "summary": "Overview",
                "layout": layout or {"kind": "grid", "columns": 1, "width": 420},
                "items": items,
            }
        ],
        "sections": sections
        or [
            {
                "id": "intro",
                "heading": "Read first",
                "blocks": [
                    {"kind": "prose", "text": "A paragraph."},
                    {"kind": "diagram", "view": "main"},
                    {"kind": "takeaway", "text": "The choice matters."},
                ],
            }
        ],
        "steps": steps or [],
    }


def plan_source(
    items: list[dict[str, Any]],
    sections: list[dict[str, Any]] | None = None,
    steps: list[dict[str, Any]] | None = None,
    layout: dict[str, Any] | None = None,
) -> str:
    return json.dumps(plan_dict(items, sections, steps, layout))
