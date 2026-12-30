---
name: writing-documentation
description: "Write, update or review guides, customer documentation, project instructions such as AGENTS.md, decision records, or commit messages. Check commands and claims against the project, and update instructions a behavior change makes stale. For code comments, use writing-comments. For PR or MR text, use writing-merge-requests."
---

# Writing documentation

Start with what the reader can do. Give the commands and examples they need, checking paths, flags and expected results against the project. Identify unverified steps. See [documentation checks](references/docs.md) for guides and runbooks. To review a document, check each command, path and claim a reader would act on against the source, and report what fails. Give each failure as its location, what the document says, what the source shows and the correction.

When a contract changes, check the instructions readers and agents rely on. Update affected documents within scope. For [project guidance](references/agent-context.md), keep durable local rules near the code they govern.

Keep change history in the PR or [commit message](references/commits.md) and design rationale in the [decision record](../designing-module-interfaces/references/decisions.md#preserve-the-answer). Mention history in living docs only when it explains a current constraint. Give substantial drafts a prose pass (the `writing-naturally` skill). Skip that pass for a typo or command update.
