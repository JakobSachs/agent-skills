# When to ask the user

Check whether the request, an active decision or a project rule already settles the choice. If so, apply it. Keep local, reversible choices with the agent. A new helper, a legacy exception or two plausible implementations alone do not require a discussion.

When the user has explicitly delegated a choice, use that judgment within its stated limits and report consequential assumptions. Otherwise, pause the affected work and ask when choosing would change the promised behavior, widen the agreed scope, reopen an accepted decision, commit several consumers to a hard-to-reverse contract or cross a protected boundary. If another agent assigned your work, bring the question to it. Obtain any missing authorization separately. Resolve factual uncertainty from the repository first. Continue independent work.

Show the smallest caller or failure case where the options differ. Recommend one option, state its cost and ask the one question whose answer changes the work. For a larger discussion use [clarifying-requirements](../../clarifying-requirements/SKILL.md). Never infer permission from silence.

> If row 8 fails, should rows 1–7 be visible? I recommend rolling back the batch because clients currently retry the whole file. Keeping earlier rows would require a retry token. Which behavior should clients rely on?

## Preserve the answer

For an authorized documentation update, use the project's decision record or agreed design. Otherwise return the proposed entry in the reply. Keep proposals distinct from accepted decisions and record the scope of any exception. A design choice cannot grant permission to edit a protected area.

| Field | Example |
|---|---|
| ID, status and source | ADR-17, accepted, the user's decision in the import design |
| Applies when | A caller submits one batch for import |
| Decision and owning module | The import service owns the transaction. Adapters submit one batch. |
| Reason | A rejected batch must leave existing data intact and add no rows. |
| Counterexample | The CSV adapter commits each row and fails at row 8. |
| Evidence | Seed an unrelated record. Force write 8 to fail. A fresh connection must see exactly the original records. |
| Revisit when | A client explicitly needs partial success. |

A lost reply after commit is a separate case. If safe retries are promised, test resubmission after a lost reply and count the effects. Atomicity alone cannot prevent a second committed batch.

Link the record from affected plans and briefs. When authorized, update [local guidance](../../writing-documentation/references/agent-context.md) if future agents could miss the decision. Mark superseded decisions and recheck affected work.
