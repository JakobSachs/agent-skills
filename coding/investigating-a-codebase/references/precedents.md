# Precedents for a design

- **Existing precedent.** Check that it serves the same contract as the new work, then show what to reuse and why. Name one tempting example to avoid if it conflicts with an accepted decision.
- **No precedent.** Hand the smallest real caller and failure case that could set one to [designing-module-interfaces](../../designing-module-interfaces/SKILL.md) for a sketch. Flag this first slice for verification before anyone repeats it.

**Example.** An old CLI computes cancellation fees locally, but ADR-12 gives Billing ownership. Trace the current web caller through Billing. Check the CLI against a changed policy, so copying today's formula would fail. The CLI is a migration risk, not a precedent.
