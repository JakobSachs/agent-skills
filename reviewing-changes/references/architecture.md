# Architecture reviewer

First [check conformance](../../checking-architecture/SKILL.md) against applicable decisions. Report any violation separately from opportunities to simplify.

Reuse the caller and future change from that check. If no recorded rule applies, pick a rule the change introduces or modifies. Imagine changing it again tomorrow. Where would you edit code, and which tests would you have to trust?

Trace the rule through actual callers. Search the surrounding subsystem for the same decision under different names. A new helper may leave the original policy in every caller. If you find duplication, cite both implementations and show a change that would need to land in both.

A module's interface includes the ordering, defaults, errors and invariants callers must remember. Look for a rule callers could stop managing if an existing module took responsibility for it. Recommend merging modules or removing an interface only when you can name the decision that would move and what callers could forget.

For example, if two importers differ only in where records come from, let both supply records to the existing importer. A shared loop that still calls two separate validators for the same rule leaves the duplication intact.

Check the opposite case. Would a reasonable change affect only one path? Independent checks, trust levels and compatibility obligations can justify similar code. If a shared module has grown a flag for each caller, mentally inline it at two call sites and discard the branches each never takes. What rule do they still share? If little remains, removing the abstraction may be cheaper than extending it.

If an existing module already owns the rule, start there. A new abstraction needs a present-day reason why that module can't own it.
