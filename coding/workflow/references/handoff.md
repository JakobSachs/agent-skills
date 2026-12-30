# Hand off work another session can resume

Write a record when a person or agent will have to reconstruct a decision, unfinished work or evidence. Prefer the session record or an existing plan. Post to an issue tracker or other shared system only when the user asks. If project writes are in scope and a plan spans sessions, a short `progress.md` beside the plan works. Otherwise return the record in the conversation. A local fix rarely needs a separate file.

Record the smallest amount that changes what the next person does. Link the authoritative design and plan, and any brief or report files the next step depends on. Include any uncommitted changes the next person needs to see, including untracked files, which `git diff` leaves out. A commit alone cannot identify a dirty checkout.

Use the labels below so the next session knows where to look, and drop any with nothing to say. If one sentence is enough to resume from, write the sentence.

> **Example handoff**
>
> **Goal and limits:** Import the entire CSV or leave storage unchanged. JSON behavior stays as it is. Stop after independent review.
>
> **State:** On `csv-import` at `a13ef20`, the uncommitted adapter and test are in the attached patch. ADR-17 gives the service ownership of rollback. Phase 1 verified this for direct calls.
>
> **Open:** Phase 2. The CLI test returns the expected error on row 8 but a second connection still sees seven rows. Independent review is outstanding.
>
> **Failed repairs (1):** Buffering in the CLI fixed malformed input only. A storage error after validation still reproduces the failure.
>
> **Next:** Trace how the CLI opens the transaction before another repair. Recheck both errors from a new connection.

## Resume

Compare the saved request, instructions, decisions, working tree and inputs with the current ones. Reconstruct missing history from artifacts and label uncertainty. Preserve unrelated work. Recheck side effects before replaying an interrupted operation.

Keep evidence that still applies. A moved transaction boundary invalidates the caller trace and rollback checks. An unrelated README edit need not reopen the design. Carry forward disproved explanations, failed repairs, unresolved findings, required reviews and the original limits on authority. Earlier failed repairs still count toward the [stopping rule](../SKILL.md#finish-the-work). Continue at the earliest affected decision or incomplete task.
