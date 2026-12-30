---
name: writing-skills
description: "Create, revise or shorten a reusable SKILL.md. Fix overly broad or missed triggers, decide where rules belong and test whether the instructions change behavior."
---

# Writing skills

Start with a request the agent mishandled or instructions the user keeps repeating. Decide what the agent should do differently. Preserve behavior that already works.

## Put the rule where it can work

Check what the target host loads, when it loads it and what tools the reader has.

| Rule | Home |
|---|---|
| One-off constraint | The task |
| Local build convention | Project guidance (`references/agent-context.md` in the `writing-documentation` skill) |
| Reusable procedure | A skill |
| Instructions for a worker | Its brief |
| Access limit | Host controls where available. A skill can't grant access or enforce isolation. |

## Make the skill recognizable

Choose a name a user could remember and a heading that names the same activity. The description needs a recognizable request and what distinguishes this skill. Add an exclusion when a neighboring skill could reasonably win the same task.

Describe the goal, not a shared activity such as reading code: “Trace production callers and decisions before changing an interface” or “Find the first divergence behind a failing test.”

## Write for decisions

Use `iff`, ∀, ∧, ∨, →, ≠, ≥ and ⊆ where they are exact and shorter. Keep permission limits in words: "only if" is not `iff`.

Make the first decision clear. Specify the inputs that matter, the evidence to return and when to stop. Prescribe an order only where changing it costs something. Where judgment matters, give a reason and a contrasting example.

Distinguish a preference from a condition of success. Another renderer might show that a diagram fits, but a self-check can't replace a requested independent review. Say what remains possible when a tool is absent. In a portable skill, name the capability needed and give tool-specific instructions only as examples.

Keep essential limits with the action and link optional detail where it's used. Put a rule that two roles depend on in one place. Bundle a script for repeated mechanical work. Give substantial drafts a [prose pass](../writing-naturally/SKILL.md).

## Try it

Check discovery and relative links in the intended host. Try a real request, a nearby request that should go elsewhere and a failure such as unavailable evidence. Inspect actions as well as output: a model that repeats the right rule may still edit a file during a review.

For consequential revisions, compare fresh sessions with the same model, tools and inputs, changing only the instructions. Include a fresh case and one with missing tools or authorization. For portable skills, repeat discovery from another location and check what a second host receives. Report what you observed and what remains untested.

Format details: [Agent Skills specification](https://agentskills.io/specification).
