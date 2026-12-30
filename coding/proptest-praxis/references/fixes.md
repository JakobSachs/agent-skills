# Fixing what the campaign finds

When branch operations are authorized, keep the models, generators and investigative tests on a discovery branch, where correctness matters more than polish. For each confirmed bug:

1. Put the fix on a fresh branch from the requested revision, small enough to understand without the discovery suite, with a deterministic regression test that fails before the fix.
2. Run it alongside the discovery property, related generators and required project checks.
3. Merge the fix into the discovery branch locally and keep searching past it.
