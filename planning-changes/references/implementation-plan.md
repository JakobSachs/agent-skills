# Phased implementation plans

Use this format for a large change whose design is settled. It follows the phase, task, and acceptance coverage format in [Ed's implementation planning skill](https://github.com/ed3dai/ed3d-plugins/blob/0c90f4b5f0395a9281b0c78b7d463d1306d8eee9/plugins/ed3d-plan-and-execute/skills/writing-implementation-plans/SKILL.md).

Use the project’s plan format when available. With authorized file output, one file per independently checkable phase can help. Otherwise use sections in the reply. Give each phase enough context for someone else to pick it up. Check actual files and APIs where accessible and label any proposed interfaces or assumptions.

```markdown
# Feature: phase N, observable outcome

Design: reviewed design or decision record, scope and approval source
Decisions: current IDs, owning modules and links to the applicable rules
Caller: one real use and the failure or shortcut to rule out
Verified against: revision, relevant files and current interfaces
Goal: what works at the end of the phase
Depends on: required earlier outcomes and inputs

## Acceptance coverage
- feature.AC1.1: exact behavior and the task that verifies it

<!-- START_TASK_1 -->
### Task 1: one executable outcome
- Files: exact paths to create, modify, and test
- Prerequisites: earlier tasks or inputs that must exist first
- Implementation: ordered changes, with code for decisions the worker should not have to remake
- Verification: exact commands, expected results and a case that rejects the obvious shortcut
- Done: the evidence the next task can rely on
<!-- END_TASK_1 -->

## Phase completion
Combined checks, affected caller trace and what the next phase can rely on.
```

For [coordinated work](../../workflow/SKILL.md), keep review results, unresolved attempts and the [next action](../../workflow/references/handoff.md) with the plan.

Map each acceptance criterion to an owning phase or task, a check and an expected result, including failure cases. Keep this mapping inline or reuse the project’s coverage file. Explain any human checks. Confirm that each dependency is scheduled before its consumers.
