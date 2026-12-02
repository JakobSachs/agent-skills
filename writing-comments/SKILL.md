---
name: writing-comments
description: "Use when adding or editing code comments or docstrings, or reviewing comments in changed code."
---

# Writing comments

Add a comment only when it preserves understanding the code cannot express: intent, a non-obvious invariant, an assumption, a contract, or failure behavior. Explain why, not syntax. Keep it near the subject, use codebase terms, and state durable facts rather than history. Avoid duplicating a fact already explained at its implementation.

Match length to importance. Omit comments on obvious code; document central abstractions and costly failure cases where a concise explanation helps. Section comments are for real phases, not decoration.

When changing code, check whether nearby comments still describe it accurately. Leave unrelated comments alone. Follow project and user rules on adding comments.

Examples: [references/examples.md](references/examples.md).
