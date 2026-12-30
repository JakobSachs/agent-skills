---
name: writing-documentation
description: "Write, update or review guides, customer documentation, project instructions such as AGENTS.md, decision records, or commit messages. Check commands and claims against the project, and update instructions a behavior change makes stale. For code comments, use writing-comments. For PR or MR text, use writing-merge-requests."
---

# Writing documentation

Start with what the reader can do. Give the commands and examples they need, checking paths, flags and expected results against the project. Identify unverified steps. For guides and runbooks, see [documentation checks](references/docs.md). In a review, check every command, path and claim a reader would act on against the source, and report what fails.

When a contract changes, check the instructions readers and agents rely on, and update affected documents within scope. Keep durable local rules near the code they govern ([project guidance](references/agent-context.md)).

Change history belongs in the PR or [commit message](references/commits.md), design rationale in the [decision record](../designing-module-interfaces/references/decisions.md#preserve-the-answer). Living docs mention history only to explain a current constraint. Give substantial drafts a prose pass (`writing-naturally` skill), but not a typo or command update.
