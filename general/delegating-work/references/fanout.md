# Fan-out procedure

Finish the unit list and allocation before dispatching. Each worker sees only its own brief, not your conversation or the other workers.

## Choose the unit

A unit is the smallest thing the task can examine on its own: a test, file, directory or range of lines. Match it to the depth of the check: whole files for a quick question across hundreds of files, tests or sections for a close reading of a few large ones. Coarser units put more into each worker's context.

List the units yourself with the host's file, symbol or outline tools. Give each a stable number, an exact locator such as `path:start-end` and its size in lines.

## Allocate

For `n` workers, cut the set into `n` slices balanced by size, not unit count.

- **One slice per worker.** Each unit is read once. Use this when each unit answers the question on its own, such as whether every file carries a licence header.
- **Overlapping slices.** Give each worker `r` consecutive slices, wrapping from the last back to the first, so exactly `r` workers read each unit. Reading cost also grows `r` times. Use this when findings sit between neighbors, such as two adjacent tests that rely on one fixture in conflicting ways. `r = 2` is usual. Raise it for an adversarial pass, but keep it below `n` so workers' slices differ.

With 12 files, 3 workers and `r = 2`, each slice holds 4 files. Worker 1 takes files 1–8, worker 2 takes files 5–12, and worker 3 takes files 9–12 and 1–4.

For a large or intricate allocation, use a throwaway script that takes the unit list, `n` and `r`.

## Brief the workers

Write one allocation document with:

- the question and the standard: what to look for in each unit and what counts as a finding
- the unit table: number, locator and size
- one entry per worker, naming its units

Put it where every worker can read it, or include each worker's entry in its brief. Add the rest of a normal [brief](../SKILL.md#give-the-worker-a-bounded-outcome), such as the revision, workspace, authority and return format. Tell each worker to:

- take only its own entry, reading shared setup as needed but reporting only on its own units
- give every unit in its entry a line saying what it checked, even when it found nothing
- write its findings to the path you name for it, if it can write files, and return that path with the findings
- say when its slice is too large to examine properly, and report what it did cover

A fan-out usually only reads. If workers must edit, give each an isolated copy and disjoint files. Use one kind of worker for the whole batch: a lighter model for a mechanical check, a stronger one for judgment. If the host can dispatch a batch from one prompt with a per-worker number, combine that with the shared document. Otherwise send each worker the shared brief and its own entry.

## Merge and check coverage

1. Keep one copy of each finding, keyed by its unit.
2. When two readers disagree about a unit, look at it yourself instead of dropping one report.
3. Add up the units that have a line saying what was checked. They must make up the whole set. Follow up on anything missing.
4. Spot-check at least one unit reported clean before trusting the rest.
5. Check consequential findings against the artifact, as for any [worker result](../SKILL.md#accept-the-result).

With more than about six workers, consider having one more worker merge the findings files. Its report must carry the deduplicated findings themselves, not only a summary. Run the coverage check yourself.

## Run a second round where needed

When a worker couldn't examine its slice properly, such as one test that generates hundreds of cases, or a finding deserves a closer pass, treat that unit as a new set: subdivide, allocate, brief and merge again, with its own allocation document and findings. If a unit still can't be examined properly after one subdivision, report it as uncovered instead of splitting again.
