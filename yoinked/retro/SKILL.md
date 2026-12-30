---
name: retro
description: "Look back over a coding session and suggest changes to the agent's setup (checks, project guidance, skills, tools) that would prevent the same trouble. Use only when the user asks for a retrospective. To review the code itself, use reviewing-changes."
license: MIT
---

# Running a retrospective

Find what cost time or let a mistake through, and propose the smallest change to the agent's environment that would prevent it. Edit guidance, checks or skills only once the user picks them.

## Read what happened

Use the session the user names, or the current one. Where the host exposes the record, read it, including tool calls, failures and user corrections. If only a summary survives, say so and don't reconstruct details. Logs can hold secrets and private data: quote only what a finding needs and keep them out of shared files.

Name the moment each candidate cost something. "The agent edited the generated client twice before finding the schema" is a finding. "The docs could be clearer" isn't.

## Look for a cause you can change

- **Slow to find something.** Would a pointer from where the agent looked first have helped? Must files change together with nothing saying so?
- **A mistake a tool could catch.** Read the project's check commands and CI before proposing anything. A check that is broken or never runs is the finding, as is a project where nothing runs checks before a merge.
- **A mistake review missed.** Turn a fixed pattern, such as a banned API or import shape, into a lint rule, hook or CI job. Write guidance only for judgment calls a tool can't make, and put it where the project's reviewers already look.
- **Missing information.** Could the agent have had the dev server log, or read-only access to the service it was guessing about?
- **Expensive tool use.** Which call returned far too much, and what narrower command would have worked?
- **Guidance that doesn't help.** Suggest removing or moving always-loaded instructions that changed nothing, contradicted each other or repeat what a check enforces.

## Put the fix where it works

Prefer an automated check to a written rule. A rule that can be judged from the diff usually belongs in review, because the implementer is busy exploring and debugging.

For project instructions such as AGENTS.md, follow the agent context guidance in the `writing-documentation` skill. For a repeated procedure, use the `writing-skills` skill to decide whether it deserves a skill and how to trigger it. Extend an existing document or skill before adding one.

## Report

List proposals costliest problem first, each with session evidence, the change, where it goes and how you'd know it worked. Say when a problem is unlikely to recur. If the session went well, say so and stop.
