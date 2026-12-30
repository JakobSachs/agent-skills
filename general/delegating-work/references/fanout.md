# Fan-out procedure

Use this when one set of instructions applies to many units and no worker needs another worker's result. Build the unit list and the allocation before dispatching anything. Each worker sees only its own brief, not your conversation or the other workers.

## Choose the unit

A unit is the smallest thing the task can examine on its own, such as a test, a file, a directory or a range of lines. Finer units give each worker a tighter task but take more allocating. Coarser units are quicker to allocate but put more into each worker's context. Match the unit to the depth of the check. A quick question per file can spread hundreds of files across workers, while a close reading of a few large files is better cut by test or section.

List the units yourself. Give each one a stable number, an exact locator such as `path:start-end` and its size in lines. Use whatever the host offers for listing files, finding symbols or outlining a file.

## Allocate

Let `n` be the number of workers. Balance the slices by size rather than count, so no worker gets three long units while another gets six short ones.

- **One slice per worker.** Cut the set into `n` slices of similar size, so each unit is read once. Use this when each unit answers the question on its own, such as whether every file carries a licence header.
- **Overlapping slices.** Cut `n` slices the same way, then give each worker `r` consecutive slices, wrapping from the last slice back to the first. Each unit is then read by exactly `r` workers, at `r` times the reading. Use this for detail work, where findings sit between neighbors, such as two adjacent tests that rely on one fixture in conflicting ways. `r = 2` is usual. Raise it for an adversarial pass, and keep it below `n` so the workers' slices still differ.

With 12 files, 3 workers and `r = 2`, each slice holds 4 files. Worker 1 takes files 1–8, worker 2 takes files 5–12, and worker 3 takes files 9–12 and 1–4.

For a large or intricate allocation, a throwaway script that takes the unit list, `n` and `r` is cheaper and less error-prone than allocating by hand.

## Brief the workers

Write one allocation document with:

- the question and the standard: what to look for in each unit and what counts as a finding
- the unit table: number, locator and size
- one entry per worker, naming its units

Put it where every worker can read it, or include each worker's entry in its brief. Add the rest of a normal [brief](../SKILL.md#give-the-worker-a-bounded-outcome), such as the revision, workspace, authority and return format. Tell each worker to:

- take only its own entry, reading shared setup as needed but reporting only on its own units
- report on every unit in its entry, with a line saying what it checked even when it found nothing
- write its findings to its own file at the path you name for that worker, if it can write files, and return that path with the findings
- say when its slice is too large to examine properly, and report what it did cover

Put one report shape in the shared document, so the reports merge by unit number. Mark each report complete, partial or blocked. If each unit only needs a yes or no, the table is enough.

```markdown
Worker 2: partial
Not covered: unit 9, 4,000 generated lines, too large to examine properly

| Unit | Checked | Result |
|---|---|---|
| 7 `tests/cart.py:10-48` | setup, assertions, shared fixtures | finding 1 |
| 8 `tests/cart.py:50-71` | setup, assertions | no finding from reading; suite wouldn't start |

1. Unit 7, `tests/cart.py:31`: [what is wrong, the evidence and why it matters]
```

A fan-out usually only reads. If workers must edit, give each an isolated copy and disjoint files. Use one kind of worker for the whole batch: a lighter model for a mechanical check, a stronger one for judgment. If the host can dispatch a batch from one prompt with a per-worker number, combine that with the shared document. Otherwise send each worker the shared brief and its own entry.

## Merge and check coverage

Overlapping slices report some units more than once. Keep one copy of each finding, keyed by its unit. When two readers disagree about a unit, look at it yourself instead of dropping one report. Then add up the units with a line saying what was checked. They must make up the whole set, and anything missing gets a follow-up. Spot-check at least one unit reported clean before trusting the rest. Check consequential findings against the artifact, as for any [worker result](../SKILL.md#accept-the-result).

With more than about six workers, consider giving the merge to one more worker that reads the findings files. Its report must carry the deduplicated findings themselves, not only a summary of them. Run the coverage check yourself.

## Run a second round where needed

A unit can turn out far larger than its locator suggested, such as a folder that is really a subsystem or one test that generates hundreds of cases. When a worker reports that it couldn't examine its slice properly, or a finding deserves a closer pass, treat that unit as a new set. Subdivide it, allocate, brief and merge again, with its own allocation document and findings. If a unit still can't be examined properly after one subdivision, report it as uncovered instead of splitting again.
