---
name: wayfinder
description: "Map the open decisions in an effort too large or unclear for one session, then settle them one at a time across sessions until it can be planned. Use only when the user asks for a wayfinder map or to continue one. If the change can already be designed or scheduled, use planning-changes."
license: MIT
---

# Mapping the decisions in a large effort

Map the decisions needed to reach a **destination**, such as a spec to hand off, a decision to lock or a migration to schedule. Each **ticket** is one question whose answer is a decision. The map is finished when nothing is left to decide before the work.

Leave building to a later task unless the user asked for it and the map's notes say so. If you're tempted to build, check whether the map is already finished.

## Keep the map in files

Default to local Markdown in the project's place for plans, or else `wayfinder/<effort>/`, with a `map.md` and one file per ticket under `tickets/`. If project writes are out of scope, ask where to keep it. Use an issue tracker only when the user asks: the map becomes a parent issue, and the tracker's child, assignee and blocking features replace the fields below.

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
Status: open | claimed by <session> on <date> | closed
Blocked by: <links to tickets, or none>

## Question
<One decision, small enough for one session.>

## Answer
<Filled in on closing, with links to evidence.>
```

Answers live in tickets, with a one-line gist in the map. Refer to tickets by title, not number, when talking to the user.

Write a ticket once you can state its question precisely, even if blocked. Until then leave it under **Not yet clear**, without splitting it into guesses. Work past the destination goes under **Out of scope** and returns only if the user moves the destination.

## Choose how a ticket gets answered

- **Interview.** The default. Use the `clarifying-requirements` skill. Never supply the user's side of the conversation.
- **Research.** A fact outside the project decides the question. Use the `checking-external-claims` skill. If the finding leaves a choice, open an interview ticket blocked by this one.
- **Prototype.** The user needs to see how something looks or behaves. Build the cheapest throwaway that shows the difference, link it and get their reaction.
- **Task.** A decision needs something done first, such as getting service access or loading sample data. Do it if authorized, or give the user exact steps. Record what later tickets need, but never a secret's value.

## Start a map

1. Settle the destination with the user first, because it sets the scope.
2. Collect open decisions across the whole effort before exploring any in depth. If they'd fit in one session, say no map is needed and suggest the `planning-changes` skill.
3. Write the map and the tickets you can phrase now, then add blocking links once every ticket has a file.
4. Resolve research tickets now if useful. They're independent, so you can delegate them with the `delegating-work` skill where the host permits, one ticket file per worker.
5. Show the user the map and stop, leaving other tickets for later sessions.

## Continue a map

1. Read the map, then only the tickets you need.
2. Take the ticket the user names, or the first that is open, unblocked and unclaimed. Mark it claimed, with the date, before working, since other sessions may share the map. If a claim looks abandoned, ask the user whether to take it over.
3. Settle it. Except for research, settle one ticket per session, so each decision gets the user's full attention. Follow the decision guidance in the `designing-module-interfaces` skill for what needs the user and what to record.
4. Write the answer, close the ticket and add its line to the map. If the project keeps decision records, link the record, don't copy it.
5. Update what the answer changed. Turn newly clear questions into tickets and remove them from **Not yet clear**. Close tickets it put out of scope, and reopen or correct decisions it contradicts.

If every remaining ticket is claimed or blocked, report what they're waiting for. If none remain but **Not yet clear** has entries, work through those with the user. When both are empty, summarize the route and hand it to the `planning-changes` skill or whatever the destination calls for.
