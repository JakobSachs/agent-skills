# Agent context files

Check which guidance the current environment reads and where it applies. AGENTS.md, CLAUDE.md and similar files load in every session, so keep only durable local guidance an agent could otherwise get wrong:

- Where to find task-specific sources and exact build, test or lint commands.
- Non-obvious conventions, operational constraints, ordering rules and directory contracts.

Put a repo map and global rules at the top level, narrower instructions near the relevant code. Prefer short, actionable bullets. Remove history, generic advice, absence claims and facts already maintained in code or linked docs. Update instructions when the behavior or contract they describe changes.
