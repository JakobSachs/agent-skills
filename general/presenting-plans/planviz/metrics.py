from __future__ import annotations

import unicodedata

MONO_ADVANCE = 0.6
_FALLBACK = 0.64
_REGULAR = (
    "26 27 43 65 57 85 74 24 31 31 55 57 27 32 27 38 57 57 57 57 57 57 57 57 57 57 27 27 57 57 57 45 "
    "90 65 65 63 73 56 53 73 75 35 29 63 53 92 78 78 61 78 63 55 56 74 61 94 61 58 57 33 38 33 57 43 "
    "31 57 62 49 62 57 36 62 63 27 27 56 27 95 63 61 62 62 42 49 38 63 53 81 54 53 48 38 55 38 57"
)
_BOLD = (
    "26 28 48 65 57 90 75 27 34 34 54 57 28 32 28 41 57 57 57 57 57 57 57 57 57 57 28 28 57 57 57 48 "
    "90 69 66 64 73 56 55 72 76 39 33 66 56 94 81 79 62 79 66 55 58 76 65 97 67 63 58 33 41 33 57 41 "
    "36 60 63 52 63 60 39 63 65 30 30 62 30 97 65 62 63 63 45 50 43 65 57 86 58 57 49 39 55 39 57"
)
_EXTRA = {"·": 0.28, "→": 0.84, "…": 0.85, "–": 0.5, "—": 1.0, "’": 0.22, "×": 0.57, "≤": 0.84}


def _table(widths: str) -> dict[str, float]:
    return {chr(32 + index): int(width) / 100 for index, width in enumerate(widths.split())} | _EXTRA


_REGULAR_TABLE = _table(_REGULAR)
_BOLD_TABLE = _table(_BOLD)


def text_width(text: str, size: float, bold: bool = False) -> float:
    table = _BOLD_TABLE if bold else _REGULAR_TABLE
    total = 0.0
    for character in text:
        known = table.get(character)
        if known is None:
            known = 1.0 if unicodedata.east_asian_width(character) in "WF" else _FALLBACK
        total += known
    return total * size


def mono_width(text: str, size: float) -> float:
    return len(text) * MONO_ADVANCE * size
