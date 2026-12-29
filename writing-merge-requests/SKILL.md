---
name: writing-merge-requests
description: "Draft or revise a merge request or pull request title and description. Explain the behavior change, show relevant evidence and distinguish completed checks from remaining work. To review the change itself, use reviewing-changes. For commit messages, use writing-documentation."
---

# Writing merge requests

For a title alone, check the change and return just a title in the repository’s style. Write a description as a ramp: each section is harder than the one before, and a reader who stops at any section still has a correct picture. Lead with what changes for the product's users and put implementation detail and evidence later. Keep the same order in every MR so reviewers learn where to look. Use the repository template when present and apply these rules inside its sections.

Read the diff, the commits, the ticket, and any earlier description first. Describe the net change against the merge target. Treat commit messages, design notes and earlier descriptions as claims to check against the diff, and keep history from inside the branch only where it changes what reviewers should check. Preserve the facts a reviewer needs to evaluate the change. If a missing reason affects the review, ask the user or the change's author. If you can't ask, leave a visible question where the reason belongs and mention it when you hand over the draft. Never supply a reason the sources don't state. Keep a human-written note at the top of an existing description byte for byte.

## Choose the detail reviewers need

For a typo or version bump, describe the change and how to check it. For one bug, explain the symptom, cause and verification directly. For a larger change, follow the [description template](references/structure.md). Keep the summary, risks, rollout actions and observed result visible. Fold details for readers who want the reasoning or individual checks. For a large change, account for every changed area, in the description or a fold.

## When a visual helps

Skip a visual if it would only repeat the text, and draw only structure the change actually has. When the change is easier to see than to describe, choose a format from the table.

| Change | Picture |
|---|---|
| UI | Screenshots, Before and After, same scenario and state. Flag missing captures. |
| Refactor, architecture | Flowchart of the control flow, Before and After |
| Race, ordering, protocol | Sequence diagram; SVG lanes if timing matters |
| Lifecycle | State diagram, Before and After |
| Rule, access check | Flowchart with one path per case |
| Performance | Table of measured numbers, in % with the base |
| Config | Table: environment, before, after |

In a visual comparison the difference should be visible with the labels covered. If only a value changed, use a table. Mirror both sides so they come out the same size. Mermaid kit, SVG templates and screenshots: [visuals](references/visuals.md). Render and upload commands for GitLab and GitHub: [forges](references/forges.md). General diagram rules, apart from its choice of format: [drawing-technical-diagrams](../drawing-technical-diagrams/SKILL.md).

## Wording

Write for someone who knows the product but not this week's work. Name things by what they are ("the nightly cleanup job", not `sweep_v2`); introduce a new term once in plain words and keep that name, including in the title. Leave out file, function, and class names unless the reader acts on them, such as a setting, a command, or a log line to search. Link a file that matters with words, pinned to a commit.

- Title in the repository's commit style. If none is visible, an imperative sentence in sentence case.
- Bold at most one fact per section: the outcome, the key number, or the risk. Code formatting only for what the reader types or searches.
- Don't restate the diff. No `@` mentions, no names of managers or escalations. Add AI attribution only if the repository requires it.
- Every fold summary is `<b>Name</b>` plus the takeaway or a count, so a fully folded MR still reads as a list of findings. Drop empty sections. Don't fold two tests or fewer. Put blank lines around `<details>` and `---`.

For the prose pass, use [writing-naturally](../writing-naturally/SKILL.md). Keep the required order, fold labels and placeholders, and edit the prose inside them.

## Before uploading or posting

1. Before sharing text or images, confirm authorization for the action, audience and destination. Check both for secrets, customer data, real user names, internal URLs and local file paths. An upload may be accessible separately from a private MR. Keep draft images local and leave placeholders.
2. Check each claim against the diff, not only against the document that states it. Label each check by who ran it, in words that stay true after the author posts the text, and tick a box only for a result you saw. If evidence is absent, mark the status unknown.
3. Read the What and Why alone. Can a reviewer tell what changed and why?
4. Check any visuals against the described behavior locally. Use a forge preview only when sharing there is authorized.
