# Visuals

Draw only the part the MR touches, plus one box of context on each side. The structure is the message: fan-out to fan-in, a new state, a step that moves. Labels only name the parts, in plain words of 20 characters or less.

## Choose the picture

| Change | Picture |
|---|---|
| UI | Screenshots, Before and After, same scenario and state. Flag missing captures. |
| Refactor, architecture | Flowchart of the control flow, Before and After |
| Race, ordering, protocol | Sequence diagram; SVG lanes if timing matters |
| Lifecycle | State diagram, Before and After |
| Rule, access check | Flowchart with one path per case |
| Performance | Table of measured numbers, in % with the base |
| Config | Table: environment, before, after |

The difference should be visible with the labels covered; if only a value changed, use a table. Mirror both sides so they come out the same size.

## Mermaid kit

GitLab and GitHub render Mermaid without icon fonts or images. The version differs by forge and self-managed instance; on GitHub, a mermaid block containing `info` shows it. This styling is optional. Its init line sets a light theme, overriding a dark one, and pins the classic layout and look, no longer the default in Mermaid 12. Mermaid blanks any theme value containing characters other than letters, digits, spaces and `"#%(),.;`, so the font list can't include hyphenated names such as `system-ui` or `sans-serif`.

```
%%{init: {"theme":"base","layout":"dagre","look":"classic","themeVariables":{"fontFamily":"Segoe UI, Helvetica, Arial","fontSize":"14px","primaryColor":"#f6f8fa","primaryBorderColor":"#d0d7de","primaryTextColor":"#1f2328","lineColor":"#8c959f","clusterBkg":"#ffffff","clusterBorder":"#d0d7de","titleColor":"#57606a","edgeLabelBackground":"#ffffff","noteBkgColor":"#fff8c5","noteBorderColor":"#d4a72c","actorBkg":"#f6f8fa","actorBorder":"#d0d7de"},"flowchart":{"curve":"basis","padding":14}}}%%
```

Assemble each diagram as one `mermaid` block: the init line, the diagram, its `class` lines, then these four classes:

```
  classDef focus fill:#ddf4ff,stroke:#0969da,stroke-width:2px,color:#0a3069
  classDef new fill:#dafbe1,stroke:#1a7f37,stroke-width:1.5px,color:#0f3d1e
  classDef gone fill:#ffebe9,stroke:#cf222e,stroke-dasharray:5 3,color:#82071e
  classDef muted fill:#ffffff,stroke:#d0d7de,stroke-dasharray:3 3,color:#8c959f
```

Use `focus` for the changed part, `new` for added or fixed, `gone` for removed or broken, `muted` for an empty slot. Leave everything else unclassed, so unchanged parts stay grey and red only means removed or broken.

| Shape | Syntax | For |
|---|---|---|
| Pill | `a([👤 person])` | Who starts it |
| Rounded box | `a(step)` | A step or component |
| Diamond | `a{question?}` | A decision |
| Hexagon | `a{{✓ pass}}` | An outcome |
| Cylinder | `a[(🗄️ store)]` | A store |
| Circle | `a((🔌))` | A connection, a message |
| Dashed link | `a -. later .-> b` | Async, optional, not yet |

Use emoji only as icons at the start of a diagram label, for actors and key objects, always with the same meaning. 👤 person · 🤖 agent or job · 🔑 key, permission · 🔒 check, lock · 🖥️ service · 🗄️ store · 📄 file · 🔌 connection · ⏱️ timer. Outcomes: `✓` pass · `✗` refused, lost · `⧖` waits · `↯` killed · `⟳` retry.

Render locally with the forge's Mermaid major version, for example with the [forges](forges.md) command, and inspect the output. Without a renderer, mark the preview unverified. Preview on the forge only when sharing there is authorized.

## Before and After

Use one block with two subgraphs, kept in line by `Before ~~~ After`. Use the same labels on both sides but different node IDs, or Mermaid merges the nodes. Give every step a slot on both sides, with a `muted` placeholder where a side has nothing. If the sides can't mirror, draw only the After.

```
flowchart TB
  subgraph Before["Before: no check"]
    direction LR
    u1([👤 person]) --> r1(API) --> c1(· no check ·) --> a1(🖥️ backend)
  end
  subgraph After["After: checked"]
    direction LR
    u2([👤 person]) --> r2(API) --> g(🔒 check) --> a2(🖥️ backend)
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
  class k,l new
```

Color marks what the change does, not whether an outcome is good: here only the added admin branch is styled, not the existing member path and refusal.

In sequence diagrams, put `rect rgb(255,235,233)` around the broken window and a `Note` for the result. In state diagrams, use `Before` and `After` as composite states, and also mark the changed state in its label: Mermaid's documentation says `classDef` doesn't style composite states, though versions 10.9 to 12.4 do apply it.

## SVG

Use SVG for timing windows or bars. Adapt [lanes.svg](../assets/lanes.svg) or [bars.svg](../assets/bars.svg), replacing all sample values, labels and measurements. Keep the width at 720 with a white background, no scripts and no `<foreignObject>`. Check it with a local renderer. For GitLab, upload a PNG.

## Screenshots

Use the same scenario, viewport, language and state before and after. Capture the state that demonstrates the fix, such as hover, loading or an error; otherwise wait until the data has fully loaded. Shoot After first, then reproduce its state on the base revision. Lay the pair out in two columns so a phone shot stays readable, with further screens in a fold.

Mark the change on a second shot of each screen: a red box (`#cf222e`, 3 px) around each changed element and nothing else. In a browser, set `outline: 3px solid #cf222e; outline-offset: 2px` on the element. Put the marked pair in the body and the plain pair in a `Without markup` fold right below it.

## Upload

Follow [the sharing checks](../SKILL.md#before-uploading-or-posting) first. When uploads are authorized, use the destination's attachment mechanism, such as the [forge commands](forges.md), then verify the resulting link and its audience. If uploads are unavailable, return the image with a placeholder in the draft.
