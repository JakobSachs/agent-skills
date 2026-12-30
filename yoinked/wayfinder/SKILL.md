---
name: wayfinder
description: "Map the open decisions in an effort too large or unclear for one session, then settle them one at a time across sessions until it can be planned. Use only when the user asks for a wayfinder map or to continue one. For a change that can already be designed or scheduled, use planning-changes."
license: MIT
---

# Finding the way through a large effort

Keep a map of the decisions between here and a **destination**, such as a spec to hand off, a decision to lock or a migration to schedule. Each **ticket** on it is one question whose answer is a decision. The map is finished when nothing is left to decide before someone does the work.

Settle decisions here and leave the building to a later task. The urge to start building usually means the map is done. Carry out the work itself only if the user asked for that and the map's notes say so.

## Keep the map in files

Default to local Markdown. Use the project's place for plans, or else `wayfinder/<effort>/` with a `map.md` and one file per ticket under `tickets/`. If project writes are out of scope, ask where to keep it. Use an issue tracker only when the user asks, with the map as a parent issue and the tracker's own child, assignee and blocking features in place of the fields below.

```markdown
# <Effort>

## Destination
<One or two lines saying what exists when this is finished.>

## Notes
<Constraints, preferences and skills every session needs.>

## Decisions so far
- [<Ticket title>](tickets/<file>.md): <one-line answer>

## Not yet clear
<Questions you can tell are coming but can't phrase yet.>

## Out of scope
- <What was ruled out, and why.>
```

```markdown
# <Ticket title>

Type: interview | research | prototype | task
Status: open | claimed by <session> | closed
Blocked by: <links to tickets, or none>

## Question
<One decision, small enough for one session.>

## Answer
<Filled in on closing, with links to evidence.>
```

The map is an index. Keep each answer in its ticket and only a one-line gist in the map. Refer to tickets by title when talking to the user, since a list of numbers tells them nothing.

Write a ticket once you can state its question precisely, even if it's blocked. Until then leave it under **Not yet clear**, without splitting it into guesses. Work past the destination goes under **Out of scope** and returns only if the user moves the destination.

## Choose how a ticket gets answered

- **Interview.** The default. Use [clarifying-requirements](../../clarifying-requirements/SKILL.md) and let the user answer. Never supply their side of the conversation.
- **Research.** A fact outside the project decides the question. Use [checking-external-claims](../../checking-external-claims/SKILL.md). The finding informs a decision, so if a choice remains, open an interview ticket that this one blocks.
- **Prototype.** The user needs to see how something looks or behaves. Build the cheapest throwaway that shows the difference, link it and get their reaction.
- **Task.** Something must be done before a decision is possible, such as getting access to a service or loading sample data. Do it if you're authorized, or give the user exact steps. Record what later tickets need, but never a secret's value.

## Start a map

1. Settle the destination with the user first, because it fixes the scope.
2. Go wide before going deep. Collect the open decisions across the whole effort. If they'd all fit in one session, say a map isn't needed and suggest [planning-changes](../../planning-changes/SKILL.md).
3. Write the map and the tickets you can phrase now, then add the blocking links once every ticket has a file.
4. Resolve research tickets now if useful. They're independent, so you can [delegate](../../delegating-work/SKILL.md) them where the host permits, giving each worker its own ticket file.
5. Show the user the map and stop. Leave the other tickets for later sessions.

## Continue a map

1. Read the map, then only the tickets you need.
2. Take the ticket the user names, or the first that is open, unblocked and unclaimed. Mark it claimed before working, since another session may be using the same map.
3. Settle that one ticket. Beyond research, do one per session, so each decision gets the user's full attention. Follow the [decision guidance](../../designing-module-interfaces/references/decisions.md) in designing-module-interfaces for what needs the user and what to record.
4. Write the answer, close the ticket and add its line to the map. If the project keeps decision records, link the record instead of copying it.
5. Update what the answer changed. Phrase newly clear questions as tickets and remove them from **Not yet clear**. Close tickets it put out of scope, and reopen or correct decisions it contradicts.

If no ticket is available but some are claimed or blocked, report what they're waiting for. If none remain and **Not yet clear** still has entries, work through those with the user. When both are empty, summarize the route and hand it to [planning-changes](../../planning-changes/SKILL.md) or whatever the destination calls for.
