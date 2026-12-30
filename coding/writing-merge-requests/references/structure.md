# Merge request structure

```md
<What: one or two plain sentences on the behavior, not the mechanism. State the exact scope: not "every request" if 35% are exempt.>

---

### Why
<The problem and its evidence: who hit what, when and how badly, if the sources say. For a change without an incident, the reason the sources give. Include a measurement if it explains the impact and the sources support it. Preconditions that make the change safe now.>

---

### How
<2 to 5 bullets on the shape of the change. Every deny path, fallback, known gap and risk a reviewer should weigh.>

<When a visual helps, choose one that shows the behavior described above.>

> [!warning]
> <Only for an action someone must take: rollout order, migration, manual step.>

---

<details><summary><b>Decisions</b> (n)</summary>

| Question | Picked | Not picked, why |
|---|---|---|

<Write "reason not stated" rather than inventing one.>

</details>

<details><summary><b>Topic</b>: the takeaway in one line</summary>

<One deep topic per fold: a side fix, a limit, review findings, evidence.>

</details>

---

### Verify

<Name the check, revision, outcome and source. Distinguish a local run from a CI report. State any coverage gap. Use “Tests not run” only when known, otherwise “Test status unknown”.>

<details><summary><b>Tests</b> (n)</summary>

- [x] <what the evidence proves and where it came from>. <Claim a base-branch failure only with a result for that revision.>
- [ ] <check after deploy: the command and the number or signal to watch>

</details>
```

If the destination doesn't render alerts such as `[!warning]`, use a bold first line instead.

## Folds

Keep the summary, risks, rollout actions and observed result visible; fold reasoning and individual checks. If large, account for every changed area, in the description or a fold.

Every fold summary is `<b>Name</b>` plus the takeaway or a count, so a fully folded MR reads as a list of findings. Drop empty sections. Don't fold two tests or fewer. Put blank lines around `<details>` and `---`.

## Size

| Size | Change | Shape |
|---|---|---|
| XS | One value, a version bump, a typo | What, 1 to 3 bullets, "Check after merge". No headings. |
| S | One bug in one module | What (the symptom users saw), Cause, a picture if UI, Verify unfolded. No folds. |
| M | One behavior change | Full structure, with a visual when useful. |
| L | Several parts, or a user-visible feature | Full structure, one fold per part. |
| XL | A new system or a phase of a plan | L, plus where it sits in the plan and a Review fold. |

For L and XL, flag a useful split when parts can ship independently.
