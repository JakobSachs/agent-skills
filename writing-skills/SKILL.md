---
name: writing-skills
description: "Create, revise, or shorten agent skills. Use when turning repeated instructions into a SKILL.md or correcting a skill that loads too often or misses relevant requests."
---

# Writing skills

- **Capture something reusable.** Save instructions the user would otherwise repeat, or prevent a recurring mistake. Start with examples and corrections already in the conversation.
- **Make the trigger specific.** In the description, say what the skill does and when it applies, using words the user would actually use. Check one request that should load it and one similar request that shouldn't.
- **Prefer decision rules.** Say what changes the next action. Prescribe steps when order matters or mistakes are costly. Explain why when it helps the agent apply the rule.
- **Show the difference with an example.** Use one or two examples when a choice is easy to misread. For instance, use Excalidraw for an editable system map and HTML for a process the reader can step through. Replace prose the example already explains.
- **Avoid duplication.** Keep task details in the request and repo rules in project guidance. In the skill, link each reference where it's needed. Bundle a script if the agent keeps rewriting it.

For new skills and substantial rewrites, review the wording with [writing-naturally](../writing-naturally/SKILL.md). Adjust after real use. Reserve model comparisons for broad or consequential changes. If you run one, include a case where a missing tool or unclear permission prevents the usual workflow.

## References

- [Agent Skills specification](https://agentskills.io/specification): format and loading.
- [OpenAI skill-creator](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md): choosing between instructions, references, and scripts.
- [Anthropic skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md): evaluating behavior and trigger accuracy when needed.
