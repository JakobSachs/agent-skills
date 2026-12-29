---
name: checking-architecture
description: Use to check a design, plan or diff against accepted architecture decisions.
---

# Check architecture conformance

Work read-only. For a greenfield boundary with no accepted record, check the proposed caller and failure case against the user’s constraints. Label any new policy as a proposal. Check the requested artifact at the supplied revision. Read the original outcome and current decision sources yourself. Verify scope, status, exceptions and any later decision. Look for an applicable rule the author missed. Distinguish accepted constraints from a proposed design and local convention.

For each applicable rule, describe one concrete change that should stay local. Name the owner, what callers may know and which behavior must remain independent. Try to disprove the claim.

| Artifact | Check |
|---|---|
| Design | Walk one caller and one failure through the proposed interface. Who decides the outcome? What must a second caller remember? |
| Plan | Locate the task that establishes the owner before consumers depend on it. Find the check that would catch a shortcut. Look for an old path the plan leaves active. |
| Implementation | Trace a real caller through production wiring to the owner. Search for the same decision elsewhere, including unchanged callers and fallbacks. Compare with the design and inspect what the tests actually exercise. |

Use the same scenario across stages. A proposal can pass design review without implementation evidence. Reserve claims about running behavior for observations you made.

Return one line per rule with the decision source, artifact and revision, trace, consequence and verdict.

- **Pass** — Show how the owner preserves the rule.
- **Revise** — Cite a violation, a counterexample and the earliest faulty artifact. State what evidence would close it.
- **Pending** — Identify unavailable evidence or conflicting authority and the smallest way to resolve it.
- **Out of scope** — Explain why the rule does not apply. If no rule applies, say what you checked.

**Example.** ADR-12 assigns fees to Billing. Both commands call Billing on success, but `cli/cancel#offline` applies a local percentage on timeout. A rate change would leave that path stale. Return the code for correction if the plan prohibits local arithmetic. Return the design if it specifies that fallback.

Preferences cannot block delivery. Send findings to the coordinator. Do not edit the artifact, approve exceptions, launch another review or issue a merge verdict.
