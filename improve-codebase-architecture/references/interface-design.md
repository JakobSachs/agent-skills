# Interface design

Design the interface more than once; the first idea is rarely the best (Ousterhout, "Design It Twice").

1. Tell the user the constraints any interface must meet, the dependency categories from [deepening](deepening.md), and a rough code sketch that makes the constraints concrete. The sketch isn't a proposal.
2. Get three or four different designs, from parallel subagents if the harness has them and the user agrees to the cost, otherwise one after another. Give each a technical brief with the files, the coupling, and the glossary and domain terms, plus one constraint:
   - Smallest interface: one to three entry points, maximum leverage each.
   - Most flexible: many use cases and extension points.
   - Common caller first: the default case is trivial.
   - Ports and adapters for every dependency that crosses a seam, if any do.
3. Each design states its interface (types, invariants, ordering, error modes), a caller example, what it hides behind the seam, its adapters, and where leverage is high or thin.
4. Present the designs one at a time, then compare them by depth, locality, and seam placement. Recommend one, or a hybrid if parts combine well.
