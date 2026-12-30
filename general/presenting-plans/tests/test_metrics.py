from __future__ import annotations

from hypothesis import given, settings
from hypothesis import strategies as st

from planviz.domain import TextStyle
from planviz.layout import wrap_body, wrap_title
from planviz.metrics import mono_width, text_width


def test_widths_follow_the_glyphs_not_the_character_count() -> None:
    assert text_width("WWWW", 13) > 2 * text_width("iiii", 13)
    assert text_width("Commit", 13, bold=True) > text_width("Commit", 13)
    assert mono_width("Map<K,V>", 12) == mono_width("iiiiiiii", 12)


def test_separators_never_start_a_line() -> None:
    for limit in range(90, 220, 5):
        for line in wrap_body("caller · namespace · collection + rights · limits", limit):
            assert line[0].text[0] not in "·+"


def test_wrapping_balances_lines_instead_of_stranding_a_word() -> None:
    lines = wrap_body("workload and operation matrix", 160)
    assert len(lines) == 2
    assert all(" " in line[0].text for line in lines)


def test_punctuation_stays_attached_to_a_code_term() -> None:
    (line,) = wrap_body("read `a`, then", 400)
    assert [(run.text, run.style) for run in line] == [("read", TextStyle.PLAIN), ("a", TextStyle.CODE), (", then", TextStyle.PLAIN)]
    assert line[2].x == line[1].x + line[1].width


@settings(max_examples=150, deadline=None)
@given(st.text(alphabet="abW ·i`<>*", max_size=60).filter(lambda value: value.count("`") % 2 == 0), st.integers(min_value=40, max_value=300))
def test_body_and_title_lines_fit_and_keep_their_text(value: str, limit: int) -> None:
    lines = wrap_body(value, limit)
    assert all(line[-1].x + line[-1].width <= limit + 0.01 for line in lines if line)
    kept = "".join(run.text for line in lines for run in line)
    assert sorted(kept.replace("`", "").replace(" ", "").replace("*", "")) == sorted(value.replace("`", "").replace(" ", "").replace("*", ""))
    title = wrap_title(value, limit)
    assert all(text_width(line, 14, bold=True) <= limit for line in title)
    assert "".join(title).replace(" ", "") == value.replace(" ", "")
