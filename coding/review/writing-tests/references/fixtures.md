# Fixtures and boundaries

When behavior crosses an owned boundary, exercise a real producer and consumer where practical, checking at least one result against an independent expectation. If the producer can't run, use recorded output. A schema alone doesn't show what production emits.

Use a temporary database for persistence or constraints, and a fake for failures on demand, such as a timeout after the first write.

For mirrored implementations, run one representative corpus through both and compare each with an independent expected result. Record accepted differences. Avoid growing a second validator when the source can expose a validation endpoint.

Keep tests isolated with fresh data and unique names. Clean up created resources or use temporary storage.
