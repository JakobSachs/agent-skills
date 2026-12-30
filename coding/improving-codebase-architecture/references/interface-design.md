# Interface design

Design the interface more than once; a second design often reveals the trade-off (Ousterhout, "Design It Twice").

1. Tell the user the constraints any interface must meet, the dependency categories from [deepening](deepening.md), and a rough code sketch that makes the constraints concrete. The sketch isn't a proposal.
2. Sketch genuinely different designs against the same caller, failure and project constraints. Work directly or, when permitted, give separate workers one priority each:
   - Smallest interface: one to three entry points, maximum leverage each.
   - Most flexible: many use cases and extension points.
   - Common caller first: the default case is trivial.
   - Ports and adapters for every dependency that crosses a seam, if any do.
3. Each design states its interface (types, invariants, ordering, error modes), a caller example, what it hides behind the seam, its adapters, and where leverage is high or thin.
4. Present the designs one at a time, then compare depth, locality, and seam placement. Recommend one, or a hybrid if parts combine well.
