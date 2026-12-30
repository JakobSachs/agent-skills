const fs = require("node:fs");
const os = require("node:os");
const path = require("node:path");
const { spawnSync } = require("node:child_process");
const { chromium } = require("playwright");

const root = path.resolve(__dirname, "..");
const viewports = [
  [320, 568],
  [360, 640],
  [375, 667],
  [390, 844],
  [414, 896],
  [430, 932],
  [600, 800],
  [768, 1024],
  [844, 390],
  [979, 800],
  [980, 800],
  [1024, 768],
  [1280, 720],
  [1440, 1000],
  [1920, 1080],
  [2560, 1440],
];

const screenshotArg = process.argv.indexOf("--screenshots");
const screenshotDir = screenshotArg === -1 ? null : path.resolve(process.argv[screenshotArg + 1] || "");
const documents = process.argv.flatMap((argument, index) => (argument === "--document" ? [path.resolve(process.argv[index + 1] || "")] : []));
const temp = fs.mkdtempSync(path.join(os.tmpdir(), "planviz-visual-"));
const failures = [];
const summary = [];

function fail(fixture, viewport, message) {
  failures.push({ fixture, viewport, message });
}

function build(name, source, output) {
  const result = spawnSync(process.env.PYTHON || "python3", ["-B", "-m", "planviz", "build", source, "-o", output], {
    cwd: root,
    encoding: "utf8",
  });
  if (result.status !== 0) {
    throw new Error(`build ${name} failed: ${result.stderr}`);
  }
}

for (const name of ["atomic-handoff", "task-evidence", "architecture-review"]) {
  build(name, path.join(root, "examples", `${name}.json`), path.join(temp, `${name}.html`));
}

const fixtures = ["atomic-handoff", "task-evidence", "architecture-review"];
for (const document of documents) {
  const name = path.basename(document, ".html");
  fs.copyFileSync(document, path.join(temp, `${name}.html`));
  fixtures.push(name);
}

const interaction = {
  version: 1,
  title: "Interaction and focus check",
  summary: "A synthetic plan with shared entities and controls.",
  views: [
    {
      id: "overview",
      title: "Overview",
      layout: { kind: "grid", columns: 1, width: 360 },
      items: [
        { kind: "node", id: "first", title: "First entity", body: "Carries the shared identity.", role: "client", width: 240,
          code: { detail: "Starts the **handoff** from the concrete call site.", path: "src/example.ts", lines: "42-46", language: "ts",
            snippet: "if (ready) {\n  handoff(\"first\", input);\n}\n// long line stays inside the code block: " + "x".repeat(120) } },
        { kind: "node", id: "second", title: "Second entity", body: "Also appears in the proof view.", role: "durable", width: 240 },
        { kind: "edge", id: "flow", from: "first", to: "second", route: "straight", label: "hand off" },
      ],
    },
    {
      id: "proof",
      title: "Proof",
      layout: { kind: "grid", columns: 1, width: 360 },
      items: [
        { kind: "node", id: "second", title: "Second entity", body: "Also appears in the proof view.", role: "durable", width: 240 },
        { kind: "group", id: "records", title: "Recorded evidence", members: ["second"] },
      ],
    },
  ],
  sections: [
    {
      id: "shape",
      heading: "Read `the` shape",
      blocks: [
        { kind: "prose", text: "First paragraph with **strong** and {{warning:a term}}.\n\nSecond paragraph." },
        { kind: "diagram", view: "overview" },
        { kind: "link", label: "Inspect the proof", view: "proof", entity: "second" },
      ],
    },
    {
      id: "evidence",
      heading: "Check the proof",
      blocks: [
        { kind: "diagram", view: "proof" },
        { kind: "takeaway", text: "The **same identity** is highlighted in both views." },
      ],
    },
  ],
  steps: [{ id: "highlight-second", title: "Highlight the second entity", focus: ["second"] }],
};
const interactionSource = path.join(temp, "interaction.json");
const interactionOutput = path.join(temp, "interaction.html");
fs.writeFileSync(interactionSource, JSON.stringify(interaction));
build("interaction", interactionSource, interactionOutput);

(async () => {
  if (screenshotDir) fs.mkdirSync(screenshotDir, { recursive: true });
  const browser = await chromium.launch(process.env.PLANVIZ_CHROMIUM ? { executablePath: process.env.PLANVIZ_CHROMIUM } : {});
  try {
    for (const [width, height] of viewports) {
      for (const name of fixtures) {
        const page = await browser.newPage({ viewport: { width, height } });
        const requests = [];
        const errors = [];
        page.on("request", request => {
          if (!request.url().startsWith("file:")) requests.push(request.url());
        });
        page.on("pageerror", error => errors.push(error.message));
        await page.goto(`file://${path.join(temp, `${name}.html`)}`);
        const state = await page.evaluate(() => {
          const headings = [...document.querySelectorAll("h1, h2")];
          const clipped = [...document.querySelectorAll("h1, h2, p, footer, code, .term")].filter(element => {
            const style = getComputedStyle(element);
            return element.closest("pre") === null && style.display !== "none" && element.getBoundingClientRect().right > innerWidth + 0.5;
          }).length;
          const svgs = [...document.querySelectorAll("svg")].filter(svg => svg.getClientRects().length > 0 && svg.getBoundingClientRect().width > 0).map(svg => {
            const box = svg.getBoundingClientRect();
            const view = svg.viewBox.baseVal;
            const scale = box.width / view.width;
            const textInside = [...svg.querySelectorAll(".node-title, .node-body, .node-code-chip")].every(text => {
              const textBox = text.getBoundingClientRect();
              const entity = text.closest(".entity").querySelector(".node-box").getBoundingClientRect();
              return textBox.left >= entity.left - 0.5 && textBox.right <= entity.right + 0.5 && textBox.top >= entity.top - 0.5 && textBox.bottom <= entity.bottom + 0.5;
            });
            const labelsInside = [...svg.querySelectorAll(".edge-label")].every(text => {
              const textBox = text.getBBox();
              return textBox.x >= view.x && textBox.x + textBox.width <= view.x + view.width && textBox.y >= view.y && textBox.y + textBox.height <= view.y + view.height;
            });
            const stackTextInside = [...svg.querySelectorAll(".stack-label, .stack-detail")].every(text => {
              const textBox = text.getBoundingClientRect();
              const segment = text.closest(".stack-seg").querySelector("rect").getBoundingClientRect();
              return textBox.left >= segment.left - 0.5 && textBox.right <= segment.right + 0.5 && textBox.top >= segment.top - 0.5 && textBox.bottom <= segment.bottom + 0.5;
            });
            const texts = [...svg.querySelectorAll(".entity, .group-title, .edge-label")].map(element => {
              const target = element.matches(".entity") ? element.querySelector(".node-box") : element;
              const area = target.getBoundingClientRect();
              return { label: element.matches(".edge-label"), left: area.left, right: area.right, top: area.top, bottom: area.bottom };
            });
            const labelsClear = texts.every((first, index) => texts.every((second, other) => index === other || (!first.label && !second.label)
              || first.right <= second.left + 0.5 || second.right <= first.left + 0.5 || first.bottom <= second.top + 1.5 || second.bottom <= first.top + 1.5));
            return {
              labelsClear,
              width: view.width,
              rendered: box.width,
              scale,
              canvasOverflow: svg.parentElement.scrollWidth > svg.parentElement.clientWidth,
              textInside,
              labelsInside,
              stackTextInside,
              smallestText: Math.min(...[...svg.querySelectorAll("text")].map(text => parseFloat(getComputedStyle(text).fontSize) * scale)),
            };
          });
          const prose = document.querySelector(".editorial .prose").getBoundingClientRect();
          const details = document.querySelector("details.explore");
          return {
            documentOverflow: document.documentElement.scrollWidth > innerWidth,
            firstProseVisible: prose.top < innerHeight,
            clipped,
            controlsClosed: !details.open,
            scripts: document.querySelectorAll("script").length,
            headings: headings.length,
            svgs,
          };
        });
        const check = `${width}x${height}`;
        if (state.documentOverflow || state.clipped > 0) fail(name, check, `document overflow (${state.clipped} clipped blocks)`);
        if (!state.firstProseVisible) fail(name, check, "first prose paragraph is below the fold");
        if (!state.controlsClosed) fail(name, check, "interactive controls are open by default");
        if (state.scripts) fail(name, check, "document contains a script");
        for (const svg of state.svgs) {
          if (!svg.labelsClear) fail(name, check, `edge label touches a node or title for ${svg.width}-unit diagram`);
          if (svg.canvasOverflow) fail(name, check, `unexpected diagram scroll for ${svg.width}-unit diagram`);
          if (!svg.textInside) fail(name, check, `node text escapes its box for ${svg.width}-unit diagram`);
          if (!svg.labelsInside) fail(name, check, `edge label escapes viewBox for ${svg.width}-unit diagram`);
          if (!svg.stackTextInside) fail(name, check, `stack text escapes its segment for ${svg.width}-unit diagram`);
          if (svg.smallestText < 11.99) fail(name, check, `diagram text renders at ${svg.smallestText.toFixed(2)}px`);
        }
        if (requests.length || errors.length) fail(name, check, `offline errors: ${requests.concat(errors).join(", ")}`);
        summary.push({ fixture: name, viewport: check, diagrams: state.svgs.map(svg => ({ scale: Number(svg.scale.toFixed(3)), smallestText: Number(svg.smallestText.toFixed(2)) })) });
        if (screenshotDir && [320, 390, 1440].includes(width) && [568, 844, 1000].includes(height)) {
          await page.screenshot({ path: path.join(screenshotDir, `${name}-${width}x${height}.png`), fullPage: true });
        }
        await page.close();
      }
    }

    const page = await browser.newPage({ viewport: { width: 1280, height: 900 }, reducedMotion: "reduce" });
    const requests = [];
    const errors = [];
    page.on("request", request => {
      if (!request.url().startsWith("file:")) requests.push(request.url());
    });
    page.on("pageerror", error => errors.push(error.message));
    await page.goto(`file://${interactionOutput}`);
    const outlined = () => page.evaluate(() => [...document.querySelectorAll(".node-box")]
      .filter(box => getComputedStyle(box).stroke === "rgb(180, 83, 9)")
      .map(box => box.parentElement.dataset.entity));
    const expectOutlined = async (step, expected) => {
      const actual = await outlined();
      if (JSON.stringify(actual) !== JSON.stringify(expected)) fail("interaction", step, `outlined ${JSON.stringify(actual)}, expected ${JSON.stringify(expected)}`);
      return actual;
    };
    await expectOutlined("initial", []);
    const codeDetail = page.locator(".code-detail").first();
    await codeDetail.locator("summary").focus();
    await page.keyboard.press("Enter");
    const codeOpen = await codeDetail.evaluate(element => element.open);
    if (!codeOpen) fail("interaction", "code detail", "code detail did not open");
    const codeFocus = await expectOutlined("code detail", ["first"]);
    const codeText = await codeDetail.locator("pre code").textContent();
    if (!codeText.includes('handoff("first", input);')) fail("interaction", "code detail", "code snippet text is missing");
    const codeLayout = await page.evaluate(() => ({
      documentOverflow: document.documentElement.scrollWidth > innerWidth,
      preContained: document.querySelector(".disclosure-body pre").scrollWidth <= document.querySelector(".disclosure-body pre").clientWidth + 1,
    }));
    if (codeLayout.documentOverflow) fail("interaction", "code detail", "code detail causes document overflow");
    if (codeLayout.preContained) fail("interaction", "code detail", "long code line did not require contained horizontal scrolling");
    await codeDetail.locator("summary").click();
    const link = page.getByRole("link", { name: "Inspect the proof" });
    await link.focus();
    await page.keyboard.press("Enter");
    const linkFocus = await expectOutlined("link", ["second", "second"]);
    await page.evaluate(() => { location.hash = ""; });
    await page.locator("details.explore summary").click();
    const step = page.getByRole("radio", { name: "1. Highlight the second entity" });
    await step.focus();
    await page.keyboard.press("Space");
    const stepFocus = await expectOutlined("step", ["second", "second"]);
    const scrolling = await page.evaluate(() => getComputedStyle(document.documentElement).scrollBehavior);
    if (scrolling !== "auto") fail("interaction", "keyboard", `reduced-motion scroll behavior was ${scrolling}`);
    if (requests.length || errors.length) fail("interaction", "keyboard", `offline errors: ${requests.concat(errors).join(", ")}`);
    summary.push({ fixture: "interaction", viewport: "1280x900 reduced-motion", codeOpen, codeFocus, linkFocus, stepFocus, scrolling });
    if (screenshotDir) await page.screenshot({ path: path.join(screenshotDir, "interaction-focused.png"), fullPage: true });
    await page.close();
  } finally {
    await browser.close();
    fs.rmSync(temp, { recursive: true, force: true });
  }
  console.log(JSON.stringify({ checks: summary.length, failures, summary }, null, 2));
  process.exitCode = failures.length ? 1 : 0;
})().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
