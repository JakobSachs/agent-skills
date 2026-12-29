---
name: drawing-technical-diagrams
description: "Draw a diagram that explains a system, flow or mechanism. Choose an editable Excalidraw overview or a standalone SVG or HTML presentation based on what readers need to trace."
---

# Drawing technical diagrams

Choose what the reader should be able to trace. Check the relationships against the source. When illustrating a design document, show a concrete example of what the design enables.

Make the drawing do the explaining. Use position for order, grouping for boundaries, arrows for direction and a visible change for a change in state. Turn a state into a mark, such as a check, a cross or a dashed line, instead of writing it out. Keep labels short. Use recognizable icons for participants when they help distinguish roles.

For an interaction, trace one example exchange. Give the system's own steps a distinct shape. If a single sequence is hard to follow, split it into panels with brief captions. Move long explanations outside the diagram. If a box needs a paragraph to be understood, redraw the relationship.

## Choose the format

- **Excalidraw** for a broad view the reader will edit, such as a service map. Include the editable source and a PNG or SVG preview.
- **Standalone SVG** for a static diagram the reader will embed in documentation.
- **Standalone HTML with inline SVG** for a report with several drawings and short text between them, or for a diagram with controls. Keep it openable without a server or external assets. Default to static. Add controls only when the user asks for them or when there are too many states or layers to show side by side, such as following a packet through queues. Then make them work by keyboard, let the reader step through without motion, and time animation to the explanation.

## Check the result

For HTML/SVG, give each visual cue a job. Use a small palette for categories or states, and reserve the strongest contrast for what the reader should look at now. For example, highlight the active route and mute the alternatives without making their labels hard to read. Pair color with a shape, stroke, or short label: a blocked path can be dashed and end at a stop mark, so red isn't the only clue.

Open the deliverable at the intended size. Check for clipped labels and overlap. For controls, test the keyboard and a narrow viewport. If the usual renderer is unavailable, try another. Show the rendered result or give the reader a direct link to open it. A source file alone isn't the presentation. If rendering is impossible, supply the source and identify any missing export or unverified visual details.
