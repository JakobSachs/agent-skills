# Visuals

Draw only the part the MR touches, plus one box of context on each side. The structure is the message: fan-out to fan-in, a new state, a step that moves. Labels only name the parts, in plain words of 20 characters or less.

## Mermaid kit

GitLab and GitHub render mermaid in a sandbox without icon fonts or images, and the version differs by forge and by self-managed instance. On GitHub, a mermaid block containing `info` shows the version. The kit below is optional styling; a plain diagram also works. Its first line sets a light theme, which also overrides a dark one:

```
%%{init: {"theme":"base","themeVariables":{"fontFamily":"system-ui, -apple-system, Segoe UI, Helvetica, Arial, sans-serif","fontSize":"14px","primaryColor":"#f6f8fa","primaryBorderColor":"#d0d7de","primaryTextColor":"#1f2328","lineColor":"#8c959f","clusterBkg":"#ffffff","clusterBorder":"#d0d7de","titleColor":"#57606a","edgeLabelBackground":"#ffffff","noteBkgColor":"#fff8c5","noteBorderColor":"#d4a72c","actorBkg":"#f6f8fa","actorBorder":"#d0d7de"},"flowchart":{"curve":"basis","padding":14}}}%%
```

End flowcharts and state diagrams with these classes (in state diagrams, put `class` lines after them):

```
  classDef focus fill:#ddf4ff,stroke:#0969da,stroke-width:2px,color:#0a3069
  classDef new fill:#dafbe1,stroke:#1a7f37,stroke-width:1.5px,color:#0f3d1e
  classDef gone fill:#ffebe9,stroke:#cf222e,stroke-dasharray:5 3,color:#82071e
  classDef muted fill:#ffffff,stroke:#d0d7de,stroke-dasharray:3 3,color:#8c959f
```

Use `focus` for the changed part, `new` for added or fixed, `gone` for removed or broken, and `muted` for an empty slot. Leave everything else unclassed, so unchanged parts stay grey and red only means removed or broken.

| Shape | Syntax | For |
|---|---|---|
| Pill | `a([👤 person])` | Who starts it |
| Rounded box | `a(step)` | A step or component |
| Diamond | `a{question?}` | A decision |
| Hexagon | `a{{✓ pass}}` | An outcome |
| Cylinder | `a[(🗄️ store)]` | A store |
| Circle | `a((🔌))` | A connection, a message |
| Dashed link | `a -. later .-> b` | Async, optional, not yet |

Icons are the one place for emoji: at the start of a diagram label, for actors and key objects only, always with the same meaning. 👤 person · 🤖 agent or job · 🔑 key, permission · 🔒 check, lock · 🖥️ service · 🗄️ store · 📄 file · 🔌 connection · ⏱️ timer. Outcomes: `✓` pass · `✗` refused, lost · `⧖` waits · `↯` killed · `⟳` retry.

For a quick local check, render with a mermaid-cli close to the forge's version and look at the PNG. The final check is the preview on the forge itself.

```sh
npx -y @mermaid-js/mermaid-cli -i x.mmd -o /tmp/x.png -s 2 -b white
```

## Before and After

Use one block with two subgraphs and `Before ~~~ After` to keep them in line. Use the same node names on both sides. Give every step a slot on both sides; where a side has nothing, fill the slot with a `muted` placeholder. If the sides can't mirror, draw only the After.

```
flowchart TB
  subgraph Before["Before: no check"]
    direction LR
    u1([👤 person]) --> r1(API) --> c1{{· no check ·}} --> a1(🖥️ backend)
  end
  subgraph After["After: checked"]
    direction LR
    u2([👤 person]) --> r2(API) --> g{{🔒 check}} --> a2(🖥️ backend)
  end
  Before ~~~ After
  class g focus
  class c1 muted
```

## Decision flow

Use diamonds for questions and hexagons for outcomes, one path per case. Every rule in the How, including deny paths and exemptions, gets its branch.

```
flowchart LR
  r([👤 request]) --> m{member?}
  m -- yes --> p{{✓ pass}}
  m -- no --> k{🔑 admin?}
  k -- yes --> l{{✓ pass, logged}}
  k -- no --> d{{✗ refused}}
  class p,l new
```

The refusal stays unstyled: it is a valid outcome, not something removed or broken.

In sequence diagrams, put `rect rgb(255,235,233)` around the broken window and a `Note` for the result. In state diagrams, use `Before` and `After` as composite states. Mermaid doesn't apply `classDef` to or inside composite states, so mark the changed state with its label, or draw a flowchart if color matters.

## SVG

Use SVG for what mermaid can't show: a time axis, overlapping windows, bars. Copy [lanes.svg](../assets/lanes.svg) for races and ordering or [bars.svg](../assets/bars.svg) for performance. Keep the width at 720, a white background `rect` first, no script, and no `<foreignObject>`. Check with `rsvg-convert x.svg -o /tmp/x.png`. GitLab doesn't show uploaded SVG inline, so upload the PNG there. `bars.svg` holds sample values; replace the metric, values, baseline, and method before use.

## Screenshots

Use the same scenario, viewport, language, and state for Before and After, with no hover and data fully loaded. Shoot After first. Lay them out in two columns so a phone shot stays readable; put more screens in a fold.

Mark the change: take a second shot of each screen with a red box (`#cf222e`, 3 px) around each changed element and nothing else. In the browser, set `outline: 3px solid #cf222e; outline-offset: 2px` on the element and shoot again. Put the marked pair in the body and the plain pair in a `Without markup` fold right below it.

## Upload

Do the checks in [Before uploading or posting](../SKILL.md#before-uploading-or-posting) first: an upload is reachable by its URL even when the MR is a draft or confidential.

GitLab: use the project uploads API, one file per call, and paste the `markdown` field of the answer.

```sh
curl -sf -H "PRIVATE-TOKEN: $GITLAB_TOKEN" -F "file=@after.png" \
  "https://<gitlab host>/api/v4/projects/<project id>/uploads" | jq -r .markdown
```

GitHub: `gh pr create` and `gh pr edit` take `--attach ./after.png` (GitHub CLI 2.99 or newer); a body reference such as `![after](./after.png)` is replaced with the uploaded URL. With an older CLI, ask the user to paste the image into the description.

Use the token the environment provides and never print it.
