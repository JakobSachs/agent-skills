# Glossary

Keep project names recognizable. When the analysis depends on a distinction below, explain how the team's terms map to it. For example, a named service can be the module under discussion.

| Term | Meaning |
|---|---|
| Module | Anything with an interface and an implementation: a function, class, package, or slice across tiers. |
| Interface | Everything a caller must know to use the module: types, invariants, ordering, error modes, configuration, performance. More than the type signature. |
| Implementation | The code inside a module. |
| Depth | Behavior a caller or test can use per unit of interface it has to learn. A deep module has a lot behind a small interface; a shallow one has an interface nearly as complex as its implementation. |
| Seam | Where a module's interface lives: a place to change behavior without editing there (Michael Feathers). Where to put it is its own decision. |
| Port | An interface the domain core owns at a seam to the outside: driving ports for what calls in (HTTP, CLI, a queue consumer), driven ports for what the core calls out to (store, clock, other services). Hexagonal architecture's term. |
| Adapter | A concrete thing that satisfies an interface at a seam, such as a port. Names a role, not the size of the code. |
| Leverage | What callers get from depth: one implementation serves N call sites and M tests. |
| Locality | What maintainers get from depth: change, bugs, and checks concentrate in one place. |

## Principles

- Depth belongs to the interface. A deep module can be built from small swappable parts, as long as they aren't part of its interface. Internal seams stay private to the module and its own tests.
- The interface is the test surface. If a test regularly needs to reach past it, the module probably has the wrong shape.
- One adapter means a hypothetical seam; two adapters, such as production and test, make it real. Don't add a seam unless something varies across it.
- Dependencies point inward: the domain core defines its ports and never imports an adapter, framework, or driver. That keeps the core deep and testable without I/O.
- Don't measure depth as implementation lines per interface line; that rewards padding.
