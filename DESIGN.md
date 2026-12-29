# What changes in this candidate

The central question is **what could look right and still fail the user?** The answer determines who needs to decide, what to investigate and how much review is useful. The original collection already asks this when delegating. This version applies it to the whole change.

## One request, three different amounts of work

Suppose a user asks for CSV import that leaves no partial writes. The project already imports JSON.

| What you find | What the agent should do |
|---|---|
| The existing service accepts whole batches and already rolls them back. | Trace the JSON caller, pass the CSV batch to that service and exercise the real adapter. Reuse the service's rollback evidence where it still applies. |
| The service commits rows individually. | Design the write boundary before copying the JSON path. Check which existing clients depend on partial success. Plan a safe transition if that contract must change. |
| The service promises atomicity, but the only test checks for an error message. | Check committed state after a failure during writing. If the harness hides the result, fix the observation or describe exactly what remains unproven. |

The [workflow](workflow/SKILL.md) gives the agent a way to tell these cases apart. The [acceptance questions](planning-changes/references/acceptance.md) carry the same example from design through review.

## Where each instruction lives

| Responsibility | Home | Reason |
|---|---|---|
| Scope, authority, user decisions | Host settings, optional [session guidance](session.md) and the [decision rule](designing-module-interfaces/references/decisions.md) that skills link to | Authority matters even when the agent loads no skill, and one rule says when to ask the user. |
| Choosing how far to go | [Workflow](workflow/SKILL.md) | One place decides whether to investigate, plan, delegate or check directly. |
| Engineering judgment | Individual skills | A person asking for a diagnosis or a review gets that result directly. |
| Independent challenge | [Review brief](reviewing-changes/references/brief.md) and focused references | A reviewer gets a bounded question. The host can restrict tools and validate the answer. |
| Continuity | [Handoff](workflow/references/handoff.md) | Another session needs the revision, unresolved evidence and next action. |

## Where I changed the defaults

- **Review.** The original required an independent design-conformance review, a plan reviewer, a reviewer for each intermediate phase, all three specialist reviewers for a substantial change and a final coverage audit. None of these gates is mandatory now. Correctness, architecture and deletion remain useful perspectives, and one reviewer may cover several. Ask for independent scrutiny when a consequential error could escape the author. A user or project requirement still binds. The trade-off is that an agent can underestimate risk. Test that with the one-line permission case and the held-out checks in [CASES.md](CASES.md).
- **Repairs.** Each new attempt should rest on a changed explanation, not just a new error message. Stop after two failed repairs, or sooner when no safe check can tell the remaining explanations apart, and bring the user the example, the attempts and a recommendation. Set any tool budget in the host or project.
- **Planning.** Share one standard for what a plan has to prove. Plans no longer default to `docs/implementation-plans/` with one `phase_##.md` per phase and a `test-requirements.md`. They follow the project's format, or use sections in the reply when file output isn't authorized. A large migration still merits phases, but a small change can fit in a sentence. Missing test support deserves an explicit decision about scope before promising coverage.
- **Writing.** Establish why each point belongs before polishing the sentence. Several MR rules changed. Missing UI captures are flagged instead of always required. The Why includes a measurement only when the sources support one. Verify may report CI or author results, with their source. Visuals are checked locally, with a forge preview only when sharing there is authorized. Screenshots may show hover, loading or error states when those demonstrate the fix. A request for a title alone returns just a title. Large changes flag a useful split instead of asking first. The examples were revised to match.
- **Portability.** Keep host-specific mechanics, model choices and permission enforcement outside portable skills. [checking-external-claims](checking-external-claims/SKILL.md) matches primary sources to the relevant version and resolves conflicting ones, without a minimum number of citations.
- **Narrower defaults.** `improving-codebase-architecture` answers in the requested format and writes its offline HTML report only when several diagrams help and file output is permitted. Given only a target, `proptest-praxis` starts with a bounded run and reports its limits. It uses discovery and fix branches only when branch operations are authorized. `ui-council` labels a single review as such and needs authorization for each further round. `auditing-security` no longer falls back to `origin/HEAD` for the base. `communicating` no longer covers handovers.

## Command migration

The original `workflow` entry point stays. Named tools, house styles and `ui-council` keep their names, and their changed defaults are listed above. The changes below are renames. Update saved prompts that use the old commands. No duplicate aliases are installed, so remove the earlier collection before installing this one, as the [README](README.md#install) explains.

| Earlier name | Candidate |
|---|---|
| `grill-me` | [clarifying-requirements](clarifying-requirements/SKILL.md) |
| `researching-changes` | [investigating-a-codebase](investigating-a-codebase/SKILL.md) |
| `investigating` | [diagnosing-failures](diagnosing-failures/SKILL.md) |
| `codebase-design` | [designing-module-interfaces](designing-module-interfaces/SKILL.md) |
| `improve-codebase-architecture` | [improving-codebase-architecture](improving-codebase-architecture/SKILL.md) |
| `writing-good-tests` | [writing-tests](writing-tests/SKILL.md) |
| `technical-diagrams` | [drawing-technical-diagrams](drawing-technical-diagrams/SKILL.md) |
| `writing-docs` | [writing-documentation](writing-documentation/SKILL.md) |
| `writing-mrs` | [writing-merge-requests](writing-merge-requests/SKILL.md) |

The research skill `investigating-a-codebase` only shares a prefix with the old `investigating`, which is now `diagnosing-failures`.

`workflow/references/routes.md` and `workflow/references/delivery.md` are gone. The workflow and the skills it links to now carry their decisions. `codebase-design/references/decisions.md` moved to [designing-module-interfaces](designing-module-interfaces/references/decisions.md). The skills no longer look for ed3d plans or `.ed3d` guidance to reuse. The phased plan format still follows Ed's planning skill.

[checking-external-claims](checking-external-claims/SKILL.md) is new. To critique prose, use [writing-naturally](writing-naturally/SKILL.md). To review a document's commands, paths and claims, use [writing-documentation](writing-documentation/SKILL.md).
