# Agent skills

Twenty-seven Agent Skills for coding agents: a workflow for code changes plus specialists for diagnosis, design, planning, review, tests and writing. Use [workflow](workflow/SKILL.md) to make, fix or resume a code change. Ask a specialist directly for a diagnosis, technical design, plan, critique or other focused result.

## Install

Each top-level directory is one skill, with its name and description in its `SKILL.md`. Install the skills side by side in one discovery directory, so that each `SKILL.md` sits one level down, as in `~/.agents/skills/workflow/SKILL.md`. A clone of this repository at `~/.agents/skills` works for Pi and Codex, and `git pull` then updates it. If you copy the skills instead, keep their references, assets, licence files and notices with them, because skills link to their siblings.

| Harness | User scope | Repo scope |
|---|---|---|
| Pi | `~/.pi/agent/skills/` | `.pi/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |

Pi can also load the folder in place with `--skill`, and it reads `~/.agents/skills/` and `.agents/skills/` too. It loads `.pi/skills/` only after you trust the project. Run `/reload` after changing the files. Claude Code and Codex read only their own locations. Codex follows a symlinked skill folder.

**Upgrading from the earlier collection.** In a clone of this repository, `git pull` handles the upgrade. For a copied install, remove the earlier collection first. Otherwise its nine renamed skills stay active beside the new ones, and copying over the old directories keeps files this version dropped, such as `workflow/references/routes.md`. When two skills share a name, Claude Code prefers the personal one and Pi keeps the first one it finds.

Links inside a skill are relative to the file that contains them, as in ordinary Markdown. The Agent Skills specification and Pi's skill prompt resolve relative paths from the skill directory instead. The two differ only for links inside `references/`, and the session guidance restates the file-relative rule. If a host restricts access to individual skill folders, load the named sibling separately or supply the needed reference with the assignment.

## Session guidance

[session.md](session.md) adds general defaults: what counts as authorization, when to ask the user, how to treat material you examine and how to report. No skill requires it, or a particular command prefix, model or worker API. Load it as personal instructions, not in a repository's AGENTS.md:

| Harness | How |
|---|---|
| Pi | `pi --append-system-prompt "$kit/session.md"` |
| Claude Code | `claude --append-system-prompt-file "$kit/session.md"` |
| Codex | Add its text to `~/.codex/AGENTS.md` |

## Example

From the target project, with `kit` set to the actual path of the collection:

```sh
kit="/path/to/agent-skills"
pi --no-skills --skill "$kit"
```

```text
/skill:workflow Fix the export preview skipping its last row.
/skill:diagnosing-failures Find out why a retry duplicates an order. Diagnosis only.
/skill:planning-changes Plan the migration. Account for clients that stay on the old version.
/skill:reviewing-changes Check whether a failed batch can leave partial writes.
```

In Claude Code, invoke a skill as `/workflow …`, and in Codex as `$workflow …`. Some hosts ship their own review or security-review commands. To get this collection's version, name the skill.

Use shared paths when everyone can read the same revision. Otherwise pass the relevant files or patch with the brief. The host enforces access and worker isolation. When a required capability is missing, continue what you can verify and name the gap. A self-check cannot supply an independent verdict.

The install paths and Pi commands were checked against each host's documentation and Pi's source. No install was exercised for this revision. Read [the design and name changes](DESIGN.md) or try the [behavior checks](CASES.md).

## Change a system

- [workflow](workflow/SKILL.md) — Implement, fix, resume or hand off a code change, including making a failing test pass.
- [clarifying-requirements](clarifying-requirements/SKILL.md) — Explore requirements, interview the user ('grill me') or challenge assumptions about scope, business rules and user experience.
- [investigating-a-codebase](investigating-a-codebase/SKILL.md) — Find how a feature works or check assumptions before a change.
- [checking-external-claims](checking-external-claims/SKILL.md) — Verify an external API, dependency, technical comparison or current practice.
- [diagnosing-failures](diagnosing-failures/SKILL.md) — Investigate a bug, failing test or unexpected behavior whose cause is unknown, or retry a failed or interrupted operation.
- [designing-module-interfaces](designing-module-interfaces/SKILL.md) — Design a module boundary from a realistic call and its failure case.

## Plan and review

- [checking-architecture](checking-architecture/SKILL.md) — Check a design, plan or implementation against accepted architecture decisions or explicit design constraints.
- [planning-changes](planning-changes/SKILL.md) — Design a change across components, prepare an implementation plan or plan a phased rollout and rollback.
- [delegating-work](delegating-work/SKILL.md) — Brief another agent, fan one task out across many files, tests or directories, or verify a worker's result.
- [reviewing-changes](reviewing-changes/SKILL.md) — Review a design, plan, diff, PR or MR for missed requirements, reachable defects, misplaced responsibilities and unnecessary work.
- [improving-codebase-architecture](improving-codebase-architecture/SKILL.md) — Find and rank refactoring opportunities where coupling makes changes difficult.
- [deslop-please](deslop-please/SKILL.md) — Run or interpret deslop-please architectural diagnostics.

## Check behavior

- [writing-tests](writing-tests/SKILL.md) — Write or review tests and properties, check acceptance coverage and identify redundant tests.
- [testing-deletions](testing-deletions/SKILL.md) — Check whether a specific edit or code path is necessary when inspection is inconclusive.
- [proptest-praxis](proptest-praxis/SKILL.md) — Hunt for correctness bugs with a property-testing campaign, or run a bounded search.
- [auditing-security](auditing-security/SKILL.md) — Run an explicitly requested security audit or vulnerability review of a patch, pull request or code area.

## Apply conventions, design UIs and draw diagrams

- [rust-house-style](rust-house-style/SKILL.md) — Apply the Rust house style when writing or reviewing Rust code.
- [python-house-style](python-house-style/SKILL.md) — Apply the Python house style when writing or reviewing Python code.
- [designing-for-interrupted-attention](designing-for-interrupted-attention/SKILL.md) — Design or review a UI so people can return to unfinished work after an interruption.
- [ui-council](ui-council/SKILL.md) — Run an independent visual design review from screenshots and source, when one is explicitly requested.
- [drawing-technical-diagrams](drawing-technical-diagrams/SKILL.md) — Draw a diagram that explains a system, flow or mechanism.

## Write for readers

- [communicating](communicating/SKILL.md) — Phrase your own chat answers, explanations and progress updates to the user.
- [writing-comments](writing-comments/SKILL.md) — Add, edit or review source-code comments and docstrings.
- [writing-documentation](writing-documentation/SKILL.md) — Write, update or review guides, customer documentation, project instructions such as AGENTS.md, or commit messages.
- [writing-merge-requests](writing-merge-requests/SKILL.md) — Draft or revise a merge request or pull request title and description.
- [writing-naturally](writing-naturally/SKILL.md) — Draft or revise prose for other readers, and critique formulaic or AI-sounding writing.
- [writing-skills](writing-skills/SKILL.md) — Create, revise or shorten a reusable SKILL.md, and test whether it triggers and changes behavior.

## Credits

This collection rewrites an earlier agent-skills collection. It draws on Polytoken 0.11.0, a general-purpose LLM harness, for the `investigating-a-codebase` name, the replace-or-patch and test-infrastructure checks in planning, the version-aware approach to external research and the fan-out procedure in `delegating-work`.

The phased plan format in `planning-changes` follows [Ed's implementation planning skill](https://github.com/ed3dai/ed3d-plugins/blob/0c90f4b5f0395a9281b0c78b7d463d1306d8eee9/plugins/ed3d-plan-and-execute/skills/writing-implementation-plans/SKILL.md).

`testing-deletions` borrows the one-edit-at-a-time comparison from [Delta Residue Attribution](https://arxiv.org/abs/2611.34875), without replaying the agent's editing history.

`proptest-praxis` is adapted from [Inanna Malick's skill of the same name](https://github.com/inanna-malick/agent-skills/tree/main/skills/proptest-praxis), MIT licence. Its licence is in [proptest-praxis/LICENSE](proptest-praxis/LICENSE).

`auditing-security` builds on the `security-review` command from Anthropic's [claude-code-security-review](https://github.com/anthropics/claude-code-security-review), MIT licence. The original is copied verbatim in `auditing-security/references/`, and its licence is in [auditing-security/LICENSE](auditing-security/LICENSE).

The notices in [improving-codebase-architecture](improving-codebase-architecture/NOTICE) and [writing-naturally](writing-naturally/NOTICE) cover earlier adaptations and examples.
