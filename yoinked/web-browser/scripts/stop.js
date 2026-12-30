#!/usr/bin/env node
// Modified from mitsuhiko/agent-stuff at 0865c84. See ../../README.md for the changes.

import { findBrowserProcesses, SKILL_PROFILE } from "./browser-processes.js";
import { connect } from "./cdp.js";

const args = process.argv.slice(2);
if (args.some((arg) => arg !== "--all")) {
  console.error("Usage: stop.js [--all]");
  console.error("Stops the skill browser on BROWSER_DEBUG_PORT (default 9222).");
  console.error("--all stops skill browsers on every port, including headed ones.");
  process.exit(1);
}
const port = Number(process.env.BROWSER_DEBUG_PORT || 9222);
if (!Number.isInteger(port) || port < 1 || port > 65535) {
  console.error("✗ Invalid BROWSER_DEBUG_PORT (expected 1-65535)");
  process.exit(1);
}
const dirs = [SKILL_PROFILE];
const browsers = findBrowserProcesses(dirs).filter(
  (browser) => args.includes("--all") || browser.port === port,
);
if (!browsers.length) {
  console.log("✓ No matching skill browser is running");
  process.exit(0);
}

let failed = false;
for (const browser of browsers) {
  try {
    const cdp = await connect(5000, browser.port);
    const closed = new Promise((resolve) => cdp.ws.once("close", resolve));
    await Promise.race([cdp.send("Browser.close"), closed]);
  } catch (error) {
    failed = true;
    console.error(`✗ Could not close PID ${browser.pid}: ${error.message}`);
  }
}
if (failed) process.exit(1);

for (let i = 0; i < 40; i++) {
  const remaining = findBrowserProcesses(dirs).filter((current) =>
    browsers.some((browser) => browser.pid === current.pid));
  if (!remaining.length) {
    console.log("✓ Skill browser stopped; cached profile preserved");
    process.exit(0);
  }
  await new Promise((resolve) => setTimeout(resolve, 250));
}
console.error("✗ Browser has not exited yet. Not forcing shutdown to avoid profile corruption.");
process.exit(1);
