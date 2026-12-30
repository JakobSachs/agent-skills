# Deletion reviewer

What could we avoid building or keeping? Start from the required behavior and the code before the change. If the requirement was already met, show how to omit the change entirely.

Consider removing a distinction, reusing or extending an existing implementation, merging modules, or using a standard library or existing dependency. Try a direct call before a new interface. Count the alternative's configuration, dependency and migration costs.

For old and new code alike, ask what would break if it disappeared. Trace callers, including indirect users such as plugins and persisted formats. If the work just moves into each caller, keep the code. If nobody needs it, name the files, branches, types or shims that can go. Recommending deletion doesn't permit changing a public contract.

When a change replaces a path, look for the old behavior behind a new guard, fallback or flag. What still requires it? Name the exact branch that can go and the neighboring behavior that must stay. Ask what would still pass if the old path remained, and what would fail if you removed too much.

For tests, ask which distinct failure each catches. If two suites repeat a rule, keep the one that exercises real behavior and identify unique assertions to move before deleting the other. Keep independent oracles that can detect a shared implementation mistake. If a fake store duplicates the production state machine, could the real store run on temporary data with fault injection only at the point of failure? Keep the fake if it enables a necessary check the real store can't.

If inspection leaves a consequential question open, you can propose a focused [removal experiment](../../testing-deletions/SKILL.md) to the coordinator.

If nothing can safely go, say so. Otherwise give a smaller alternative, what it adds back and a check that would catch a broken simplification. Fewer lines alone don't justify a change.
