---
name: writing-skills
description: "Create, revise, or shorten agent skills. Use when turning repeated instructions into a SKILL.md or fixing when an existing skill activates."
---

# Writing skills

- **Capture something reusable.** Save instructions the user would otherwise repeat, or prevent a recurring mistake. Start with examples and corrections already in the conversation.
- **Make the trigger specific.** In the description, say what the skill does and when it applies, using words the user would actually use. Check one request that should load it and one similar request that shouldn't.
- **Prefer decision rules.** Say what changes the next action. Prescribe steps when order matters or mistakes are costly. Explain why when it helps the agent apply the rule.
- **Give each instruction one home.** Task details go in the request, repo rules in project guidance, and reusable instructions in the skill. Delete duplication. Link references only for tasks that need them; bundle a script if the agent would otherwise keep rewriting it.

Read the draft against the two requests. Adjust after real use; reserve model comparisons for broad or consequential changes.

## References

- [Agent Skills specification](https://agentskills.io/specification): format and loading.
- [OpenAI skill-creator](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md): choosing between instructions, references, and scripts.
- [Anthropic skill-creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md): evaluating behavior and trigger accuracy when needed.
