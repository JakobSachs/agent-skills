# Property tests

Use a property when many inputs should obey one rule. Prefer a strong, independently checkable claim: roundtrip, idempotence, invariant, differential comparison against a reference, or model agreement. Don't compute expected results with a copy of the implementation.

- Constrain generators instead of filtering heavily. Bound sizes, use production-shaped values and add explicit known edge cases. Keep strategies reusable by domain.
- Count how often cases reach the assertion; a low count can hide weak coverage.
- Keep local runs fast. Don't raise deadlines to hide slow behavior.

Use a focused test when no useful property fits, such as a legacy example, structural synchronization, UI layout or one integration route, and state why in its name or nearby. For a bug-hunting campaign with models and operation sequences, see [proptest-praxis](../../proptest-praxis/SKILL.md).
