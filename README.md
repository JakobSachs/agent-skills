# Agent skills

Agent Skills for coding agents. Start with [workflow](workflow/SKILL.md) for a code change, or ask for a specialist by name.

## Install

Clone this repository as `~/.agents/skills`, which Codex and Pi read. Claude Code reads `~/.claude/skills/`, so link the skills there:

```sh
cd ~/.agents/skills
mkdir -p ~/.claude/skills
for f in */SKILL.md */*/SKILL.md; do ln -sfn "$PWD/${f%/SKILL.md}" ~/.claude/skills/; done
```

Then `git pull` updates every harness. After pulling new skills, rerun the loop to link them. If you copy the skills instead, keep the directory layout, including the subfolders, because skills link to each other's files.

## Skills

- **Code changes:** workflow, clarifying-requirements, investigating-a-codebase, checking-external-claims, diagnosing-failures, designing-module-interfaces
- **Planning and review:** checking-architecture, planning-changes, delegating-work, reviewing-changes, improving-codebase-architecture, deslop-please
- **Testing:** writing-tests, testing-deletions, proptest-praxis, auditing-security
- **Languages**, in `languages/`: rust-house-style, python-house-style
- **UI**, in `ui/`: building-frontends, designing-for-interrupted-attention, ui-council
- **Diagrams:** drawing-technical-diagrams
- **Writing:** communicating, writing-comments, writing-documentation, writing-merge-requests, writing-naturally, writing-skills
- **Adapted from other people's skills:** retro, wayfinder, wizard, librarian, summarize and web-browser, in [yoinked/](yoinked/README.md)

## Credits

- `proptest-praxis` is adapted from [Inanna Malick's skill](https://github.com/inanna-malick/agent-skills/tree/main/skills/proptest-praxis) under the MIT licence.
- `auditing-security` builds on Anthropic's [claude-code-security-review](https://github.com/anthropics/claude-code-security-review) under the MIT licence.
- Both skills carry their licence in their own directories. `improving-codebase-architecture` and `writing-naturally` carry notices for adapted material.
- `planning-changes` follows the plan format of [Ed's implementation planning skill](https://github.com/ed3dai/ed3d-plugins/blob/0c90f4b5f0395a9281b0c78b7d463d1306d8eee9/plugins/ed3d-plan-and-execute/skills/writing-implementation-plans/SKILL.md).
- `testing-deletions` borrows its comparison method from [Delta Residue Attribution](https://arxiv.org/abs/2611.34875).
- Parts of `planning-changes`, `checking-external-claims` and `delegating-work` draw on Polytoken 0.11.0.
