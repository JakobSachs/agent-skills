---
name: developing-features
description: "Choose how to handle a code change that needs planning, coordination, or a release decision. A clear local edit does not need this workflow."
---

# Developing features

Work to the requested outcome and delivery boundary. Ask only when scope, permission, or a consequential choice is unresolved. Use an isolated checkout when it protects existing work or the project requires one.

## Choose the lightest path

- Clear, local change: inspect the relevant code and tests, make the smallest complete change, then run focused verification.
- Unresolved consequential choice or durable contract: investigate first; write a design only when alternatives materially affect behavior, interfaces, migration, or operations. Get direction where the choice belongs to the user.
- Unknown failure: use [investigating](../investigating/SKILL.md) before changing code.

## Implement and verify

Fix gaps caused by the change; leave unrelated fixes out. Run the check that exercises the changed behavior. Push, open a PR, merge, or deploy only if authorized by the request or standing agreement.
