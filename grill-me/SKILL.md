---
name: grill-me
description: Use when asked to explore requirements or work through related choices together.
---

# Grill me

Start with what the user wants to be true and what is out of scope. Use decisions already made in the conversation.

Ask the question whose answer would change the plan most. Ask dependent questions later. Group a few questions only when their answers won't change one another. Look up facts you can verify. Ask the user about priorities and trade-offs, and recommend an option when you can explain why.

If talking won't settle a choice, say what evidence or prototype would. When the main choices are clear, reflect back the outcome, constraints, and open decisions. Ask what you got wrong. An interview alone does not authorize implementation.

During [coordinated work](../workflow/SKILL.md), return the settled outcome, exclusions, failure examples and consequential open choices to the coordinator. Keep the original scope of permission. A request to build already made before the discussion still counts. For a single [architecture decision](../codebase-design/references/decisions.md), ask only the question that would change the design and resume when it is answered.

## Examples

- “Grill me on this shared inbox.” Ask whether a message has one owner or several before asking about permissions or notifications.
- “Help me decide how to migrate this API.” Read the existing contract and consumers first. Ask which clients must keep working, not which compatibility mechanism to build before that is known.
