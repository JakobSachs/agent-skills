# Offline architecture report

Create a single HTML document with embedded styles and inline SVG. Don't make network requests or use external fonts, libraries or scripts. The template's Content-Security-Policy blocks them and inline scripts too, so an interactive control needs a deliberate `script-src`. Adapt the example below. Replace every sample name and claim with evidence from the reviewed revision. Escape repository text before inserting it in HTML or SVG.

```html
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'">
<title>Order processing · Architecture review</title>
<style>
* { box-sizing: border-box }
body { margin: auto; max-width: 62rem; padding: 4vw; background: #f5f6f8; color: #172335; font: 1rem/1.5 system-ui,sans-serif }
h1,h2 { line-height: 1.15; text-wrap: balance }
article { margin: 2rem 0; padding: clamp(1rem,3vw,2rem); background: white; border: 1px solid #d5dce5; border-radius: 12px }
h2 { margin-top: 0 }
.pair { display: grid; grid-template-columns: repeat(auto-fit,minmax(min(100%,21rem),1fr)); gap: 1rem }
figure { margin: 0; padding: .8rem; background: #f5f6f8 }
figcaption { font-weight: 650 }
svg { display: block; width: 100%; max-height: 16rem }
rect { fill: white; stroke: #667588 }
text { font: 16px system-ui,sans-serif; text-anchor: middle; fill: #172335 }
path { stroke: #53647a; fill: none; stroke-width: 2 }
.owner { fill: #154e48; stroke: #154e48 }
.light { fill: white }
code { overflow-wrap: anywhere }
.tags { display: flex; flex-wrap: wrap; gap: .4rem; margin: .25rem 0 1rem; padding: 0; list-style: none }
.tags li { padding: .1rem .6rem; border-radius: 99px; background: #e3efe9; color: #154e48; font-size: .85rem; font-weight: 600 }
</style>
</head>
<body>
<main>
<h1>Order processing</h1>
<p>Review of the checkout and returns modules · Example revision</p>
<article>
<h2>Calculate discounts in one place</h2>
<ul class="tags"><li>Strong</li><li>In-process</li></ul>
<p><code>checkout/discount.ts</code> · <code>returns/refund.ts</code></p>
<p>Checkout and returns each apply the same rate. Changing it takes two edits. Start here: every rate change pays this cost, and only two callers have to move.</p>
<div class="pair">
<figure>
<figcaption>Before · Two formulas</figcaption>
<svg viewBox="0 0 340 164" role="img" aria-label="Checkout and returns each calculate a discount">
<rect x="8" y="24" width="154" height="116" rx="8"/>
<rect x="178" y="24" width="154" height="116" rx="8"/>
<text x="85" y="67">Checkout</text><text x="255" y="67">Returns</text>
<text x="85" y="101">Discount rule</text><text x="255" y="101">Discount rule</text>
</svg>
</figure>
<figure>
<figcaption>Proposed · One formula</figcaption>
<svg viewBox="0 0 340 164" role="img" aria-label="Checkout and returns call one discount calculation in Pricing">
<rect x="8" y="14" width="154" height="48" rx="8"/>
<rect x="178" y="14" width="154" height="48" rx="8"/>
<text x="85" y="44">Checkout</text><text x="255" y="44">Returns</text>
<path d="M85 62V98m-6 -6 6 6 6 -6M255 62V98m-6 -6 6 6 6 -6"/>
<rect class="owner" x="8" y="102" width="324" height="48" rx="8"/>
<text class="light" x="170" y="132">Pricing · Discount rule</text>
</svg>
</figure>
</div>
<ul><li>Tests hit one interface</li><li>A rate change is one edit</li></ul>
<p>Move the shared calculation into Pricing. Check that returns still use the rate in effect on the original order.</p>
</article>
</main>
</body>
</html>
```

Give each candidate one `<article>` with:

- a short title that names the change
- a strength label (Strong, Worth exploring or Speculative) and the [dependency category](deepening.md)
- the relevant files
- the Before and Proposed pair, which carries the argument
- one sentence on what callers pay today and one on the proposed owner
- a few short wins, such as "Tests hit one interface"
- a check that could disprove the improvement, and any conflict with an accepted decision

If a diagram needs a paragraph to be understood, redraw it. Put the strongest candidate first and explain why it deserves priority. Use the same names on both sides and distinguish proposals from observed behavior.

## Diagram patterns

Choose the pattern that fits the candidate and draw it with inline SVG or styled elements.

- **Call flow.** Boxes and arrows for a chain of calls. Mark a leaking dependency with a dashed stroke and a label, so color isn't the only cue.
- **Collapse.** Before, several small modules. After, one thick-bordered module with the former parts faded inside it.
- **Cross-section.** Stacked bands for the layers a call passes through. Before, many thin layers that each do little. After, one band named for the consolidated responsibility.
- **Mass diagram.** Two rectangles per module, interface above implementation. A shallow module's interface is nearly as tall as its implementation. A deep module has a short interface over a tall implementation.
- **Round trips.** Lanes for the messages between caller and module, when the point is fewer calls.

When a renderer is available, open the saved file offline at wide and narrow widths. Inspect the labels, arrows and reading order. If you can only inspect the source, state that visual verification remains open.
