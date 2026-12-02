---
name: technical-diagrams
description: "Create a diagram that explains a system, flow, algorithm, or mechanism. Choose between an editable Excalidraw overview and a standalone HTML or SVG presentation."
---

# Technical diagrams

Pick what the reader should be able to trace or explain. Check the parts and their relationships against the source. Show only the detail that helps answer the reader's question.

Make the drawing do the explaining. Use position for order, grouping for boundaries, arrows for direction, and a visible change for a change in state. Use short labels for names or distinctions the drawing can't show. If the reader needs a paragraph inside a box to understand it, redraw the relationship. Keep any longer explanation outside the diagram, and don't make color the only cue.

- **Excalidraw** for a broad, mostly static view the reader can edit, such as a service map with trust boundaries. Hand over the `.excalidraw` source and show a rendered preview in the reply.
- **Standalone HTML with inline SVG** when the reader needs to step through a process, inspect layers, or see state change, such as following a packet through queues. Keep it openable without a server or external assets. Make controls work by keyboard, let the reader step through without motion, and time animation to the explanation.

Open the actual deliverable and check that the reader can follow the path at the intended viewing size. For an interactive diagram, try the controls and a narrow viewport. Show the image or open the HTML in the reader's browser when you can; otherwise give them a direct link to open it. A source file alone isn't the presentation.
