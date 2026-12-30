from planviz.highlight import highlight_line, render_diff, render_snippet


def test_highlight_line_covers_language_tokens_and_escaping() -> None:
    rust = highlight_line('let value: Option<u32> = call("x")?; // note 12', "rust")
    assert '<span class="tok-keyword">let</span>' in rust
    assert '<span class="tok-type">Option</span>' in rust
    assert '<span class="tok-type">u32</span>' in rust
    assert '<span class="tok-function">call</span>' in rust
    assert '<span class="tok-string">"x"</span>' in rust
    assert '<span class="tok-comment">// note 12</span>' in rust
    macro = highlight_line('println!("<tag>");', "rs")
    assert '<span class="tok-macro">println!</span>' in macro
    assert "&lt;tag&gt;" in macro
    script = highlight_line("const x = <script>;", "typescript")
    assert '<span class="tok-keyword">const</span>' in script
    assert '<span class="tok-keyword">const</span>' in highlight_line("const x = null;", "js")
    assert "&lt;script&gt;" in script
    json_line = highlight_line('{"key": true, "n": -12.5}', "json")
    assert '<span class="tok-property">"key"</span>' in json_line
    assert '<span class="tok-literal">true</span>' in json_line
    assert '<span class="tok-number">-12.5</span>' in json_line
    assert "&lt;x&gt;" in highlight_line("<x>", "text")


def test_render_snippet_keeps_empty_lines_and_render_diff_classifies_lines() -> None:
    snippet = render_snippet("let a = 1;\n\nlet b = 2;", "rust")
    assert snippet.count('class="code-line"') == 3
    diff = "diff --git a/x b/x\nindex 1..2\n--- a/x\n+++ b/x\n@@ -1,2 +1,2 @@\n keep();\n-old();\n+new();\n\\ No newline at end of file"
    rendered, added, removed = render_diff(diff, "rust")
    assert (added, removed) == (1, 1)
    assert rendered.count('class="diff-meta"') == 5
    assert 'class="diff-hunk"' in rendered
    assert 'class="diff-line diff-context"' in rendered
    assert 'class="diff-line diff-removed"' in rendered
    assert 'class="diff-line diff-added"' in rendered
    assert '<span class="tok-function">new</span>' in rendered
    assert '<span class="tok-function">old</span>' in rendered
