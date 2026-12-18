---
name: delegating-work
description: "Brief a coding subagent and decide whether to accept its work. Use when handing off implementation or investigation, or when a worker returns a result. For a standalone code review, use reviewing-changes."
---

# Delegating work

Keep the decision to accept the work. Before handing it off, ask **what's the easiest way to pass my checks while missing the user's goal?** Pick evidence that would expose that shortcut. If briefing and checking a small task cost more than doing it, do it yourself.

## Give one worker an outcome

Give the worker the relevant context, starting revision or inputs, workspace, permissions, exclusions, and a way to observe success. Don't assume it has the conversation or your tools. Check that it can reach the inputs and return the evidence without exceeding its authority.

Keep one decision and its callers together. Split parallel edits where ownership is independent. If two workers need to invent the same contract, settle it first or give both sides to one worker. For interface changes, use [codebase-design](../codebase-design/SKILL.md) when briefing the worker and checking the result.

For a replacement, name what should disappear **and what must survive**. Give the worker room to choose how. Ask what the worker checked, against which revision or artifact, and what remains uncertain. If no change is warranted, ask for evidence showing why. For an investigation, ask for a reproducible observation that distinguishes the competing explanations.

Tell the worker to work through routine setbacks. If a requirement conflicts with a test, ask for the smallest example showing both expectations. Continue unaffected work. A demonstrated contradiction is a useful result, not a completed fix. Don't send the same task back with more pressure and no new lead.

## Check the result yourself

Inspect the result, including new files and changes to tests or build settings. A job marked complete may have stopped after investigation. Check for skipped cases, widened limits, special cases for fixtures and old paths hidden behind fallbacks. If a test changed, identify where its original guarantee is now checked.

Choose the smallest check that would expose the likely shortcut. For a wording change, reading the edited passage may be enough. For behavior, run the decisive check against the version you're accepting. Confirm the intended cases actually ran. Derive the expected result from the requirement or a known-good example. If a tool is unavailable, try another safe way to check the claim and say what remains unverified.

- **Bug fix:** reproduce the failure on the old version and the correction on the new one. Check that the old failure was the one you meant to fix.
- **Refactor:** compare behavior on the same inputs, then trace the callers. Passing both versions is expected. What separates them is which code still owns the decision.
- **Investigation:** follow the claim back to the source or rerun the distinguishing probe. A possible path through the code isn't proof that a real caller can reach it.

For consequential changes, keep a baseline outside the worker's edits. If the solution could pass by fitting the examples, choose a fresh case within the agreed scope after seeing the candidate. A reviewer is most useful when they can disprove the result in a different way. Follow [reviewing-changes](../reviewing-changes/SKILL.md) for substantial pre-merge reviews.

**Example:** A worker replaces a shared event queue with independent readers. Each reader passes its own test. Subscribe both to the same stream, pause one and let the other drain it. Compare each reader's events with what the producer sent. If the worker copied the entire stream per reader, check the retention bound too.

If the result falls short, return the counterexample and the guarantee it violates. Recheck the correction where it failed, including after integration if that changes the path. Don't repeat an operation with uncertain side effects until you've established what already happened.
