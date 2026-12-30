# Forge commands

Run the [sharing checks](../SKILL.md#before-uploading-or-posting) before any upload. An uploaded file can be reachable by its URL even while the MR is a draft or confidential. Use the token the environment provides and never print it.

## Render locally

Render Mermaid with mermaid-cli, then look at the image. Replace `<major>` with the forge's Mermaid major version: an `info` block on the forge shows it, and rendering one locally confirms that the CLI matches. Installing downloads a package and a headless browser, so do it only where the environment permits.

```sh
npx -y @mermaid-js/mermaid-cli@<major> -i diagram.mmd -o "${TMPDIR:-/tmp}/diagram.png" -s 2 -b white
```

Check an SVG by converting it, for example with `rsvg-convert diagram.svg -o diagram.png`. The forge's own preview is the final check, once sharing there is authorized.

## GitLab

GitLab may not show uploaded SVG inline, so upload a PNG. Send one file per call and paste the response's `markdown` field into the description.

```sh
set -o pipefail
curl -sS --fail-with-body -H "PRIVATE-TOKEN: $GITLAB_TOKEN" -F "file=@after.png" \
  "https://<gitlab host>/api/v4/projects/<project id>/uploads" | jq -er .markdown
```

## GitHub

Check `gh pr create --help` first. If the installed `gh` has no `--attach`, ask the user to paste the image into the description.

`gh pr create` and `gh pr edit` accept `--attach "<file>#<alt text>"`, up to 50 files per command. A body reference such as `![after](./after.png)` is rewritten to the uploaded URL; an unreferenced file is appended to the body. If some uploads fail, `gh` still creates or updates the PR with the rest and exits non-zero, so check the result.
