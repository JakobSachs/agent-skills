from __future__ import annotations

import html
import re

_RUST_KEYWORDS = {
    "as",
    "async",
    "await",
    "break",
    "const",
    "continue",
    "dyn",
    "else",
    "enum",
    "extern",
    "false",
    "fn",
    "for",
    "if",
    "impl",
    "in",
    "let",
    "loop",
    "match",
    "mod",
    "move",
    "mut",
    "pub",
    "ref",
    "return",
    "self",
    "Self",
    "static",
    "struct",
    "trait",
    "true",
    "type",
    "unsafe",
    "use",
    "where",
    "while",
}
_RUST_TYPES = {
    "Arc",
    "Box",
    "Cow",
    "HashSet",
    "Option",
    "Result",
    "String",
    "Vec",
    "bool",
    "char",
    "f32",
    "f64",
    "i8",
    "i16",
    "i32",
    "i64",
    "i128",
    "isize",
    "str",
    "u8",
    "u16",
    "u32",
    "u64",
    "u128",
    "usize",
}
_JS_KEYWORDS = {
    "async",
    "await",
    "break",
    "case",
    "catch",
    "class",
    "const",
    "continue",
    "default",
    "else",
    "export",
    "extends",
    "false",
    "finally",
    "for",
    "from",
    "function",
    "if",
    "import",
    "in",
    "interface",
    "let",
    "new",
    "null",
    "of",
    "return",
    "switch",
    "this",
    "throw",
    "true",
    "try",
    "type",
    "typeof",
    "undefined",
    "while",
}

_RUST_RE = re.compile(
    r"(?P<comment>//[^\n]*|/\*.*?\*/)"
    r'|(?P<string>b?r?#*"(?:\\.|[^"\\])*"#*|"(?:\\.|[^"\\])*")'
    r"|(?P<number>\b(?:0x[0-9A-Fa-f_]+|\d[\d_]*(?:\.\d+)?)\b)"
    r"|(?P<macro>\b[A-Za-z_][A-Za-z0-9_]*!)"
    r"|(?P<ident>\b[A-Za-z_][A-Za-z0-9_]*\b)",
    re.DOTALL,
)
_JS_RE = re.compile(
    r"(?P<comment>//[^\n]*|/\*.*?\*/)"
    r'|(?P<string>"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|`(?:\\.|[^`\\])*`)'
    r"|(?P<number>\b(?:0x[0-9A-Fa-f_]+|\d[\d_]*(?:\.\d+)?)\b)"
    r"|(?P<ident>\b[A-Za-z_$][A-Za-z0-9_$]*\b)",
    re.DOTALL,
)
_JSON_RE = re.compile(
    r'(?P<string>"(?:\\.|[^"\\])*")'
    r"|(?P<number>-?\b\d+(?:\.\d+)?(?:[eE][+-]?\d+)?\b)"
    r"|(?P<ident>\b(?:true|false|null)\b)"
)


def _escape(value: str) -> str:
    return html.escape(value, quote=False)


def _language(value: str) -> str:
    lowered = value.lower()
    if lowered in {"rust", "rs"}:
        return "rust"
    if lowered in {"js", "javascript", "jsx", "ts", "tsx", "typescript"}:
        return "js"
    if lowered == "json":
        return "json"
    return "plain"


def _ident_class(token: str, next_character: str, language: str) -> str:
    keywords = _RUST_KEYWORDS if language == "rust" else _JS_KEYWORDS
    if token in keywords:
        return "keyword"
    if language == "rust" and (token in _RUST_TYPES or token[:1].isupper()):
        return "type"
    if language == "js" and token[:1].isupper():
        return "type"
    if next_character == "(":
        return "function"
    return ""


def highlight_line(text: str, language: str) -> str:
    kind = _language(language)
    pattern = {"rust": _RUST_RE, "js": _JS_RE, "json": _JSON_RE}.get(kind)
    if pattern is None:
        return _escape(text)
    out: list[str] = []
    position = 0
    for match in pattern.finditer(text):
        if match.start() > position:
            out.append(_escape(text[position : match.start()]))
        token = match.group()
        group = match.lastgroup or ""
        token_class = ""
        if group == "comment":
            token_class = "comment"
        elif group == "string":
            after = text[match.end() :].lstrip()
            token_class = "property" if kind == "json" and after.startswith(":") else "string"
        elif group == "number":
            token_class = "number"
        elif group == "macro":
            token_class = "macro"
        elif group == "ident":
            if kind == "json":
                token_class = "literal"
            else:
                remainder = text[match.end() :]
                next_character = remainder.lstrip()[:1]
                token_class = _ident_class(token, next_character, kind)
        escaped = _escape(token)
        out.append(f'<span class="tok-{token_class}">{escaped}</span>' if token_class else escaped)
        position = match.end()
    if position < len(text):
        out.append(_escape(text[position:]))
    return "".join(out)


def render_snippet(snippet: str, language: str) -> str:
    lines = snippet.splitlines() or [""]
    return "".join(f'<span class="code-line">{highlight_line(line, language) or " "}</span>' for line in lines)


def _diff_header(line: str) -> tuple[str, str] | None:
    if line.startswith(("diff --git ", "index ", "--- ", "+++ ")):
        return "diff-meta", _escape(line)
    if line.startswith("\\"):
        return "diff-meta", _escape(line)
    if line.startswith("@@"):
        return "diff-hunk", _escape(line)
    return None


def render_diff(diff: str, language: str) -> tuple[str, int, int]:
    out: list[str] = []
    added = 0
    removed = 0
    for line in diff.splitlines():
        header = _diff_header(line)
        if header is not None:
            css_class, content = header
            out.append(f'<span class="{css_class}">{content or " "}</span>')
            continue
        if line.startswith("+"):
            marker = "+"
            css_class = "diff-line diff-added"
            content = line[1:]
            added += 1
        elif line.startswith("-"):
            marker = "-"
            css_class = "diff-line diff-removed"
            content = line[1:]
            removed += 1
        else:
            marker = " "
            css_class = "diff-line diff-context"
            content = line[1:] if line.startswith(" ") else line
        highlighted = highlight_line(content, language) or " "
        out.append(f'<span class="{css_class}"><span class="diff-sign">{marker}</span>{highlighted}</span>')
    return "".join(out), added, removed


def diff_stats(diff: str) -> tuple[int, int]:
    _, added, removed = render_diff(diff, "text")
    return added, removed
