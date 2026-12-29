# Change routes

Start at Intake. Restore an existing checkpoint first. Stay within the requested scope, including a request for a design or plan alone. Handoff ends this run.

- Use Local only for authorized low-risk edits with a clear check. Investigate unknown causes first. Changes to permissions, shared contracts, data integrity or rollout always take the full route.
- Treat a short plan as one phase. Tie each review to an exact proposal, revision or working diff.
- Apply the interruption and stopping rules before retrying or claiming success. Use a more specific row when two apply.

| From | Evidence or event | Next |
|---|---|---|
| Intake | A checkpoint for this change exists | Resume |
| Intake | The owner wants to explore or needs to settle related choices | Discovery |
| Intake | A low-risk local edit has a clear check and permission to proceed | Local |
| Intake | A bug has an unknown cause | Investigate |
| Intake | A shared change or new feature has a clear outcome | Research |
| Intake | The user has chosen a refactor to implement | Research |
| Discovery | Another comparison or example would change the brief | Discovery |
| Discovery | The request ends at a brief | Handoff |
| Discovery | The outcome and exclusions are settled | Research |
| Research | The requested behavior already exists and the check proves it | Handoff |
| Research | A low-risk local edit has a clear check and permission to proceed | Local |
| Research | The caller, current decisions and open risks are known | Design |
| Design | The caller, failure case, owner and constraints are explicit | Design review |
| Design review | The design conflicts with an accepted rule | Design |
| Design review | The design passes and the user requested design only | Handoff |
| Design review | The design passes within delegated scope | Plan |
| Plan | Each criterion has an ordered task and a check | Plan review |
| Plan review | The design itself would fail | Design |
| Plan review | A task, dependency or test obligation is missing | Plan |
| Plan review | The plan passes and the user requested planning only | Handoff |
| Plan review | The reviewed plan covers the scope and implementation is authorized | Build |
| Local | A failure has an unknown cause | Investigate |
| Local | A shared decision or hidden risk emerges | Research |
| Local | The focused check fails for a known local reason | Local |
| Local | The focused check and diff review pass and the edit remains low risk | Handoff |
| Build | A focused check exposes an implementation error | Build |
| Build | A new precedent needs proving or a phase is ready with more work to follow | Phase review |
| Build | The last phase is ready for integrated checks | Verify |
| Phase review | The phase reveals a design conflict | Design |
| Phase review | A dependency or required check is missing from the plan | Plan |
| Phase review | A caller or test diverges from a sound plan | Build |
| Phase review | The slice passes and more authorized work remains | Build |
| Phase review | The slice passes and the planned work is complete | Verify |
| Verify | A known defect in the change breaks an integrated check | Build |
| Verify | Required checks pass on the integrated revision | Final review |
| Final review | An accepted decision rules out the design | Design |
| Final review | The plan omitted necessary work | Plan |
| Final review | Implementation diverged from a sound plan | Build |
| Final review | All assigned reports are in and verified blockers are resolved | Coverage |
| Coverage | The plan promises a check the code lacks | Build |
| Coverage | A required outcome has no planned check | Plan |
| Coverage | All required checks pass and any optional manual checks have explicit status | Handoff |

## Interruptions from any active step

Save the interrupted step, task and remaining work. Carry that location through nested interruptions. Keep unaffected work moving. During planned work, resume the affected step after diagnosis. For a standalone bug fix, classify the cause as local or shared.

| From | Evidence or event | Next |
|---|---|---|
| Any | The cause of a failure is unclear | Investigate |
| Any | A material decision belongs to the owner | Decision |
| Any | A required check, reviewer or permission is unavailable | Pending |
| Any | An earlier assumption or decision changed | Resume |
| Any | The same failure survives one targeted correction | Rethink |
| Investigate | A new bug request has a local cause and a low-risk fix | Local |
| Investigate | A new bug request reveals a shared responsibility or contract issue | Research |
| Investigate | Diagnosis completed during planned work | Resume |
| Investigate | Diagnosis alone was requested | Handoff |
| Investigate | Evidence is insufficient and no safe probe remains | Pending |
| Decision | The owner resolves the choice and the answer is recorded | Resume |
| Pending | The missing evidence or authorization is available | Resume |
| Rethink | A new observation supports a different approach | Resume |
| Rethink | No new option remains or the alternative also failed | Decision |
| Resume | A bug still needs a diagnosis | Investigate |
| Resume | The goal or acceptance boundary changed | Discovery |
| Resume | The ownership or precedent evidence is stale | Research |
| Resume | The agreed approach cannot satisfy the contract | Design |
| Resume | The approach works but required tasks or checks are missing | Plan |
| Resume | The plan works but the implementation or tests are wrong | Build |
| Resume | A local correction is still sufficient | Local |
| Resume | The saved work is current | Saved step |

## Findings and stopping rules

1. Require a violated obligation or concrete failure with evidence. Treat preferences as suggestions. Resolve conflicting reports against the contract. For an unknown cause use [investigating](../../investigating/SKILL.md). Try a replacement reviewer if needed. If none is available, mark the verdict pending and state what would unblock it.
2. Route a verified defect to the earliest faulty artifact, even if discovered at a later step. Reopen Research for false repository assumptions, Design for a broken contract, Plan for missing work, Build for code or tests, or Local for a still-local fix. After a correction, repeat the failed example and the affected reviews. Full review covers the integrated change once. For later fixes, update the affected reviewers’ evidence for the new revision. Repeat the whole panel only if the scope or shared assumptions changed. Keep unrelated evidence. Verify changed integrated code before handoff.
3. Track the violated obligation and failing example across reviewers and sessions. After one unsuccessful targeted repair, stop patching the symptom. In Rethink, trace the owner again and compare a materially different approach. Try one evidence-backed alternative. If it also fails, skip further repairs and bring the owner the example, both attempts and a recommendation. Carry the attempt count across sessions, reviewers and renamed findings. A distinct failure has its own count.
4. Do not retry an unchanged check, review or question without new evidence. Stop at a pending dependency when no independent work remains. Record outstanding manual checks in the handoff. A required acceptance check that has not run stays pending.
