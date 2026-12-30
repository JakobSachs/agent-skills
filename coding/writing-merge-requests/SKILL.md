---
name: writing-merge-requests
description: "Draft or revise a merge request or pull request title and description: behavior change, evidence, and completed checks versus remaining work. To review the change itself, use reviewing-changes. For commit messages, use writing-documentation."
---

# Writing merge requests

For a title alone, check the change and return just a title in the repository's style.

Write a description as a ramp: each section is harder than the last, and a reader who stops anywhere still has a correct picture. Lead with what changes for the product's users; implementation detail and evidence come later. Keep the same order in every MR. Apply these rules inside the sections of the repository template, if there is one.

First read the diff, commits, ticket and any earlier description.

- Describe the net change against the merge target. Mention history from inside the branch only where it changes what reviewers should check.
- Check commit messages, design notes and earlier descriptions against the diff; they are only claims.
- Preserve the facts a reviewer needs to evaluate the change.
- Never supply a reason the sources don't state. If a missing one affects the review, ask the user or the change's author. If you can't ask, leave a visible question in its place and mention it at handover.
- Keep a human-written note at the top of an existing description byte for byte.

## Choose the detail reviewers need

- **Typo or version bump:** the change and how to check it.
- **One bug:** symptom, cause and verification.
- **Larger change, or any description with folds:** the [description template](references/structure.md). Open it for the section order, what must stay visible and what to fold.

## When a visual helps

Draw only structure the change actually has, and only when it is easier to see than to describe. Skip a visual that repeats the text.

When a change is easier to see than to describe, open [Visuals](references/visuals.md) to pick the picture before drafting one.

- [Visuals](references/visuals.md): which picture fits which change, Mermaid kit, SVG templates, screenshots.
- [Forges](references/forges.md): GitLab and GitHub render and upload commands.
- `drawing-technical-diagrams` skill: general diagram rules, except its choice of format.

## Wording

Write for someone who knows the product but not this week's work.

- Name things by what they are ("the nightly cleanup job", not `sweep_v2`). Introduce a new term once in plain words and keep it, including in the title.
- Leave out file, function and class names unless the reader acts on them, such as a setting, command or log line to search. Link a file that matters with words, pinned to a commit.
- Title in the repository's commit style or, if none is visible, an imperative sentence in sentence case.
- Bold at most one fact per section: the outcome, key number or risk. Code formatting only for what the reader types or searches.
- Don't restate the diff. No `@` mentions, no names of managers or escalations. AI attribution only if the repository requires it.

For the prose pass, use the `writing-naturally` skill, but keep the required order, fold labels and placeholders, and edit only the prose inside them.

## Before uploading or posting

1. Before sharing text or images, confirm authorization for the action, audience and destination. Check both for secrets, customer data, real user names, internal URLs and local file paths. An upload may be accessible separately from a private MR. Keep draft images local and leave placeholders.
2. Check each claim against the diff, not only the document that states it. Label each check by who ran it, in words that stay true after the author posts the text. Tick a box only for a result you saw. Without evidence, mark the status unknown.
3. Read the What and Why alone. Can a reviewer tell what changed and why?
4. Check visuals against the described behavior locally. Use a forge preview only when sharing there is authorized.
