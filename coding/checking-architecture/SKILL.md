---
name: checking-architecture
description: "Check a design, plan or implementation against accepted architecture decisions or explicit design constraints. Trace which component actually enforces each rule. To find refactoring opportunities with no decision to check against, use improving-codebase-architecture."
---

# Checking architecture conformance

Work read-only on the requested revision. Check the original goal and binding decisions, including their scope, exceptions and any later revisions. Look for an applicable rule the author missed.

If there is no accepted decision, test the proposed caller and failure case against the user’s constraints. Label new policy as a proposal. If a decision source is unavailable, state what remains pending.

For each applicable rule, pick a plausible future change the rule says should stay inside one module. Name that module, what callers may know and which behavior must remain independent. Then look for a path where the change would leak elsewhere.

| Artifact | Check |
|---|---|
| Design | Walk one caller and one failure through the proposed interface. Who decides the outcome? What must a second caller remember? |
| Plan | Locate the task that establishes the owner before consumers depend on it. Find the check that would catch a shortcut. Look for an old path the plan leaves active. |
| Implementation | Trace a real caller through production wiring to the owner. Search for the same decision elsewhere, including unchanged callers and fallbacks. Compare with the design and inspect what the tests actually exercise. |

Use the same scenario across stages. A proposal can pass design review without implementation evidence. Reserve claims about running behavior for observations you made.

Group rules that rely on the same evidence. For each group, lead with the verdict, then give the decision source, artifact and revision, trace and consequence.

- **Pass** — Show how the owner preserves the rule.
- **Revise** — Cite a violation, a counterexample and the earliest faulty artifact. State what evidence would close it.
- **Pending** — Identify unavailable evidence or conflicting authority and the smallest way to resolve it.
- **Out of scope** — Explain why the rule does not apply. If no rule applies, say what you checked.

For example:

> **Revise: cancellation fees are also decided in the CLI.**
> - Source: ADR-12 assigns fees to Billing.
> - Checked: implementation at `3f2a91c`.
> - Trace: both commands call Billing on success, but `cli/cancel#offline` applies a local percentage on timeout.
> - Consequence: a rate change would leave that path stale.
> - Earliest fault: the code, because the plan prohibits local arithmetic.
> - Closes when: a timeout test shows the offline path using Billing's fee.

If the design had specified that fallback, the design would be the earliest fault. For a Pass, the source, revision and trace usually fit in one line.

Your own design preferences can't justify a Revise verdict, so list them separately as suggestions. If assigned by another agent, send it the findings. Do not edit the artifact, approve exceptions, launch another review or issue a merge verdict.
