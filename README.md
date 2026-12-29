# agent-skills

Give your agent reusable instructions for debugging, building, reviewing, and writing. Each skill covers one kind of work, so a small fix doesn't need the same process as a migration.

## Use the workflow

Use [workflow](workflow/SKILL.md) to make or resume a code change. Small fixes get a direct check. Unknown bugs go through [investigation](investigating/SKILL.md). Shared changes get [research](researching-changes/SKILL.md), design, [architecture checks](checking-architecture/SKILL.md), planning and review. Use individual skills for narrower requests.

In [Pi](https://github.com/earendil-works/pi/blob/main/packages/coding-agent/docs/skills.md), point `--skill` at the folder containing the skill directories. Run this from the project you want to change.

```sh
pi --skill /absolute/path/to/agent-skills
```

Ask normally, or invoke the skill explicitly.

```text
/skill:workflow Fix the date formatter dropping the timezone.
/skill:workflow Add atomic CSV import. Stop at reviewed code.
/skill:workflow Resume the import plan from phase 2.
```

For another harness, discover the sibling `SKILL.md` files by name and description. Load their bodies on demand. Resolve links relative to the file containing them. See the [routes](workflow/references/routes.md) and [handoff](workflow/references/handoff.md). The host supplies tools, separate workers and durable storage. If workers run in fresh sessions, give them access to the relevant skills and project files. Leave independent reviews pending when no separate reviewer is available.

## Skills

| Skill | Use it for |
|---|---|
| `auditing-security` | high-confidence security audits of a diff, repository, or area |
| `checking-architecture` | verifying a design, plan or diff against accepted architectural decisions |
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
| `researching-changes` | tracing ownership, current decisions and precedents before designing a change |
| `reviewing-changes` | reviewing a diff or design for correctness, duplicated responsibilities and unnecessary code, or checking a public-facing change |
| `rust-house-style` | writing or reviewing Rust |
| `technical-diagrams` | showing how a system fits together or how a process changes over time |
| `testing-deletions` | checking whether a specific edit or code path matters by trying the change without it in an isolated copy |
| `ui-council` | independent multi-model visual review of a UI, with scored quality gates and verified scoped fixes |
| `workflow` | making or resuming a code change, from a tiny fix to a phased feature |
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
| Pi | `~/.pi/agent/skills/` | `.pi/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Others | see the harness docs | |

For a persistent installation, place the skill directories side by side in one supported location. Avoid duplicate skill names. Pi also reads `~/.agents/skills/` and project `.agents/skills/`. Use `/reload` after changing skills in a running Pi session.

Keep project-specific decisions and commands in the project. See [writing-skills](writing-skills/SKILL.md) when adding or changing a skill.

## Credits

`testing-deletions` borrows the one-edit-at-a-time comparison from [Delta Residue Attribution](https://arxiv.org/abs/2611.34875), without replaying the agent's editing history.

`proptest-praxis` is adapted from [Inanna Malick's skill of the same name](https://github.com/inanna-malick/agent-skills/tree/main/skills/proptest-praxis), MIT licence. Its licence is in `proptest-praxis/LICENSE`.

`auditing-security` builds on the `security-review` command from Anthropic's [claude-code-security-review](https://github.com/anthropics/claude-code-security-review), MIT licence. The original is copied verbatim in `auditing-security/references/`, and its licence is in `auditing-security/LICENSE`.
