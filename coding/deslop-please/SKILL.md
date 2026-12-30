---
name: deslop-please
description: "Run or interpret deslop-please architectural diagnostics. Compare dependency edges across revisions and check whether a warning reflects a real cost to callers. For AI-sounding prose, use writing-naturally."
---

# Reading deslop-please diagnostics

Use [deslop-please](https://github.com/deterministic-machines/deslop-please) to find dependencies worth questioning. Never give a worker a warning-count target.

If given a report, start there. Identify its version, scope and exclusions, and which conclusions need source access or a fresh scan. Scan only when in scope.

For a scan, confirm the project root and sources. Run `deslop-please --lang LANGUAGE --json` once per relevant language. Exit 1 with diagnostics means findings; exit 2 means failure. If the tool is missing, use an authorized setup or report the gap.

## Check scan coverage

Enable all rules for a new scan. Prioritize its output as follows.

| `--lang` | Look first at | Check against source |
|---|---|---|
| `rust` | `tangle`, `module-cycle`, `shallow-module` | Match Cargo target and features. Follow trait implementations and re-exports before judging the interface. |
| `typescript` (also JS) | `module-cycle`, `field-leak` | Resolve aliases and barrel exports. Separate type-only dependencies from runtime imports. |
| `python` | `module-cycle`, `time-in-test` | Check import roots, `__init__.py` re-exports and dynamic dispatch. |

`--help` lists other languages. Before trusting an empty report, verify that the scan included a known dependency, using `--write-ir` if needed, or report coverage as unknown.

## Compare the design

To claim a change, scan both revisions with the same binary, scope, flags and exclusions. Keep the raw reports. Compare participants and dependency edges within each finding: a two-module cycle growing to three still counts as one cycle.

- **Cycles and tangles:** trace the edge that closes the loop. Is it a shared constant or two components making the same decision?
- **Field leaks and shallow modules:** group callers by what they need to know. Would changing the representation force them to change? A getter can leave that dependency intact.
- **Long files and wide directories:** use these only to navigate. Splitting a file proves nothing about ownership.
- **Time in tests:** a deadline may bound a wait, but a sleep isn't evidence that work finished. Find the event the test can observe.

Group related warnings by cause, most consequential first. For each group in scope, explain the cost to callers and how to verify a fix, or why the design is worth keeping. If a warning vanished, trace the old caller before crediting the fix. Don't change allowlists or suppress rules to improve the comparison.
