from __future__ import annotations

import argparse
import contextlib
import os
import sys
import tempfile
from collections.abc import Iterator
from pathlib import Path

from .domain import CodeDetail, Err, Ok, Plan, Problem, Result
from .parse import MAX_SOURCE_BYTES, parse_plan
from .render import render_plan


def _code_details(plan: Plan) -> Iterator[tuple[str, CodeDetail]]:
    for view in plan.views:
        blocks = [view.items]
        if view.compact_items:
            blocks.append(view.compact_items)
        for items in blocks:
            for item in items:
                code = getattr(item, "code", None)
                if code is None:
                    continue
                yield f"views/{view.id}/items/{item.id}", code


def verify_repo_sources(plan: Plan, repo: Path) -> tuple[Problem, ...]:
    """Check every existing-code snippet against the working tree of `repo`.

    Proposed snippets and diffs are authored, not extracted, so they are skipped.
    """
    problems: list[Problem] = []
    for location, code in _code_details(plan):
        if code.proposed or not code.snippet:
            continue
        if not code.lines:
            problems.append(Problem(location, f"code detail cites {code.path} without a line range; cannot verify it against the repo"))
            continue
        relative = Path(code.path)
        if relative.is_absolute() or ".." in relative.parts:
            problems.append(Problem(location, f"path {code.path!r} is not a relative path inside the repo"))
            continue
        try:
            text = (repo / relative).read_text(encoding="utf-8")
        except OSError as error:
            problems.append(Problem(location, f"cannot read {code.path} in the repo: {error.strerror or error}"))
            continue
        start_text, _, end_text = code.lines.partition("-")
        start, end = int(start_text), int(end_text) if end_text else int(start_text)
        file_lines = text.split("\n")
        if end > len(file_lines):
            problems.append(Problem(location, f"{code.path} has {len(file_lines)} lines; the code detail claims lines {code.lines}"))
            continue
        claimed_lines = code.snippet.split("\n")
        while claimed_lines and claimed_lines[-1] == "":
            claimed_lines.pop()
        excerpt_lines = file_lines[start - 1 : end]
        if claimed_lines != excerpt_lines:
            first = next(
                (index for index, pair in enumerate(zip(claimed_lines, excerpt_lines, strict=False)) if pair[0] != pair[1]),
                min(len(claimed_lines), len(excerpt_lines)),
            )
            problems.append(Problem(location, f"snippet does not match {code.path}:{code.lines} in the repo; first difference at line {start + first}"))
    return tuple(problems)


def build_file(source_path: Path, output_path: Path, repo: Path | None = None) -> Result[str]:
    try:
        with source_path.open("rb") as handle:
            raw = handle.read(MAX_SOURCE_BYTES + 1)
    except OSError as error:
        return Err((Problem(str(source_path), f"cannot read source: {error.strerror or error}"),))
    if len(raw) > MAX_SOURCE_BYTES:
        return Err((Problem(str(source_path), f"source exceeds {MAX_SOURCE_BYTES} bytes"),))
    try:
        source = raw.decode("utf-8")
    except UnicodeDecodeError as error:
        return Err((Problem(str(source_path), f"input is not UTF-8 (byte {error.start})"),))
    parsed = parse_plan(source)
    if isinstance(parsed, Err):
        return Err(tuple(Problem(f"{source_path}:{problem.path}", problem.message) for problem in parsed.problems))
    if repo is not None:
        problems = verify_repo_sources(parsed.value, repo)
        if problems:
            return Err(tuple(Problem(f"{source_path}:{problem.path}", problem.message) for problem in problems))
    rendered = render_plan(parsed.value)
    if isinstance(rendered, Err):
        return Err(tuple(Problem(f"{source_path}:{problem.path}", problem.message) for problem in rendered.problems))
    temp_name: str | None = None
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        descriptor, temp_name = tempfile.mkstemp(prefix=".planviz-", suffix=".tmp", dir=output_path.parent)
        with os.fdopen(descriptor, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(rendered.value)
            handle.flush()
            os.fsync(handle.fileno())
        Path(temp_name).replace(output_path)
        temp_name = None
    except OSError as error:
        return Err((Problem(str(output_path), f"cannot write output: {error.strerror or error}"),))
    finally:
        if temp_name is not None:
            with contextlib.suppress(OSError):
                Path(temp_name).unlink()
    return Ok(f"wrote {output_path}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="planviz",
        description="Build one self-contained offline technical-plan document from JSON.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    command = subparsers.add_parser("build", help="render a version 1 JSON plan")
    command.add_argument("source", type=Path)
    command.add_argument("-o", "--output", type=Path, required=True)
    command.add_argument("--repo", type=Path, default=None, help="verify existing-code snippets byte-for-byte against this repository checkout")
    args = parser.parse_args(argv)
    result = build_file(args.source, args.output, args.repo)
    if isinstance(result, Err):
        for problem in result.problems:
            print(f"planviz: {problem.path}: {problem.message}", file=sys.stderr)
        return 2
    print(result.value)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
