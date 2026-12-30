---
name: workflow
description: "Implement, fix, resume or hand off a code change, including making a failing test pass. Check the impact before choosing a local fix, a plan or an independent review."
---

# Coordinating a code change

Establish the outcome, exclusions, stopping point and what would convince the user it worked. If asked only for a diagnosis, [design or plan](../planning-changes/SKILL.md), explanation or review, stop there. If assigned one part, return evidence for that part.

For an unclear outcome, use the `clarifying-requirements` skill. Check what the repository can settle before asking the user.

## Find the decision that changes the work

- On [resume](references/handoff.md), check what's still true.
- If a write may have succeeded, establish its outcome before reproducing or retrying it.
- For a bug, use existing evidence or a safe, isolated reproduction. [Diagnose](../diagnosing-failures/SKILL.md) an unknown cause before choosing a fix.
- Trace the affected caller. If the behavior already works, show the evidence.
- Find where the project already produces, validates or hides the same data, and which of those rules the new path must obey.
- Check whether the edit changes shared behavior, permissions, stored data or rollout. Even one line can change who gets access.

For a low-risk local edit with a clear check, including a small feature, make the change, run the check and inspect the diff. For shared or consequential changes, first settle:

- **Where does the rule belong?** [Trace the existing rule](../investigating-a-codebase/SKILL.md). If responsibility changes, [sketch a call](../designing-module-interfaces/SKILL.md) and walk a failure through it. Get the user's answer on [choices reserved for them](../designing-module-interfaces/references/decisions.md) before depending on it.
- **What has to work first?** [Plan](../planning-changes/SKILL.md) when sequencing, recovery or a handoff matters. Prove a new pattern on one real path before spreading it. Use the `delegating-work` skill for independent work if the host permits.
- **What could pass unnoticed?** Name a shortcut that would pass the obvious test and a [check](../writing-tests/SKILL.md) that exposes it. For permissions, durable writes or rollout, include what must stay protected on failure. Seek [review](../reviewing-changes/SKILL.md) while a consequential mistake is still cheap to correct.

For example, CSV input for an importer may take one adapter and an integration test. If the importer commits per row and CSV must be atomic, settle who owns rollback first.

Always follow project conventions. Where there are none, use the `rust-house-style` or `python-house-style` skill for new Rust or Python. For web UI, use `building-frontends`.

## Finish the work

On failure, find the first wrong assumption. If the plan omitted a consumer, fix the plan and affected work. If code diverged from a sound plan, fix the code. Rerun the failing example and the checks the correction affects.

- Base each attempt on a changed explanation, not just a new error message. Don't repeat an unchanged fix or question. Rerun an unchanged check only to measure an intermittent failure or finish an interrupted run.
- Stop after two failed repairs, or sooner when no safe check can distinguish the remaining explanations. A changed error doesn't reset the count, but removing one cause and exposing another is progress. Give the user the failing example, attempts and a recommendation, then continue independent work.
- Don't skip, loosen or special-case a check to make it pass. Change a test's guarantee only when the requested behavior changes it, or the user agrees after you show why the test is wrong.

For a bug, repeat the safe failure case against the fix. Check the assembled change against the request, including production wiring, [affected documentation](../writing-documentation/SKILL.md) and required project checks. Inspect the complete diff, including new files.

When someone else or another session will resume, [hand off](references/handoff.md) the revision, changes, disproved explanations, failed repairs and next action. For a pending required review, include the [brief](../reviewing-changes/references/brief.md) with the exact snapshot, review question and checks run.

Report results, evidence and gaps in the `communicating` skill's final report shape. If tools prevent edits or checks, distinguish proposed work from observed results. Publishing, merging, deploying, discarding work you didn't create, rewriting shared history and deleting data each need their own authorization.
