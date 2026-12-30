# Python design patterns

Use these when they make a domain decision or dependency boundary easier to verify. A small script doesn't need a kernel, plugin API or reconciler.

## State and failure unions

Give a state its own record when it requires data others don't: a shipped state carries its tracking reference, not a `tracking: str | None` field every caller must recheck. Prefer immutable fields; `frozen=True` doesn't freeze a nested list or dict. `NewType` is only a static distinction, so use a validating constructor where the value itself has constraints.

Expected failures belong in the return type:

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

Add a variant when callers need a new branch, not for different wording. Let infrastructure exceptions through at the shell; don't catch everything and recast it as a domain rejection.

## Structural interfaces and feature boundaries

Define a `Protocol` alongside the package with the ordinary implementation, except at a plugin extension point, where the core owns the contract. A plain function can implement a callable Protocol: inject it as a parameter, defaulting to the ordinary implementation when that keeps wiring simple.

Keep features that need independent lifecycles in deletable packages. Cross-feature callers use a package's `public` module, not its internals; enforce this and package direction with import-linter. A fixed set of functions with no independent consumers doesn't need a plugin system.

## Desired state and reconciliation

In a sync service, compute the plan from an explicit snapshot, separately from the reconciler. The shell applies effects and reads the actual state back; derive status from that authoritative state, not a second flag. Test convergence, already-converged input and interrupted application. Don't assume every external effect is safe to retry.
