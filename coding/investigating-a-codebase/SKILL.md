---
name: investigating-a-codebase
description: "Find how a feature works or check assumptions before a change. Trace real callers and distinguish accepted decisions from examples that happen to exist. For a bug, failing test or other unexpected behavior, use diagnosing-failures."
---

# Investigating a codebase

## Pick the depth

| Request | Do | Stop when |
|---|---|---|
| Lookup | Confirm the answer; give path and symbol. | You have. |
| Explanation | Trace one representative request end to end; name the entry point and the code that decides the result. | The reader could predict a nearby case. |
| Broader question | Identify the assumption to check (a design names a moved file, a caller bypasses the proposed owner, the feature already exists), then trace as below. | The assumption is settled, or you can say what's missing. |
| Design | Trace as below. | You can name the owner, the constraint and a check that would expose a wrong choice. |

## Trace

1. Follow a real request for the wanted behavior from the caller to the deciding code. No working path → use an intended caller and label assumptions.
2. Follow a failure path or second caller that might invalidate your first impression. Another caller depends on the same rule → look beyond the proposed edit.
3. Name the entry point, owner, tests and revision.
4. Read the nearest project instructions, domain terms, current decisions and relevant earlier plans. Follow supersession links and check deferrals.

Keep binding decisions, observations and proposals apart. ∀ claim that affects the design: cite a path and symbol, or a record ID.

- **Before a design or change** → open [precedents](references/precedents.md): what to reuse, what to avoid, what to do when no precedent exists.
- **Uncertain behavior** → find the cheapest observation that distinguishes the options. Reproducible surprise → [diagnosing-failures](../diagnosing-failures/SKILL.md). Dependency or service guarantee → check it against the version in use (`checking-external-claims` skill).

## Report

Before reporting something absent, search by behavior as well as name, including alternate entry points, and give the scope searched and anything inaccessible. Partial search ≠ absence.

For a design, report the caller trace, applicable rules, precedent to follow or avoid, uncertainty that could change the design and what the sources leave unverified. Cite existing notes.
