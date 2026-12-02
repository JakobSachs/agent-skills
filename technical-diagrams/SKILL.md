---
name: technical-diagrams
description: "Create a diagram that explains a system, flow, algorithm, or mechanism. Choose between an editable Excalidraw overview and a standalone HTML or SVG presentation."
---

# Technical diagrams

Pick what the reader should be able to trace or explain. Check the parts and their relationships against the source. Show only the detail that helps answer the reader's question.

Make the drawing do the explaining. Use position for order, grouping for boundaries, arrows for direction, and a visible change for a change in state. Use short labels for names or distinctions the drawing can't show. If the reader needs a paragraph inside a box to understand it, redraw the relationship. Keep any longer explanation outside the diagram, and don't make color the only cue.

- **Excalidraw** for a broad, mostly static view the reader can edit, such as a service map with trust boundaries. Link the editable `.excalidraw` source and show a PNG or SVG export in the reply.
- **Standalone HTML with inline SVG** when the reader needs to step through a process, inspect layers, or see state change, such as following a packet through queues. Keep it openable without a server or external assets. Make controls work by keyboard, let the reader step through without motion, and time animation to the explanation.

Use a standalone SVG when the diagram is static and needs to embed in docs without an HTML page.

For HTML/SVG, give each visual cue a job. Use a small palette for categories or states, and reserve the strongest contrast for what the reader should look at now. For example, highlight the active route and mute the alternatives without making their labels hard to read. Use recognizable icons for distinct roles, not decoration. Pair color with a shape, stroke, or short label: a blocked path can be dashed and end at a stop mark, so red isn't the only clue.

Open the actual deliverable and check that the reader can follow the path at the intended viewing size. For an interactive diagram, try the controls and a narrow viewport. Show the image or open the HTML in the reader's browser when you can; otherwise give them a direct link to open it. A source file alone isn't the presentation.
