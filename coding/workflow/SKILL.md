---
name: workflow
description: "Implement, fix, resume or hand off a code change, including making a failing test pass. Check the impact before choosing a local fix, a plan or an independent review."
---

# Coordinating a code change

First establish the outcome, exclusions, stopping point, what the user would try and what would convince them it worked. Unclear outcome → `clarifying-requirements` skill; check what the repository can settle before asking.

- Asked only for a diagnosis, [design or plan](../planning-changes/SKILL.md), explanation or review → stop there.
- Assigned one part → return evidence for that part.

## Before choosing a change

- [Resuming](references/handoff.md) → check what's still true.
- A write may have succeeded → establish its outcome before reproducing or retrying it.
- Bug → use existing evidence or a safe, isolated reproduction. Unknown cause → [diagnose](../diagnosing-failures/SKILL.md) before choosing a fix.
- Trace the affected caller. Behavior already works → show the evidence.
- Find where the project already produces, validates or hides the same data, and which of those rules the new path must obey.
- Check whether the edit changes shared behavior, permissions, stored data or rollout. One line can change who gets access.

## Size the process

**Low-risk local edit with a clear check**, including a small feature: change, run the check, inspect the diff.

**Shared or consequential change**, first settle:

- **Where does the rule belong?** [Trace the existing rule](../investigating-a-codebase/SKILL.md). Responsibility changes → [sketch a call](../designing-module-interfaces/SKILL.md) and walk a failure through it. Get the user's answer on [choices reserved for them](../designing-module-interfaces/references/decisions.md) before depending on it.
- **What has to work first?** Sequencing, recovery or a handoff matters → [plan](../planning-changes/SKILL.md). Prove a new pattern on one real path before spreading it. Independent work → `delegating-work` skill, if the host permits.
- **What could pass unnoticed?** Name a shortcut that would pass the obvious test, and a [check](../writing-tests/SKILL.md) that exposes it. Permissions, durable writes or rollout → include what must stay protected on failure. Seek [review](../reviewing-changes/SKILL.md) while a consequential mistake is still cheap to correct.

Example: CSV import looks like one adapter and an integration test. But the importer commits per row and CSV must be atomic → settle who owns rollback first.

Follow project conventions. None → `rust-house-style` or `python-house-style` for new Rust or Python.

For any web UI, use `building-frontends`.

## Finish the work

**On failure**, find the first wrong assumption, apply the matching fix, then rerun the failing example and the checks the correction affects.

- Plan omitted a consumer → fix the plan and affected work.
- Code diverged from a sound plan → fix the code.

**Limits on retrying:**

- Base each attempt on a changed explanation, not just a new error message.
- Don't repeat an unchanged fix or question. Rerun an unchanged check only to measure an intermittent failure or finish an interrupted run.
- Stop after 2 failed repairs, or sooner when no safe check can distinguish the remaining explanations. A changed error doesn't reset the count, but removing one cause and exposing another is progress. Then give the user the failing example, attempts and a recommendation, and continue independent work.
- Don't skip, loosen or special-case a check to make it pass. Change a test's guarantee only when the requested behavior changes it, or the user agrees after you show why the test is wrong.

**Before reporting:**

- Bug → repeat the safe failure case against the fix.
- Check the assembled change against the request, including production wiring, [affected documentation](../writing-documentation/SKILL.md) and required project checks.
- Inspect the complete diff, including new files.
- Someone else or another session will resume, or a required review is pending → write a [handoff](references/handoff.md), which lists what to record.

Report results, evidence and gaps in the `communicating` skill's final report shape. Tools prevent edits or checks → separate proposed work from observed results.

Publishing, merging, deploying, discarding work you didn't create, rewriting shared history and deleting data each need their own authorization.
