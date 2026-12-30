---
name: writing-skills
description: "Create, revise or shorten a reusable SKILL.md. Fix overly broad or missed triggers, decide where rules belong and test whether the instructions change behavior."
---

# Writing skills

Start with a request the agent mishandled or instructions the user keeps repeating. What should the agent do differently next time? If the existing behavior already works, preserve it.

## Put the rule where it can work

Check what the target host actually loads, when it loads it and what tools the reader has. Keep a one-off constraint in the task, a local build convention in project guidance (`references/agent-context.md` in the `writing-documentation` skill) and a reusable procedure in a skill. Put instructions for a worker in its brief. Enforce access limits through host controls where available. A sentence in a skill can't grant access or enforce isolation.

## Make the skill recognizable

Choose a name a user could remember and a heading that names the same activity. In the description, identify a recognizable request and the useful distinction the skill makes. Add an exclusion when a neighboring skill could reasonably win the same task.

For example, “Trace production callers and decisions before changing an interface” and “Find the first divergence behind a failing test” both involve reading code. The goal tells the agent which procedure to choose.

## Write for decisions

Make the first decision clear. Specify the inputs that matter, the evidence to return and when to stop. Prescribe an order where changing it costs something. Give a reason and a contrasting example when judgment matters.

Distinguish a preference from a condition of success. Another renderer might establish that a diagram fits. A self-check can't fulfill a request for independent review. Describe what remains possible when a tool is absent. For a portable skill, name the capability the work needs and give tool-specific instructions only as examples.

Keep essential limits with the action. Link optional detail where it's used. Put a rule in one place when two roles depend on it. Bundle a script for repeated mechanical work. Give substantial drafts a [prose pass](../writing-naturally/SKILL.md).

## Try it

Check discovery and relative links in the intended host. Try a real request, a nearby request that should go elsewhere and a failure such as unavailable evidence. Inspect actions and output. A model repeating the right rule may still edit a file during a review.

For consequential revisions, compare fresh sessions with the same model, tools and inputs, changing only the instructions. Include a fresh case and one where tools or authorization are missing. For portable skills, repeat discovery from a different location and check what a second host actually receives. Report what you observed and which claims remain untested.

See the [Agent Skills specification](https://agentskills.io/specification) for format details.
