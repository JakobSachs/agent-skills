# Shared changes

Use this path for features, refactors and changes affecting other callers, shared contracts or durable data. Reuse earlier work when the inputs and evidence still match. The coordinator chooses the next step. Specialists return evidence for their assignment.

## Research and design

1. [Research the change](../../researching-changes/SKILL.md). Trace the caller and the code that owns the policy. Name an applicable decision, a precedent worth following and any misleading example. For a chosen refactor, start from the existing findings. Use [architecture exploration](../../improve-codebase-architecture/SKILL.md) only to find candidates.
2. [Design from the caller](../../codebase-design/SKILL.md). Record the real call, failure behavior, owner, constraints, rejected shortcut and numbered acceptance examples. Include a realistic future change. For dependent phases, save the design in the project's design directory or alongside its plan.
3. Give an independent [conformance reviewer](../../checking-architecture/SKILL.md) the proposed design, original goal and decision sources. Require evidence for each violation. Fix the earliest faulty assumption. A preference alone cannot block the design.

## Plan and review

1. [Plan the change](../../planning-changes/SKILL.md). Keep a single slice in one note. Use phase files and a test map for dependent work. Map each criterion to a task, expected outcome and [test](../../writing-good-tests/SKILL.md) or justified manual check.
2. Give a fresh [plan reviewer](../../reviewing-changes/SKILL.md) the original request, design, decisions, current code and plan. Ask how a faithful implementation could still miss the goal. Correct the design for an invalid approach, the plan for missing work. Verify the correction before execution.

## Implement and verify

1. Implement one phase at a time. [Delegate](../../delegating-work/SKILL.md) independent work when useful. Supply the actual caller, decision references, task and counterexample. Otherwise implement directly. Apply the relevant [Python](../../python-house-style/SKILL.md) or [Rust](../../rust-house-style/SKILL.md) conventions.
2. Exercise the failure case, implement and verify the real path. For a new pattern, prove the first working caller before copying it. Have an independent reviewer check each intermediate phase against its brief and [applicable decisions](../../checking-architecture/SKILL.md). Combine the last phase check with integrated review of the same diff.
3. Update affected [docs](../../writing-docs/SKILL.md). Run required checks on the assembled change. For UI work, verify the affected flow and states. Use [ui-council](../../ui-council/SKILL.md) or [auditing-security](../../auditing-security/SKILL.md) when requested or required by the project.
4. [Review the integrated change](../../reviewing-changes/SKILL.md). Use one independent reviewer for a small feature and all three specialist roles for a substantial change. After required reports arrive and blockers clear, have a fresh reviewer [audit coverage](../../writing-good-tests/SKILL.md). Use the [routes](routes.md) to return findings.
5. [Report](../../communicating/SKILL.md) the result, verification, pending checks and deferrals. Draft a [merge request](../../writing-mrs/SKILL.md) if asked.

## Independent work

Use the host's available workers or separate sessions. Give each the relevant skill location, request, working root, exact artifact or diff, constraints and return format. Check that they can read their inputs. Parallel work is optional. Keep independent reviewers isolated from each other's reports.

Without an independent reviewer, prepare a [handoff](handoff.md) for the missing review. Continue authorized work that does not depend on the result. Label any self-check accurately and leave the independent verdict pending. Never grant a pass because a worker or tool was unavailable.
