# Scanning

For a scan, confirm the project root and sources. Run `deslop-please --lang LANGUAGE --json` once per relevant language. Exit 1 with diagnostics means findings; exit 2 means failure. If the tool is missing, use an authorized setup or report the gap.

## Check scan coverage

Enable all rules for a new scan. Prioritize its output as follows.

| `--lang` | Look first at | Check against source |
|---|---|---|
| `rust` | `tangle`, `module-cycle`, `shallow-module` | Match Cargo target and features. Follow trait implementations and re-exports before judging the interface. |
| `typescript` (also JS) | `module-cycle`, `field-leak` | Resolve aliases and barrel exports. Separate type-only dependencies from runtime imports. |
| `python` | `module-cycle`, `time-in-test` | Check import roots, `__init__.py` re-exports and dynamic dispatch. |

`--help` lists other languages. Use `--write-ir` if needed to verify that the scan included a known dependency.
