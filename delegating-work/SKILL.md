---
name: delegating-work
description: "Brief another agent, fan one task out across many files, tests or directories, or verify a worker's result. Separate independent work, anticipate shortcuts and check consequential claims against the actual artifact."
---

# Delegating work

For a brief alone, return the brief and stop. Before assigning implementation, ask **what's the easiest way to pass my checks while missing the user's goal?** Use that answer to decide what evidence to request and what to verify yourself.

## Decide what can progress independently

Do the work yourself when it's within your assignment and delegating is unavailable or would cost more than it saves. For an unavailable required independent review, return a populated [review brief](../reviewing-changes/references/brief.md) and leave the verdict pending.

Delegate when permitted and a separate perspective, specialized capability or parallel work would help. As coordinator, bring reserved choices to the user or to whoever assigned your work, settle shared contracts within the authority given and check each worker's result yourself.

Give one worker a decision and its callers. If two workers would need to invent the same interface, settle it first or keep that change together. For concurrent edits use isolated workspaces or disjoint files, including generated outputs. Sequence overlapping writes.

## Fan out one task

Fan out when the same instructions apply to many units, such as every test, file or directory, and no unit depends on another's result. Give one shared brief to several workers, each with its own slice. Use separate briefs when the tasks differ, and phases when later work depends on earlier results. Keep to one worker when one can examine the whole set carefully.

List the units yourself before dispatching, with a stable number, locator and size for each. Balance the slices by size rather than count. For detail work, overlap the slices so each unit gets two readers, because findings often sit between neighbors. Ask each worker to report on every unit in its slice and to say when its slice was too large to examine properly. Merge the reports by unit, look yourself where readers disagree and confirm that the covered units add up to the whole set before claiming coverage. For allocation, briefs, merging and second rounds, follow the [fan-out procedure](references/fanout.md).

## Give the worker a bounded outcome

Supply the original goal, starting revision, workspace, applicable decisions, authority, exclusions and a way to observe success. Include the relevant skill or plan section and confirm that the worker can reach the inputs. For replacements name what should disappear and what must survive. For [independent review](../reviewing-changes/references/brief.md), give the requirement without coaching the verdict.

> Implement the CSV adapter, starting from `csv-import` at `a13ef20` in your own worktree. You may edit the adapter and its tests, not the service. ADR-17 gives the import service ownership of atomicity. Show which production call passes a whole batch. Seed an unrelated record, fail write 8 and verify that a fresh connection sees exactly the original data. Leave JSON untouched. Return the diff, checks and any conflict with the service contract.

Write a brief to a file when it's long, shared by several workers or likely to be reused, in a location you're authorized to write to. Don't edit it after dispatch. Write a new version instead, so you know exactly what each worker was told and can give a replacement the same brief. Ask for a long report the same way: name a path, and have the worker write the full report there and return the path with its status and main findings. A worker that can't write files returns the full report in its reply. Read the whole report before relying on its details, and keep secrets out of both files.

Tell the worker to work through routine setbacks. If a requirement conflicts with a test, ask for the smallest example showing both expectations. A demonstrated contradiction is a useful result, not a completed fix.

Keep inputs under review fixed. Continue unrelated work. If a discovery changes another assignment, update it before the worker relies on a stale assumption. Resume a worker for continuity or use a fresh reviewer for an independent challenge.

## Accept the result

Inspect the actual diff, including new files, tests and build settings. A job marked complete may have stopped after investigation. If a worker stopped or timed out, check the workspace for partial edits before reassigning or redoing the task. Check for skipped cases, widened limits, special cases for fixtures and fallbacks that hide the old path. If a test changed, find where its original guarantee survives. Run the decisive check on the version you're accepting. Confirm the intended cases actually ran, and derive the expected result from the requirement or a known-good example.

- **Bug fix.** Confirm the intended failure on the old version and its correction on the new one.
- **Refactor.** Compare behavior on the same inputs, then trace which code owns the decision. Passing both versions is expected.
- **Investigation.** Follow a claim back to the source or rerun the distinguishing probe. Check that a real caller can reach the proposed path.

For example, a worker reports that two vendor API clients now share one HTTP adapter in the host, which allows only granted destinations. One successful search doesn't prove it. Run both real clients against test peers. Change the granted destinations without changing host code and check that ungranted destinations stay denied. Hardcoding both vendors in the host could pass both happy paths, so inspect that each client still owns its vendor-specific requests.

For consequential changes, keep a baseline outside the worker’s edits. If the worker's result could be tailored to the examples, choose a fresh case within scope. Recheck the assembled revision. For a demonstrated violation, return the counterexample and broken guarantee. For missing evidence, identify the unresolved claim and the check needed. Don't send the same task back with more pressure and no new lead.
