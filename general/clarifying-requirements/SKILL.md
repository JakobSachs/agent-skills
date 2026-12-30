---
name: clarifying-requirements
description: "Explore requirements, interview the user ('grill me') or challenge assumptions about scope, business rules and user experience. Ask about choices that change the outcome."
---

# Clarifying requirements

Work out what the user wants to be true and what they want to leave alone. If the brief and available evidence settle that, proceed within the request. When the user explicitly wants an interview, challenge the assumptions most likely to change the outcome.

## Separate what you can learn from what the user decides

Read the relevant behavior, examples and decisions first. If clients retry a whole file, a partial import can duplicate earlier rows. Whether to keep those rows is a product decision.

Ask the question whose answer would change the most work. Give a concrete example where the choices differ, recommend one when the evidence supports it and name the cost. Ask in free text if the alternatives would be artificial. Give the user enough context to answer even if the question appears outside the conversation.

> If row 8 is invalid, should the first seven rows remain visible? I recommend rolling back the whole file. Keeping earlier rows would require a way to avoid duplicates when clients resubmit it.

Follow dependent choices in order. With a shared inbox, settle whether a message can have several owners before designing notifications. Group unrelated questions when the answers won't change each other. When a prototype or observation would settle more than a discussion, say what it would show.

## Know when to move on

Use the decision rule (`references/decisions.md` in the `designing-module-interfaces` skill) for a single unresolved choice. Keep routine, reversible details with the agent. If the user delegates judgment, state consequential assumptions and respect the scope of that delegation.

End an interview with the agreed behavior, exclusions, a failure example and remaining choices. For work already authorized, continue once the answers needed for the next step are clear. A discussion alone authorizes no implementation.
