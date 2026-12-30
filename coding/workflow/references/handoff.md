# Hand off work another session can resume

Write a record when someone must reconstruct a decision, unfinished work or evidence. A local fix rarely needs its own file. Prefer the session record or existing plan. If project writes are in scope and a plan spans sessions, a short `progress.md` beside the plan works; otherwise use the conversation. Post to an issue tracker or other shared system only when the user asks.

Record only what changes the next person's actions. Link the authoritative design, plan and any brief or report the next step needs. Include needed uncommitted changes and untracked files, which `git diff` omits. A commit alone cannot identify a dirty checkout.

When someone else or another session will resume, hand off the revision, changes, disproved explanations, failed repairs and next action. For a pending required review, include the brief (`references/brief.md` in the `reviewing-changes` skill) with the exact snapshot, review question and checks run.

> **Example handoff**
>
> Import the entire CSV or leave storage unchanged. JSON behavior stays as it is. Stop after independent review.
>
> On `csv-import` at `a13ef20`, the uncommitted adapter and test are in the attached patch. ADR-17 gives the service ownership of rollback. Phase 1 verified this for direct calls.
>
> Phase 2 is open. The CLI test returns the expected error on row 8 but a second connection still sees seven rows. Buffering in the CLI fixed malformed input only. A storage error after validation still reproduces the failure.
>
> Trace how the CLI opens the transaction before another repair. Recheck both errors from a new connection. Independent review is outstanding.

## Resume

Compare the saved request, instructions, decisions, working tree and inputs with the current ones. Reconstruct missing history from artifacts and label uncertainty. Preserve unrelated work. Recheck side effects before replaying an interrupted operation.

Keep evidence that still applies: a moved transaction boundary invalidates the caller trace and rollback checks; an unrelated README edit doesn't reopen the design. Carry forward disproved explanations, failed repairs, unresolved findings, required reviews and the original limits on authority. Earlier failed repairs count toward the [stopping rule](../SKILL.md#finish-the-work). Continue at the earliest affected decision or incomplete task.
