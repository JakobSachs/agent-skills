---
name: drawing-technical-diagrams
description: "Draw a diagram that explains a system, flow or mechanism. Choose an editable Excalidraw overview or a standalone SVG or HTML presentation based on what readers need to trace."
---

# Drawing technical diagrams

Choose what the reader should be able to trace, and check the relationships against the source. For a design document, show a concrete example of what the design enables.

Use position for order, grouping for boundaries, arrows for direction and a visible change for a change in state. Draw a state as a mark, such as a check, a cross or a dashed line, instead of writing it out. Keep labels short. Use recognizable icons where they help distinguish participants.

For an interaction, trace one example exchange and give the system's own steps a distinct shape. Split a hard-to-follow sequence into panels with brief captions. Move long explanations outside the diagram. If a box needs a paragraph, redraw the relationship.

## Choose the format

- **Excalidraw:** a broad view the reader will edit, such as a service map. Include the editable source and a PNG or SVG preview.
- **Standalone SVG:** a static diagram to embed in documentation.
- **Standalone HTML with inline SVG:** several drawings with short text between them, or a diagram with controls. It must open without a server or external assets.

Default to static. Add controls only if the user asks or there are too many states or layers to show side by side. Controls must work by keyboard and let the reader step through without motion. Time animation to the explanation.

## Check the result

For HTML/SVG, give each visual cue a job. Use a small palette for categories or states and the strongest contrast for what matters now, such as the active route. Keep muted labels readable. Pair color with a shape, stroke or short label, such as a dashed blocked path ending at a stop mark.

Open the deliverable at the intended size and check for clipped labels and overlap. Test controls by keyboard and in a narrow viewport. If the usual renderer is unavailable, try another. Show the rendered result or link directly to it, since a source file alone isn't enough. If rendering is impossible, supply the source and name any missing export or unverified visual details.
