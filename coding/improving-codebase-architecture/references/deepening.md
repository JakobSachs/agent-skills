# Deepening

A dependency's category decides how the deepened module is tested across its seam.

| Category | Example | How to deepen and test |
|---|---|---|
| In-process | Pure computation, in-memory state | Merge the modules and test through the new interface. No adapter. |
| Local stand-in | Postgres with a test container or PGLite, an in-memory filesystem | Deepen if the stand-in exists and run it in the tests. The seam stays internal. |
| Remote, owned | Your own services or internal APIs | Define a port at the seam. Production uses an HTTP, gRPC, or queue adapter; tests use an in-memory one. |
| External | Third-party services you don't control | Inject the service as a port; tests use a fake adapter. |

Replace tests, don't layer them. Map each old assertion on the absorbed shallow modules to coverage at the new interface, then delete the old tests. Keep adapter contract and integration tests, since an in-memory adapter can't catch a production adapter's failure, and focused tests on complex internals that still catch distinct failures. New tests assert outcomes through the interface, so they survive internal refactors. For test design, see [writing-tests](../../writing-tests/SKILL.md).
