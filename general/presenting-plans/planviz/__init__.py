from __future__ import annotations

from .domain import Err, Result
from .parse import parse_plan
from .render import render_plan


def build_document(source: str) -> Result[str]:
    parsed = parse_plan(source)
    if isinstance(parsed, Err):
        return parsed
    return render_plan(parsed.value)
