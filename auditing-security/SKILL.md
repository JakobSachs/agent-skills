---
name: auditing-security
description: "Audit code for exploitable vulnerabilities and report only high-confidence findings: injection, auth bypass, privilege escalation, hardcoded secrets, unsafe deserialization, data exposure. Use for a security review or vulnerability audit of a branch, PR, repository, or one area of it. Not for a quick question about one snippet, dependency or CVE scanning, threat-modeling a design without code, hardening, or fixing a known vulnerability."
---

# Auditing security

The rules come from Anthropic's `claude-code-security-review` command, copied verbatim in [references/upstream-security-review.md](references/upstream-security-review.md). Read it before you start. Apply its security categories, exclusions, precedents, severity guidelines, and output format. Where this file disagrees with it, this file wins:

- Ignore the frontmatter and the `!` command blocks. They were written to run as a Claude Code slash command, and read as a file they contain no real output. Collect the diff yourself.
- Ignore "Do not use the bash tool". Commands that leave the working tree alone, such as `git diff`, `git status`, and `git fetch`, are fine.
- Score confidence from 1 to 10 and keep 8 or higher. This replaces the 0 to 1 scale and its 0.7 cutoff.
- The steps below replace the upstream "START ANALYSIS" section, including "nothing else" in the final reply.

## Choose the scope

Take the mode from the request, not from whether a diff happens to exist.

- **Diff mode**: for a branch, PR, or "my changes".
  - Base: the one the user names, else `origin/HEAD`, else `origin/main` or `origin/master`. Fetch it first, or say in the report that it may be stale.
  - Changes: for a named branch, run `git diff --merge-base <base> <branch>`. For a PR, fetch its ref first, such as `pull/<n>/head` on GitHub or `merge-requests/<n>/head` on GitLab. Otherwise run `git diff --merge-base <base>` and also read the untracked files that `git status --porcelain` lists.
  - If no base resolves, the diff is empty, or you have no shell, say so. Ask for the base or the diff, or offer to audit the named files in repo mode. Don't switch modes on your own.
  - Report only issues the changes add, including an existing weakness the changes make newly reachable.
- **Repo mode**: for an audit of existing code in a repository or a named area. Existing issues are in scope, and the upstream lines about newly added changes, the diff, and comparing new code don't apply. If given an area, such as "authentication only", stay inside it.

## Steps

1. **Find.** Learn the context: frameworks, existing sanitization and auth patterns, and who the attacker is. Then trace data from untrusted inputs to sensitive operations. Write each candidate in the upstream output format.
2. **Filter.** Check each candidate against the upstream "FALSE POSITIVE FILTERING" section and score its confidence.
   - With sub-agents: give each one the mode, the reference path with an instruction to read only its "FALSE POSITIVE FILTERING" section, and the 1 to 10 scale. For each candidate, pass only the file, line, category, and a one-line claim. Leave out your description and exploit scenario so it judges the code, not your argument. Group candidates by file or area to keep the number of sub-agents small. Use the score it gives. If you think a score is wrong, reread the code and explain any change in the report.
   - Without sub-agents: finish step 1 first, then reread each candidate against the rules as if someone else had found it.
3. **Report.** Keep HIGH and MEDIUM findings with confidence 8 or higher, in the upstream output format. If none remain, say so. Either way, end with what you reviewed: the mode, the base or area, anything you didn't cover, and how many candidates you dropped.

Read code only. Don't run the project or change files, except a report file the user asked for.
