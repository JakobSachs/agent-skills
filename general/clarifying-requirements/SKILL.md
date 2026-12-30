---
name: clarifying-requirements
description: "Explore requirements, interview the user ('grill me') or challenge assumptions about scope, business rules and user experience. Ask about choices that change the outcome."
---

# Clarifying requirements

Work out what the user wants to be true and what to leave alone. If the brief and evidence settle that, proceed within the request. If the user explicitly wants an interview, challenge the assumptions most likely to change the outcome.

## Separate what you can learn from what the user decides

Read the relevant behavior, examples and decisions first. Code can show that a retry duplicates rows from a partial import. Whether to keep those rows is a product decision.

Ask the question whose answer would change the most work. Give a concrete example where the choices differ, recommend one if the evidence supports it and name the cost. Use free text if the alternatives would be artificial. Make the question answerable outside the conversation.

> If row 8 is invalid, should the first seven rows remain visible? I recommend rolling back the whole file. Keeping earlier rows would require a way to avoid duplicates when clients resubmit it.

Settle dependent choices in order: whether a message can have several owners comes before notifications. Group questions whose answers won't affect each other. If a prototype or observation would settle more than discussion, say what it would show.

## Know when to move on

For a single unresolved choice, use the decision rule (`references/decisions.md` in the `designing-module-interfaces` skill). Decide routine, reversible details yourself. If the user delegates judgment, state consequential assumptions and stay within that delegation.

End an interview with the agreed behavior, exclusions, a failure example and remaining choices. Discussion alone authorizes no implementation. If work is already authorized, continue once the next step's answers are clear.
