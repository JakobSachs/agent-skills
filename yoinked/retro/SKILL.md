---
name: retro
description: "Look back over a coding session and suggest changes to the agent's setup, such as checks, project guidance, skills or tools, that would prevent the same trouble next time. Use only when the user asks for a retrospective. Not for reviewing the code itself, which belongs to reviewing-changes."
license: MIT
---

# Running a retrospective

Find what cost the session time or let a mistake through, then propose the smallest change to the agent's environment that would prevent it. Return proposals. Edit guidance, checks or skills only once the user picks them.

## Read what happened

Use the session the user names, or the current one. Read the actual record where the host exposes it, including tool calls, failures and user corrections. If only a summary survives, say so and don't reconstruct details from it. Session logs can hold secrets and private data, so quote only what a finding needs and keep them out of shared files.

For each candidate, name the moment it cost something. "The agent edited the generated client twice before finding the schema" is a finding. "The docs could be clearer" isn't.

## Look for a cause you can change

- **Slow to find something.** Would a pointer from the place the agent looked first have helped? Look for files that must change together with nothing saying so.
- **A mistake a tool could catch.** Read the project's own check commands and CI before proposing anything. A check that exists but is broken or never runs is the finding. So is a project where nothing runs the checks before a merge.
- **A mistake review missed.** Give a fixed pattern, such as a banned API or import shape, a lint rule, hook or CI job. Write guidance only for judgment calls a tool can't make, and put it where the project's reviewers already look.
- **Missing information.** Could the agent have read the dev server log, or had read-only access to the service it was guessing about?
- **Expensive tool use.** Which call returned far more than was needed, and what narrower command would have answered the question?
- **Guidance that doesn't earn its place.** Look for always-loaded instructions that changed nothing, contradicted each other or repeat what a check enforces. Suggest removing or moving them.

## Put the fix where it works

Prefer an automated check to a written rule. When a rule is needed, the implementer is already busy exploring and debugging, so a standard that can be judged from the diff usually belongs in review.

For project instructions such as AGENTS.md, follow the [agent context guidance](../../writing-documentation/references/agent-context.md) in writing-documentation. For a repeated procedure, use [writing-skills](../../writing-skills/SKILL.md) to decide whether it deserves a skill and how to trigger it. Extend an existing document or skill before adding another.

## Report

List the proposals with the costliest problem first. For each, give the evidence from the session, the change and where it goes, and how you'd know it worked. Mark a one-off as a one-off. If the session went well, say so and stop.
