# More before-and-after examples

Use the cases that fit the draft. The examples show what to change and what to leave alone.

## Claims and evidence

| Don't | Do |
|---|---|
| “The timeout underscores our commitment to reliability.” | Say what it does: “The worker gives up after 30 seconds.” |
| “Experts agree that the migration is safe.” | Flag the missing source. If the draft only reports a test, say what it covered: “The migration passed on a copy of the staging database.” |
| “The change could potentially reduce lock contention.” | Keep the uncertainty without repeating it: “The change may reduce lock contention.” |
| “The import works.” when the draft says only the parser tests passed. | “The parser tests passed. I haven't run the full import.” |

## Rhythm and emphasis

| Don't | Do |
|---|---|
| “The parser skips blank lines. That distinction matters.” | End after the first sentence unless there's a consequence the reader needs. If blank lines were counted as records before, say so. |
| “Fast. Reliable. Built for real work.” | Describe a benefit the draft can support: “Interrupted uploads resume from the last saved chunk.” |
| “We store the checksum. To be clear, we don't store the whole file.” when the reader never asked about file retention. | Drop the aside if it's irrelevant. If retention is the question, keep both facts: “We store the checksum, not the file.” |

## Reader and context

| Don't | Do |
|---|---|
| “Phase 2 is green. The probe passed.” in a handover to someone who hasn't followed the work. | Use the names and results that reader needs: “The import test passed on staging with a 10,000-row file.” |
| “The write is repeat-safe.” when the reader uses “idempotent” and the term is precise here. | “The write is idempotent.” For a reader who doesn't know the term, explain the guarantee: “Submitting the same request twice won't create a second record.” |
| “The result has not yet been determined.” in an informal reply the author wrote as “Dunno yet. The CI job's still running.” | Keep the author's line. It sounds like them and says why they don't know. |
| “Check that it works before shipping.” in a skill whose draft names the actual check. | Keep the condition and check: “After a UI change, run `npm run capture:chat` and inspect the desktop and mobile captures.” |

The rewrites assume their concrete details are already in the draft or its context. If a number, result, or guarantee is missing, don't supply one from the example.
