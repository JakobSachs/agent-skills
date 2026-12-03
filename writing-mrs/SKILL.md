---
name: writing-mrs
description: "Draft or revise merge request and pull request titles or descriptions, with a diagram or screenshots when they help reviewers. Reviewing the change itself: reviewing-changes. Commit messages: writing-docs."
---

# Writing merge requests

Write the description as a ramp: each section is harder than the one before, and a reader who stops at any section still has a correct picture. Keep the same order in every MR so reviewers learn where to look. If the repository has an MR template, fill it and apply these rules inside it.

Read the diff, the commits, the ticket, and any earlier description first. Keep every fact from them or cut it on purpose. Don't add a reason, incident, or rule the sources don't state; if the motivation is missing, ask the author. Keep a human-written note at the top of an existing description byte for byte.

## The ramp

```md
<What: one or two plain sentences on the behavior, not the mechanism. State the exact scope: not "every request" if 35% are exempt.>

---

### Why
<Who hit what, when, how bad. One number. Preconditions that make the change safe now.>

---

### How
<2 to 5 bullets on the shape of the change. Every deny path, fallback, and known gap.>

<One picture, chosen by type (below). Its structure matches these bullets.>

> [!warning]
> <Only for an action someone must take: rollout order, migration, manual step.>

---

<details><summary><b>Decisions</b> (n)</summary>

| Question | Picked | Not picked, why |
|---|---|---|

</details>

<details><summary><b>Topic</b>: the takeaway in one line</summary>

<One deep topic per fold: a side fix, a limit, review findings, evidence.>

</details>

---

### Verify

<One line, only from results you observed: n tests, which fail on the base branch (only if you ran them there), suite status. Not covered: the gap. If nothing ran, say "Tests not run".>

<details><summary><b>Tests</b> (n)</summary>

- [x] <what it proves>. <"Fails on the base branch" only if you ran it there.>
- [ ] <check after deploy: the command and the number to watch>

</details>
```

## Size

| Size | Change | Shape |
|---|---|---|
| XS | One value, a version bump, a typo | What, 1 to 3 bullets, "Check after merge". No headings. |
| S | One bug in one module | What (the symptom users saw), Why (the cause), a picture if UI, Verify unfolded. No folds. |
| M | One behavior change | Full ramp, one picture. |
| L | Several parts, or a user-visible feature | Full ramp, one fold per part. |
| XL | A new system or a phase of a plan | L, plus where it sits in the plan and a Review fold. Ask first whether to split it. |

## The picture

| Change | Picture |
|---|---|
| UI | Screenshots, Before and After, same scenario and state. Always. |
| Refactor, architecture | Flowchart of the control flow, Before and After |
| Race, ordering, protocol | Sequence diagram; SVG lanes if timing matters |
| Lifecycle | State diagram, Before and After |
| Rule, access check | Flowchart with one path per case |
| Performance | Table of measured numbers, in % with the base |
| Config | Table: environment, before, after |

Before and After must still differ with the labels covered, and the difference must be the change. Mirror both sides so they come out the same size. Mermaid kit, SVG templates, screenshots, and uploads: [visuals](references/visuals.md). General diagram rules: [technical-diagrams](../technical-diagrams/SKILL.md).

## Wording

Write for someone who knows the product but not this week's work. Name things by what they are ("the nightly cleanup job", not `sweep_v2`); introduce a new term once in plain words and keep that name, including in the title. Leave out file, function, and class names unless the reader acts on them, such as a setting, a command, or a log line to search. Link a file that matters with words, pinned to a commit.

- Title in the repository's commit style, sentence case.
- Bold at most one fact per section: the outcome, the key number, or the risk. Code formatting only for what the reader types or searches.
- Don't restate the diff. No `@` mentions, no names of managers or escalations. Add AI attribution only if the repository requires it.
- Every fold summary is `<b>Name</b>` plus the takeaway or a count, so a fully folded MR still reads as a list of findings. Drop empty sections. Don't fold two tests or fewer. Put blank lines around `<details>` and `---`.

For the prose pass, use [writing-naturally](../writing-naturally/SKILL.md).

## Before uploading or posting

1. Before uploading any image, check it and the text for secrets, customer data, real user names, and internal URLs, and confirm you may post there. An upload is reachable by its URL even if the MR stays a draft or is confidential. While drafting, keep images local and leave placeholders.
2. Compare against the sources: every fact kept or cut on purpose, no added reasons, no test result you didn't observe.
3. Read only What and Why as a stranger. Rewrite until they work alone.
4. Preview each picture on the target forge and check that it matches the How.
