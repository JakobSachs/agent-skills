# When to ask the user

Check whether the request, an active decision or a project rule already settles the choice. If so, apply it. Keep local, reversible choices with the agent. A new helper, a legacy exception or two plausible implementations alone do not require a discussion.

When the user has explicitly delegated a choice, use that judgment within its stated limits and report consequential assumptions. Otherwise, pause the affected work and ask when choosing would change the promised behavior, widen the agreed scope, reopen an accepted decision, commit several consumers to a hard-to-reverse contract or cross a protected boundary. If another agent assigned your work, bring the question to it. Obtain any missing authorization separately. Resolve factual uncertainty from the repository first. Continue independent work.

Show the smallest caller or failure case where the options differ. Recommend one option, state its cost and ask the one question whose answer changes the work. For a larger discussion use [clarifying-requirements](../../clarifying-requirements/SKILL.md). Never infer permission from silence.

> If row 8 fails, should rows 1–7 be visible? I recommend rolling back the batch because clients currently retry the whole file. Keeping earlier rows would require a retry token. Which behavior should clients rely on?

## Preserve the answer

When the user or a project rule asks for a record, write it. That request covers the record file, not other documentation. Otherwise, suggest one only when the decision is costly to reverse, would surprise a reader and settled a real trade-off, and put the proposed entry in your reply. Existing code isn't evidence of a decision. Follow the project's existing location, numbering and format for decisions. If it has none, add `docs/decisions/NNNN-slug.md` with the fields below that apply.

Keep proposals distinct from accepted decisions and record the scope of any exception. A design choice cannot grant permission to edit a protected area. Record only what the user decided. Leave out an owner, mechanism or counterexample you chose yourself, or label it as yours. Don't invent the user's reasons. Write "not stated" and mention the gap in your reply. Label proposed checks as not yet run. If the code doesn't follow the decision yet, say so in the record's status and in your reply.

| Field | Example |
|---|---|
| ID, status and source | ADR-17, accepted, the user's decision in the import design |
| Applies when | A caller submits one batch for import |
| Decision and owning module | The import service owns the transaction. Adapters submit one batch. |
| Reason | A rejected batch must leave existing data intact and add no rows. |
| Counterexample | The CSV adapter commits each row and fails at row 8. |
| Evidence | Seed an unrelated record. Force write 8 to fail. A fresh connection must see exactly the original records. |
| Alternatives rejected | Keep rows 1–7 visible. Clients retry the whole file, so this would need a retry token. |
| Revisit when | A client explicitly needs partial success. |

A lost reply after commit is a separate case. If safe retries are promised, test resubmission after a lost reply and count the effects. Atomicity alone cannot prevent a second committed batch.

If future agents could miss the decision, add one line to the [project guidance](../../writing-documentation/references/agent-context.md) that loads where it applies, usually the nearest AGENTS.md, saying when to read the record. If editing that file is outside the request, propose the line in your reply. Link the record from affected plans and briefs.

When a decision is reversed, write a new record, mark the old one superseded, link them, move the pointer and recheck affected work. For an approved exception or narrower scope, add it to the accepted record with its source and recheck the work it affects. Otherwise edit an accepted record only to correct it or update its status.
