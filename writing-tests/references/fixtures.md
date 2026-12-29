# Fixtures and boundaries

When behavior crosses an owned boundary, exercise a real producer and consumer where practical, and check at least one result against an independent expectation. Recorded producer output is useful when the producer cannot run. A schema alone does not establish what production emits.

Use a temporary database when the test is about persistence or constraints. Use a fake when the test needs a failure on demand, such as a timeout after the first write.

For mirrored implementations, run the same representative corpus through both and compare each against an independent expected result. Record accepted differences explicitly; avoid growing a second validator when the source can expose a validation endpoint.

Keep tests isolated with fresh data and unique names. Clean up created resources or use temporary storage.
