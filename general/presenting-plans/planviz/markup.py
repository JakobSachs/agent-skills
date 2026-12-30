from __future__ import annotations

import html
import re

from .domain import Role, TextStyle

_ROLE_PATTERN = "|".join(sorted(role.value for role in Role))
_TOKEN = re.compile(rf"(\*\*[^\n]+?\*\*|==[^\n]+?==|`[^`\n]+`|\{{\{{(?:{_ROLE_PATTERN}):[^{{}}\n]+\}}\}})")
MAX_UNBROKEN_CODE = 27
_BODY_SPAN = re.compile(r"`([^`\n]+)`|\*\*([^`\n]+?)\*\*")


def split_styled_segments(value: str) -> tuple[tuple[str, TextStyle], ...]:
    """Split node body text into plain, `code` and **strong** segments."""
    segments: list[tuple[str, TextStyle]] = []
    position = 0
    for match in _BODY_SPAN.finditer(value):
        if match.start() > position:
            segments.append((value[position : match.start()], TextStyle.PLAIN))
        if match.group(1) is not None:
            segments.append((match.group(1), TextStyle.CODE))
        else:
            segments.append((match.group(2), TextStyle.STRONG))
        position = match.end()
    if position < len(value):
        segments.append((value[position:], TextStyle.PLAIN))
    return tuple(segments)


def render_inline(value: str) -> str:
    out: list[str] = []
    at = 0
    for match in _TOKEN.finditer(value):
        out.append(html.escape(value[at : match.start()]))
        token = match.group(0)
        if token.startswith("**"):
            out.append(f"<strong>{html.escape(token[2:-2])}</strong>")
        elif token.startswith("=="):
            out.append(f"<mark>{html.escape(token[2:-2])}</mark>")
        elif token.startswith("`"):
            breakable = ' class="long"' if len(token) - 2 > MAX_UNBROKEN_CODE else ""
            out.append(f"<code{breakable}>{html.escape(token[1:-1])}</code>")
        else:
            role, _, label = token[2:-2].partition(":")
            out.append(f'<span class="term role-{html.escape(role)}">{html.escape(label)}</span>')
        at = match.end()
    out.append(html.escape(value[at:]))
    return "".join(out)


def plain_inline(value: str) -> str:
    def unmark(match: re.Match[str]) -> str:
        token = match.group(0)
        if token.startswith("**") or token.startswith("=="):
            return token[2:-2]
        if token.startswith("`"):
            return token[1:-1]
        return token[2:-2].partition(":")[2]

    return _TOKEN.sub(unmark, value)
