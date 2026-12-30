---
name: workflow
description: "Implement, fix, resume or hand off a code change, including making a failing test pass. Check the impact before choosing a local fix, a plan or an independent review."
---

# Coordinating a code change

Start with the outcome, exclusions and stopping point. What would the user try, and what would convince them it worked? For a diagnosis, [design or plan](../planning-changes/SKILL.md), explanation or review alone, stop at the requested result. If assigned one part, return evidence for that part.

If the outcome itself is unclear, [work through the requirements](../clarifying-requirements/SKILL.md). Check what the repository can settle before asking the user.

## Find the decision that changes the work

On [resume](references/handoff.md), check what's still true. If a write may already have succeeded, establish its outcome before reproducing or retrying it. Use existing evidence or a safe, isolated reproduction for a bug. [Diagnose](../diagnosing-failures/SKILL.md) an unknown cause before choosing a fix.

Trace the affected caller. If the behavior already works, show the evidence. Find where the project already produces, validates or hides the same data, and check which of its rules must also hold on the new path. Before treating an edit as local, check whether it changes shared behavior, permissions, stored data or rollout. One line can change who gets access.

For a low-risk local edit with a clear check, make the change, run the check and inspect the diff. This can include a small feature. For shared or consequential changes, work through these questions before editing.

- **Where does the rule belong?** [Trace the existing rule](../investigating-a-codebase/SKILL.md). If responsibility changes, [sketch a call](../designing-module-interfaces/SKILL.md) and walk a failure through it. Bring [choices reserved for the user](../designing-module-interfaces/references/decisions.md) to them before depending on an answer.
- **What has to work first?** [Plan](../planning-changes/SKILL.md) when sequencing, recovery or a handoff matters. Prove a new pattern on one real path before spreading it. [Delegate](../delegating-work/SKILL.md) when separate work can progress independently and the host permits it.
- **What could pass unnoticed?** Name a shortcut that would pass the obvious test. Choose a [check](../writing-tests/SKILL.md) that would expose it. For permissions, durable writes or rollout changes, include what must remain protected if the operation fails. Seek [review](../reviewing-changes/SKILL.md) while a consequential mistake is still cheap to correct.

For example, adding CSV input to an existing importer may take one adapter and an integration test. If the importer commits each row and CSV must be atomic, settle who owns rollback before adding the adapter.

On either path, follow the project's conventions. Where it has none, write new Rust or Python in the [Rust](../rust-house-style/SKILL.md) or [Python](../python-house-style/SKILL.md) house style. For web UI work, use [building-frontends](../building-frontends/SKILL.md).

## Finish the work

On failure, find the first wrong assumption. If the plan omitted a consumer, fix the plan and the affected work. If the code diverged from a sound plan, fix the code. Rerun the failing example and the checks the correction affects.

Base each new attempt on a changed explanation, not just a new error message. Don't repeat an unchanged fix or question. Rerun an unchanged check only to measure an intermittent failure or to finish an interrupted run. Stop after two failed repairs, or sooner when no safe check can distinguish the remaining explanations. A changed error message doesn't reset the count, but a repair that removes one cause and exposes another is progress. Bring the user the failing example, what you tried and a recommendation, then continue independent work.

Don't make a check pass by skipping, loosening or special-casing it. Change what a test guarantees only when the requested behavior changes it, or when you've shown the user why the test is wrong and they agree.

For a bug, repeat the safe failure case against the fix. Check the assembled change against the request, including production wiring, [affected documentation](../writing-documentation/SKILL.md) and required project checks. Inspect the complete diff, including new files.

When stopping work another person or session will resume, [hand off](references/handoff.md) the revision, changes, disproved explanations, failed repairs and next action. For a required review still pending, include the [brief](../reviewing-changes/references/brief.md) with the exact snapshot, review question and checks run.

Report results, evidence and gaps. If tools prevent edits or checks, distinguish proposed work from observed results. Publishing, merging and deployment require their own authorization. So do discarding work you didn't create, rewriting shared history and deleting data.
