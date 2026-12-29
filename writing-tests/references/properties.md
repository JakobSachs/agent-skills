# Property tests

Use a property when many inputs should obey the same rule. Prefer a strong, independently checkable claim: roundtrip, idempotence, invariant, differential comparison against a reference, or model agreement. Do not compute expected results with a copy of the implementation under test.

Constrain generators instead of filtering heavily. Bound sizes, use production-shaped values and include explicit examples for known edge cases. Keep strategies reusable by domain. Count how often cases reach the assertion. A low count can hide weak coverage.

Use a focused test when no useful general property fits, such as a legacy example, structural synchronization, UI layout, or one integration route. State the reason in the test name or nearby explanation. Keep local runs fast; don't raise deadlines to hide slow behavior. For a campaign that hunts bugs with models and operation sequences across a codebase, see [proptest-praxis](../../proptest-praxis/SKILL.md).
