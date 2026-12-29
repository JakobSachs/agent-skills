# Handoff and resume

Keep one record for work that crosses phases, agents or sessions. Reuse durable harness state or the project’s existing tracker. If neither is available, use `progress.md` beside the plan. Keep one-session local fixes in the conversation. Respect read-only scope by returning the record in the response.

Update the record when a decision changes, a phase ends or work pauses. Give a fresh agent the record or a location it can read, plus the active skill path. Use stable project-relative paths and identify the checkout. Include uncommitted changes when recording what a reviewer inspected.

| Keep | Example |
|---|---|
| Goal, exclusions and stopping point | Import a CSV atomically. No partial success. Stop at reviewed code. |
| Source and revisions | Feature branch, merge base, current head, working diff identifier and changed files |
| Active decisions and evidence | ADR-17, import service owns the transaction. Link the record, caller and counterexample. |
| Design, plan, test map | Paths and versions. List approved exceptions and deferred work. |
| Step and evidence | Phase 2, Phase review. Include the reviewed diff, reviewer, command and observed result. |
| Open finding and attempts | Row 8 failure still leaves seven records. Caller cleanup failed once. Recheck transaction ownership. |
| Next action and permissions | Rethink the write boundary. No release authorization. |

## Resume

1. Compare the record with the current request, scoped instructions, active decisions, checkout and diff. Reopen the linked sources. If no record exists, reconstruct only what the artifacts support. Preserve unrelated work.
2. Identify the first invalidated step in [the routes](routes.md). A superseded decision may invalidate a design. A changed caller may invalidate a phase check. An unrelated docs edit need not reopen the design. Keep a pending review pending until the missing result arrives.
3. Carry forward valid results and unresolved attempts. If evidence is current, resume the saved step or the next uncompleted task. Verify the integrated change separately. A new session grants no new permission.

For a fresh planning session, supply the design and decision links. For execution, supply the whole plan directory, the working root and the active phase. Reuse existing ed3d artifacts and their checks. If an installed workflow already ran an equivalent review on the same inputs, verify its scope and reuse the result. A file handoff works without an automatic session switch.
