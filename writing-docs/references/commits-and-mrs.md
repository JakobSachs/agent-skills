# Commits and merge requests

## Commits

Follow the repository convention. If none exists, use a concise conventional-commit subject: `<type>(<scope>): <description>`. Use a body only when it adds decision-relevant context. Do not include group mentions.

## Merge requests

Write for a reviewer who knows the architecture but has not read the diff. Keep the title in the repository's commit style. In the description, cover as applicable:

1. Goal and motivation, linking the issue when known. Do not invent a rationale.
2. Behavioral or structural change and important design decisions or uncertainty.
3. API impact, test evidence, and screenshots for visible changes.
4. Review outcome and deployment or migration steps when relevant.

Before posting, check for accidental group mentions, secrets, customer data, and internal URLs. Follow the audience's disclosure requirements and the user's posting permissions.

For a bug fix, state the user-visible symptom, cause, changed behavior, and regression-test result. Do not narrate every file or repeat the diff. Preserve existing human-written text when editing a description. Add AI attribution only if the repository requires it.
