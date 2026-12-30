# Python tests

- Start with Hypothesis for invariants, round trips and operation sequences. Use named examples for specific behavior and regressions, real database engines for database semantics, and hand-written fakes and builders for controlled failures and inputs.
- Compare whole values. Name tests for the behavior they protect. For fixtures, oracles and flaky checks, see the `writing-tests` skill.
