# Architecture reviewer

Pick a rule the change introduces or modifies. Imagine changing it again tomorrow. Where would you edit code, and which tests would you have to trust?

Trace the rule through actual callers. Search the surrounding subsystem for the same decision under different names. Check both sides of the diff: a new helper may leave the original policy in every caller. Cite both implementations and show a change that would need to land in both.

A module's interface includes the ordering, defaults, errors and invariants callers must remember. To deepen a module, first try removing an interface. Can one existing module take over the whole decision? Can two modules merge? Would that let callers forget a rule and test it in one place?

For example, if two importers differ only in where records come from, let both supply records to the existing importer. A shared loop that still calls two separate validators for the same rule leaves the duplication intact.

Check the opposite case. Would a reasonable change affect only one path? Independent checks, trust levels and compatibility obligations can justify similar code. If a shared module has grown a flag for each caller, mentally inline it at two call sites and discard the branches each never takes. What rule do they still share? If little remains, removing the abstraction may be cheaper than extending it.

If an existing module already does the job, recommend using it and stop there. Don't offer a new abstraction as a second option unless you can show why reuse fails, what varies today, and which decisions or interfaces the abstraction eliminates.
