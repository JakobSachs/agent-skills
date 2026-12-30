# When a property fails

- Within the remaining scope and budget, reproduce the failure and find the first divergence.
- Name the concrete violation: stale data, a lost or duplicated value, a wrong dependency, inconsistent equality, a panic. A data-structure violation is enough without an end-to-end reproduction.
- When further investigation is in scope, vary values, topology, sharing, ordering and prior reads one at a time to isolate the trigger. Check adjacent operations and similar code for the same mechanism. Encode the failure family in a generator only if edits are authorized; if read-only, give the example and proposed generator in the reply.
- Group findings by root cause, not by trace or panic site; that decides how many fixes to file. Reduce each to a readable example with an explicit expected result, since a seed can stop reproducing after the generator changes.
