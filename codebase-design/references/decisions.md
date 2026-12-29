# When to involve the owner

Check whether the request, an active decision or a project rule already settles the choice. If so, apply it. Keep local, reversible choices with the agent. A new helper, a legacy exception or two plausible implementations alone do not require a discussion.

Pause the affected work when choosing would change the promised behavior, reopen an accepted decision, commit several consumers to a hard-to-reverse contract or cross a protected boundary without authorization. Resolve factual uncertainty from the repository first. Continue independent work.

Show the smallest caller or failure case where the options differ. Recommend one option, state its cost and ask the one question whose answer changes the work. For a larger discussion use [grill-me](../../grill-me/SKILL.md). Never infer permission from silence.

> If row 8 fails, should rows 1–7 be visible? I recommend rolling back the batch because clients currently retry the whole file. Keeping earlier rows would require a retry token. Which behavior should clients rely on?

## Preserve the answer

Use the project's existing decision record for a lasting constraint. If none exists, put the following short entry in the agreed design. Keep a proposed decision visibly proposed until the authorized decision maker settles it. Record explicit exceptions with their scope. A design choice cannot grant permission to edit a protected area.

| Field | Example |
|---|---|
| ID, status and source | ADR-17, accepted, owner's decision in the import design |
| Applies when | A caller submits one batch for import |
| Owner and rule | Import service owns atomicity. Adapters pass the batch once. |
| Reason | Retrying a failed batch must not duplicate earlier rows. |
| Counterexample | The CSV adapter commits each row and fails at row 8. |
| Evidence | Trace the transaction boundary. Fail row 8 and verify zero visible rows. |
| Revisit when | A client explicitly needs partial success. |

Link the record from the affected plan and briefs. Update [local project guidance](../../writing-docs/references/agent-context.md) if future agents would otherwise miss the rule. Keep one authoritative copy. On a changed answer, mark the old decision superseded and recheck affected designs, tasks and verdicts. Resume the earliest invalidated step. If the answer only clarifies a constraint, resume where work paused.
