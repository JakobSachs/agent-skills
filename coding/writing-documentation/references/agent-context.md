# Agent context files

Check which guidance the current environment reads and where it applies. In files such as AGENTS.md and CLAUDE.md, which load in every session, keep only durable local guidance an agent could otherwise get wrong:

- Where to find task-specific sources and exact build, test, or lint commands.
- Non-obvious conventions, operational constraints, ordering rules, and directory contracts.

Use a repo map and global rules at the top level; keep narrower instructions near the relevant code. Prefer short, actionable bullets. Remove history, generic advice, absence claims, and facts already maintained in code or linked docs. Update instructions when the behavior or contract they describe changes.
