# Architecture reviewer

First [check conformance](../../checking-architecture/SKILL.md) against applicable decisions. Report violations separately from opportunities to simplify.

Reuse the caller and future change from that check. If no recorded rule applies, pick one the change introduces or modifies and imagine changing it again tomorrow. Where would you edit code, and which tests would you have to trust?

Trace the rule through actual callers and search the surrounding subsystem for the same decision under other names. A new helper may leave the old policy in every caller. For duplication, cite both implementations and a change that would need to land in both.

An interface includes the ordering, defaults, errors and invariants callers must remember. Look for a rule an existing module could take over from callers. Recommend merging modules or removing an interface only when you can name the decision that would move and what callers could forget.

For example, if two importers differ only in record source, let both feed the existing importer. A shared loop that still calls two validators for one rule keeps the duplication.

Check the opposite case: would a reasonable change affect only one path? Independent checks, trust levels and compatibility obligations can justify similar code. If a shared module has a flag per caller, mentally inline it at two call sites and discard the branches each never takes. If little shared rule remains, removing the abstraction may be cheaper than extending it.

If an existing module owns the rule, start there. A new abstraction needs a present-day reason that module can't own it.
