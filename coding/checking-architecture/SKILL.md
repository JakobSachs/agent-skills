---
name: checking-architecture
description: "Check a design, plan or implementation against accepted architecture decisions or explicit design constraints. Trace which component actually enforces each rule. To find refactoring opportunities with no decision to check against, use improving-codebase-architecture."
---

# Checking architecture conformance

Work read-only on the requested revision. Check the original goal and binding decisions, with their scope, exceptions and later revisions. Look for applicable rules the author missed.

No accepted decision → test the proposed caller and failure case against the user’s constraints, and label new policy as a proposal. Decision source unavailable → state what remains pending.

∀ applicable rule: pick a plausible future change the rule says should stay inside one module. Name that module, what callers may know and which behavior must remain independent. Then look for a path where the change would leak.

| Artifact | Check |
|---|---|
| Design | Walk one caller and one failure through the interface. Who decides the outcome? What must a second caller remember? |
| Plan | Find the task that establishes the owner before consumers depend on it, the check that would catch a shortcut, and any old path left active. |
| Implementation | Trace a real caller through production wiring to the owner. Search for the same decision elsewhere, including unchanged callers and fallbacks. Compare with the design and inspect what the tests actually exercise. |

Use the same scenario across stages. A design can pass without implementation evidence, but claim running behavior only from your own observations.

Group rules that share evidence. For each group, lead with the verdict, then give the decision source, artifact and revision, trace and consequence.

- **Pass:** show how the owner preserves the rule.
- **Revise:** cite a violation, a counterexample and the earliest faulty artifact. State what evidence would close it.
- **Pending:** identify unavailable evidence or conflicting authority and the smallest way to resolve it.
- **Out of scope:** explain why the rule does not apply. ¬∃ applicable rule → say what you checked.

**Example.** ADR-12 assigns fees to Billing. Both commands call Billing on success, but `cli/cancel#offline` applies a local percentage on timeout, which a rate change would leave stale. Return the code for correction if the plan prohibits local arithmetic, or the design if it specifies that fallback.

Your design preference ≠ grounds for Revise; list it separately as a suggestion. Assigned by another agent → send it the findings. Do not edit the artifact, approve exceptions, launch another review or issue a merge verdict.
