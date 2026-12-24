# Phased implementation plans

Use this format for a large change whose design is settled. It follows the phase, task, and acceptance coverage format in [Ed's implementation planning skill](https://github.com/ed3dai/ed3d-plugins/blob/0c90f4b5f0395a9281b0c78b7d463d1306d8eee9/plugins/ed3d-plan-and-execute/skills/writing-implementation-plans/SKILL.md).

Use the project's plan directory, or `docs/implementation-plans/YYYY-MM-DD-feature/`. Write one `phase_##.md` per independently checkable outcome. A worker should be able to read a phase and its referenced design rather than reconstruct a conversation. Use the actual checked-out files and APIs, not illustrative code from the design. Split the plan if it is too large to review or execute as one unit.

```markdown
# Feature: phase N, observable outcome

Design: approved design or decision record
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
Combined checks and what the next phase can rely on.
```

Keep one `test-requirements.md` mapping each acceptance criterion to an owning phase/task, test path, and expected result, including failure cases. Use operational checks for setup work and explain any acceptance checks that require a human. Read the plan and coverage map together before handing off: every promised behavior needs a check that proves it, and no task should require a contract that a later task creates.
