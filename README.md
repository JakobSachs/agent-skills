# agent-skills

Give your agent reusable instructions for debugging, building, reviewing, and writing. Each skill covers one kind of work, so a small fix doesn't need the same process as a migration.

## Skills

| Skill | Use it for |
|---|---|
| `communicating` | engineering updates, reports, and handovers |
| `developing-features` | choosing how to handle a change that needs planning, coordination, or a release decision |
| `investigating` | diagnosing unexpected behavior with an unknown cause |
| `python-house-style` | writing or reviewing Python |
| `reviewing-changes` | reviewing a proposed design or diff, or triaging review findings |
| `rust-house-style` | writing or reviewing Rust |
| `writing-code` | choosing types, interfaces, and where effects belong |
| `writing-comments` | adding, revising, or reviewing code comments and docstrings |
| `writing-design-docs` | recording a consequential design decision or a plan someone else will implement |
| `writing-docs` | writing documentation, project guidance, commit messages, or PR descriptions |
| `writing-good-tests` | designing or reviewing assertions, fixtures, regressions, and properties |
| `writing-naturally` | drafting or revising prose |
| `writing-skills` | creating, revising, or shortening a skill |

Install the skills side by side so relative links between them resolve. Each follows the Open Agent Skills format.

## Install

| Harness | User scope | Repo scope |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Others | see the harness docs | |

Remove any existing skill with the same name first (for example an older `writing-comments`). Then, in sh or bash, from this directory:

```sh
mkdir -p ~/.claude/skills ~/.agents/skills
for d in */; do ln -s "$PWD/${d%/}" ~/.claude/skills/; done   # Claude Code
for d in */; do ln -s "$PWD/${d%/}" ~/.agents/skills/; done   # Codex
```

If one of the two directories is a symlink to the other, run only one loop.

Keep project-specific instructions in your project's `AGENTS.md`, `CLAUDE.md`, or docs. See [writing-skills](writing-skills/SKILL.md) when adding or changing a skill.
