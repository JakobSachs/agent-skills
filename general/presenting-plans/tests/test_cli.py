from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from planviz.cli import build_file
from planviz.domain import Err, Ok
from planviz.parse import MAX_SOURCE_BYTES
from tests.support import plan_dict, plan_source

ROOT = Path(__file__).resolve().parents[1]


def test_build_file_returns_typed_success_and_is_deterministic(tmp_path: Path) -> None:
    source = tmp_path / "plan.json"
    source.write_text(plan_source([{"kind": "node", "id": "x", "title": "Entity"}]), encoding="utf-8")
    first = tmp_path / "out" / "first.html"
    second = tmp_path / "out" / "second.html"
    result_a = build_file(source, first)
    result_b = build_file(source, second)
    assert isinstance(result_a, Ok)
    assert isinstance(result_b, Ok)
    assert first.read_bytes() == second.read_bytes()
    assert result_a.value == f"wrote {first}"


def test_public_module_entrypoint_reports_errors_and_writes_only_on_success(tmp_path: Path) -> None:
    source = tmp_path / "plan.json"
    output = tmp_path / "plan.html"
    source.write_text(plan_source([{"kind": "node", "id": "x", "title": "Entity"}]), encoding="utf-8")
    success = subprocess.run(
        [sys.executable, "-m", "planviz.cli", "build", str(source), "--output", str(output)],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert success.returncode == 0, success.stderr
    assert output.is_file()
    assert "wrote" in success.stdout

    output.write_text("keep me", encoding="utf-8")
    invalid = plan_dict([{"kind": "edge", "id": "e", "from": "missing", "to": "missing"}])
    source.write_text(json.dumps(invalid), encoding="utf-8")
    failure = subprocess.run(
        [sys.executable, "-m", "planviz.cli", "build", str(source), "-o", str(output)],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert failure.returncode == 2
    assert "unknown node 'missing'" in failure.stderr
    assert output.read_text(encoding="utf-8") == "keep me"
    assert list(tmp_path.glob(".planviz-*")) == []

    missing = subprocess.run(
        [sys.executable, "-m", "planviz.cli", "build", str(tmp_path / "absent.json"), "-o", str(output)],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )
    assert missing.returncode == 2
    assert "cannot read source" in missing.stderr


def test_build_file_handles_encoding_and_size_limits_without_output(tmp_path: Path) -> None:
    source = tmp_path / "plan.json"
    output = tmp_path / "plan.html"
    source.write_bytes(b"\xff\xfe")
    invalid_utf8 = build_file(source, output)
    assert isinstance(invalid_utf8, Err)
    assert "input is not UTF-8" in invalid_utf8.problems[0].message
    assert not output.exists()

    source.write_bytes(b" " * (MAX_SOURCE_BYTES + 1))
    too_large = build_file(source, output)
    assert isinstance(too_large, Err)
    assert "source exceeds" in too_large.problems[0].message
    assert not output.exists()


def test_build_file_cleans_up_when_output_is_a_directory(tmp_path: Path) -> None:
    source = tmp_path / "plan.json"
    output = tmp_path / "taken"
    output.mkdir()
    source.write_text(plan_source([{"kind": "node", "id": "x", "title": "Entity"}]), encoding="utf-8")
    result = build_file(source, output)
    assert isinstance(result, Err)
    assert "cannot write output" in result.problems[0].message
    assert list(tmp_path.glob(".planviz-*")) == []


def test_main_function_reports_typed_result(tmp_path: Path, capsys: object) -> None:
    from planviz.cli import main

    source = tmp_path / "plan.json"
    output = tmp_path / "plan.html"
    source.write_text(plan_source([{"kind": "node", "id": "x", "title": "Entity"}]), encoding="utf-8")
    assert main(["build", str(source), "-o", str(output)]) == 0
    captured = capsys.readouterr()  # type: ignore[attr-defined]
    assert f"wrote {output}" in captured.out
    assert main(["build", str(tmp_path / "missing.json"), "-o", str(output)]) == 2
    captured = capsys.readouterr()  # type: ignore[attr-defined]
    assert "cannot read source" in captured.err


def _repo_plan(snippet: str, **code_extra: object) -> str:
    item = {"kind": "node", "id": "x", "title": "Entity"}
    item["code"] = {"path": "src/real.rs", "lines": "2-3", "language": "rust", "snippet": snippet, "detail": "d", **code_extra}
    return plan_source([item])


def _repo(tmp_path: Path, text: str) -> Path:
    repo = tmp_path / "repo"
    (repo / "src").mkdir(parents=True)
    (repo / "src" / "real.rs").write_text(text, encoding="utf-8")
    return repo


def test_repo_verification_passes_matching_snippet(tmp_path: Path) -> None:
    repo = _repo(tmp_path, "// one\ndef two():\n    pass\n\nfn tail;\n")
    source = tmp_path / "plan.json"
    source.write_text(_repo_plan("def two():\n    pass\n"), encoding="utf-8")
    output = tmp_path / "out.html"
    result = build_file(source, output, repo)
    assert isinstance(result, Ok), getattr(result, "problems", None)
    assert output.exists()


def test_repo_verification_rejects_fabricated_snippet(tmp_path: Path) -> None:
    repo = _repo(tmp_path, "// one\ndef two():\n    pass\n")
    source = tmp_path / "plan.json"
    source.write_text(_repo_plan('def two():\n    println!("real")\n', commit="f739c52"), encoding="utf-8")
    output = tmp_path / "out.html"
    result = build_file(source, output, repo)
    assert isinstance(result, Err)
    assert "does not match src/real.rs:2-3" in result.problems[0].message
    assert "first difference at line 3" in result.problems[0].message
    assert not output.exists()


def test_repo_verification_rejects_missing_file_and_range(tmp_path: Path) -> None:
    repo = _repo(tmp_path, "// only\ndef two():\n    pass\n")
    source = tmp_path / "plan.json"
    absent = {"path": "src/absent.rs", "lines": "1-2", "language": "rust", "snippet": "// fabricated\n// content\n", "detail": "d"}
    source.write_text(plan_source([{"kind": "node", "id": "x", "title": "E", "code": absent}]), encoding="utf-8")
    output = tmp_path / "out.html"
    missing = build_file(source, output, repo)
    assert isinstance(missing, Err)
    assert "cannot read src/absent.rs" in missing.problems[0].message

    other = tmp_path / "plan-b.json"
    other.write_text(_repo_plan("// one\ndef two():\n", **{"lines": "9-12"}), encoding="utf-8")
    beyond = build_file(other, tmp_path / "out-b.html", repo)
    assert isinstance(beyond, Err)
    assert "claims lines 9-12" in beyond.problems[0].message


def test_repo_verification_skips_proposed_snippets(tmp_path: Path) -> None:
    repo = _repo(tmp_path, "// one\nfn real;\n")
    source = tmp_path / "plan.json"
    source.write_text(_repo_plan("struct Proposed { field: u8 }\n", proposed=True), encoding="utf-8")
    output = tmp_path / "out.html"
    assert isinstance(build_file(source, output, repo), Ok)
    page = output.read_text(encoding="utf-8")
    assert "proposed" in page
