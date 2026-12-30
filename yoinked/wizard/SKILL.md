---
name: wizard
description: "Write an interactive bash script that walks a person through steps only they can do, such as creating accounts, copying credentials or CI secrets from a dashboard, or confirming a one-off cutover. Not for steps the agent can perform itself."
license: MIT
---

# Writing a setup wizard

Write a bash script that takes a person through a manual procedure one screen at a time. It opens each page, says what to click and copy, stores the values and confirms before anything irreversible. Secrets go from their terminal to the destination without passing through the conversation.

[template.sh](template.sh) already handles progress, prompts, hidden input, opening URLs, `.env` updates and GitHub secrets. Write only the stages below its `STAGES` marker and leave the library above it unchanged.

## Work out the steps

Read the project before asking. For setup, check the README, `.env.example`, framework and container config, and every `secrets.*` and `vars.*` reference in CI. Look up which variables exist without printing the values in `.env`. For a migration, establish the current state, the target and which actions can't be undone.

For each value, find out where the person gets it, where it goes and whether it's secret. Some stages perform an action and collect no value. Do any steps you can do yourself outside the wizard.

Write the exact path through each page, such as "Developers → API keys → Reveal test key → copy". Dashboards change, so check the current docs with the `checking-external-claims` skill, or ask when you don't know the screen. Never invent a step.

Show the user the ordered stages and what each produces, and settle changes before writing the script.

## Write the stages

Copy the template to a scratch path, or to the project's scripts directory if the user wants to keep it. Replace the example inside `run_wizard`, keep the final line and set `TOTAL_STAGES`.

- Give each `stage` one task. It clears the screen, so anything the person still needs must be on the current one.
- Call `open_url` before asking for a value from that page.
- Use `ask_secret` for secrets and `ask` for the rest.
- Save with `write_env`. Check that git ignores the env file first. Set `ENV_FILE` to write somewhere other than `.env`.
- Use `set_secret` or `set_var` only for values CI reads. They act on the current repository through `gh`. `finish` lists anything they couldn't set.
- Put `confirm` in an `if` before an irreversible action, so that answering no skips it.

## Check it without running it

Run `bash -n`, and `shellcheck` if available. Compare the library section with the template to confirm it's unchanged. Then trace each value from prompt to destination and match every CI name exactly. Don't run the wizard yourself, because it opens a browser, waits for a person and can write real secrets.

Make it executable and tell the user how to run it, what it will change and that you haven't run it end to end. Delete a one-off wizard after use if the user agrees. Commit a repeatable one only when they ask, and link it from the README.
