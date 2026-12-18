# agent-skills

Give your agent reusable instructions for debugging, building, reviewing, and writing. Each skill covers one kind of work, so a small fix doesn't need the same process as a migration.

## Skills

| Skill | Use it for |
|---|---|
| `auditing-security` | high-confidence security audits of a diff, repository, or area |
| `codebase-design` | designing module interfaces from real caller examples and checking the resulting call sites |
| `communicating` | plain-language answers, explanations, and updates in chat |
| `delegating-work` | briefing a coding subagent and independently checking whether its result meets the user's goal |
| `designing-for-interrupted-attention` | ADHD-friendly UX and flows where people need to preserve their place and resume after interruptions |
| `deslop-please` | interpreting architectural diagnostics and comparing dependencies across refactors |
| `grill-me` | working through product or technical requirements with the user |
| `improve-codebase-architecture` | finding and ranking refactoring candidates where coupling makes code hard to change or test |
| `investigating` | diagnosing unexpected behavior with an unknown cause |
| `planning-changes` | planning a consequential change, recording a design, or preparing an implementation handoff |
| `proptest-praxis` | property-testing campaigns that find correctness bugs with reference models and operation sequences |
| `python-house-style` | writing or reviewing Python |
| `reviewing-changes` | reviewing a diff or design for correctness, duplicated responsibilities and unnecessary code, or checking a public-facing change |
| `rust-house-style` | writing or reviewing Rust |
| `technical-diagrams` | showing how a system fits together or how a process changes over time |
| `testing-deletions` | checking whether a specific edit or code path matters by trying the change without it in an isolated copy |
| `ui-council` | independent multi-model visual review of a UI, with scored quality gates and verified scoped fixes |
| `writing-comments` | adding, revising, or reviewing code comments and docstrings |
| `writing-docs` | writing documentation, project guidance, or commit messages |
| `writing-good-tests` | designing or reviewing assertions, fixtures, regressions, and properties |
| `writing-mrs` | drafting merge request or pull request titles and descriptions, with a diagram or screenshots |
| `writing-naturally` | drafting or revising text to read or share outside the chat |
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
for d in */; do [ ! -f "$d/SKILL.md" ] || ln -s "$PWD/${d%/}" ~/.claude/skills/; done   # Claude Code
for d in */; do [ ! -f "$d/SKILL.md" ] || ln -s "$PWD/${d%/}" ~/.agents/skills/; done   # Codex
```

If one of the two directories is a symlink to the other, run only one loop.

Keep project-specific instructions in your project's `AGENTS.md`, `CLAUDE.md`, or docs. See [writing-skills](writing-skills/SKILL.md) when adding or changing a skill.

## Credits

`testing-deletions` borrows the one-edit-at-a-time comparison from [Delta Residue Attribution](https://arxiv.org/abs/2611.34875), without replaying the agent's editing history.

`proptest-praxis` is adapted from [Inanna Malick's skill of the same name](https://github.com/inanna-malick/agent-skills/tree/main/skills/proptest-praxis), MIT licence. Its licence is in `proptest-praxis/LICENSE`.

`auditing-security` builds on the `security-review` command from Anthropic's [claude-code-security-review](https://github.com/anthropics/claude-code-security-review), MIT licence. The original is copied verbatim in `auditing-security/references/`, and its licence is in `auditing-security/LICENSE`.
