---
name: deslop-please
description: "Run or interpret deslop-please architectural diagnostics. Compare dependency edges across revisions and check whether a warning reflects a real cost to callers. For AI-sounding prose, use writing-naturally."
---

# Reading deslop-please diagnostics

Use [deslop-please](https://github.com/deterministic-machines/deslop-please) to find dependencies worth questioning. Never give a worker a warning-count target.

If given a report to interpret, start there. Identify the version, scope and exclusions it records. State which conclusions need source access or a fresh scan. Only run a scan when in scope.

For a scan, confirm the project root and sources. Run `deslop-please --lang LANGUAGE --json` once per relevant language, replacing `LANGUAGE` with its selector. Exit 1 with diagnostics means findings. Exit 2 means the scan failed. If the tool is missing, use an authorized setup or report the gap.

## Check scan coverage

For a new scan, enable all rules. Use these priorities to read the output.

| `--lang` | Look first at | Check against source |
|---|---|---|
| `rust` | `tangle`, `module-cycle`, `shallow-module` | Match Cargo target and features. Follow trait implementations and re-exports before judging the interface. |
| `typescript` (also JS) | `module-cycle`, `field-leak` | Resolve aliases and barrel exports. Separate type-only dependencies from runtime imports. |
| `python` | `module-cycle`, `time-in-test` | Check import roots, `__init__.py` re-exports and dynamic dispatch. |

Check `--help` for other supported languages. Before trusting an empty report, verify that the scan included a known dependency, using `--write-ir` if needed. Otherwise report coverage as unknown.

## Compare the design

One scan describes the current design. To claim a change, scan both revisions with the same binary, scope, flags and exclusions. Keep the raw reports. Compare participants and dependency edges within each finding. A two-module cycle growing to three still counts as one cycle.

- **Cycles and tangles:** trace the edge that closes the loop. Is it a shared constant or two components making the same decision?
- **Field leaks and shallow modules:** group callers by what they need to know. Would changing the representation force those callers to change? A getter can leave that dependency intact.
- **Long files and wide directories:** use these to navigate. Splitting a file proves nothing about ownership.
- **Time in tests:** distinguish a deadline bounding a wait from a sleep used as evidence that work finished. Find the event the test can actually observe.

Group related warnings by cause. For each group in scope, explain the cost to callers and how to verify a fix, or why the design is worth keeping. Lead with the most consequential finding. If a warning vanished, trace the old caller before crediting the fix. Don't change allowlists or suppress rules to improve the comparison.
