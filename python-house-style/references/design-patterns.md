# Python design patterns

Use these when they make a domain decision or dependency boundary easier to verify. A small script doesn't need a kernel, a plugin API, or a reconciler.

## State and failure unions

Give each state its own record when it has required data others don't. A shipped state should carry its tracking reference, not coexist with a `tracking: str | None` field that every caller has to recheck. Prefer immutable fields too: `frozen=True` doesn't make a nested list or dict immutable. A `NewType` distinguishes values statically; use a validating constructor where the value itself has constraints.

Expected failures belong in the return type. This example uses a Python 3.12 type alias. On Python 3.11, write `Reservation = Reserved | Unavailable` instead.

```python
from dataclasses import dataclass
from typing import assert_never


@dataclass(frozen=True, slots=True)
class Reserved:
    quantity: int


@dataclass(frozen=True, slots=True)
class Unavailable:
    remaining: int


type Reservation = Reserved | Unavailable


def describe(result: Reservation) -> str:
    match result:
        case Reserved(quantity):
            return f"reserved {quantity}"
        case Unavailable(remaining):
            return f"only {remaining} remaining"
        case _ as unreachable:
            assert_never(unreachable)
```

Add a variant when callers need a new branch, not merely for different wording. Preserve infrastructure exceptions at the shell rather than catching everything and recasting it as a domain rejection.

## Structural interfaces and feature boundaries

Define a `Protocol` alongside the package that provides the ordinary implementation. A plugin extension point is different: the core owns that contract, and plugins satisfy it. A callable Protocol can be implemented by a plain function. Inject the function as a parameter, with the ordinary implementation as a default when that keeps wiring simple.

When features need independent lifecycles, keep each feature in a deletable package. Cross-feature callers use that package's `public` module, not its internals. Enforce package direction and public interfaces with import-linter. Don't introduce a plugin system for a fixed set of functions with no independent consumers.

## Desired state and reconciliation

For a sync service, separate the desired-state decision from the reconciler. Compute the plan from an explicit snapshot; let the shell apply effects and read the actual state back. Derive status from authoritative state rather than maintaining a second flag. Test convergence, already-converged input, and interrupted application; don't assume every external effect can safely be retried.
