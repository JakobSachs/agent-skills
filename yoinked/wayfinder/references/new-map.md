# Creating the map files

## `map.md`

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

## `tickets/<file>.md`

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

## Order

Write the map and the tickets you can phrase now, then add blocking links once every ticket has a file.
