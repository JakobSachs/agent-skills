// Modified from mitsuhiko/agent-stuff at 0865c84. See ../../README.md for the changes.

import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { createServer } from "node:net";
import { once } from "node:events";
import test from "node:test";
import { findListenerPids, findSkillBrowser, parseBrowserProcesses } from "./browser-processes.js";

const dir = "/tmp/skill profile";

test("finds profile owners across ports, excluding helpers and other profiles", () => {
  const output = `
  10 /Applications/Google Chrome --user-data-dir=${dir} --remote-debugging-port=9222 --headless
  11 /Applications/Google Chrome --remote-debugging-port=9333 --user-data-dir=${dir}
  12 /Applications/Google Chrome Helper --type=renderer --user-data-dir=${dir} --remote-debugging-port=9222
  13 /Applications/Google Chrome --user-data-dir=${dir}-other --remote-debugging-port=9222
  14 /Applications/Google Chrome
  15 /Applications/Google Chrome --user-data-dir=${dir}
`;
  assert.deepEqual(parseBrowserProcesses(output, [dir]), [
    { pid: 10, port: 9222, userDataDir: dir },
    { pid: 11, port: 9333, userDataDir: dir },
    { pid: 15, port: null, userDataDir: dir },
  ]);
});

test("handles empty process list", () => {
  assert.deepEqual(parseBrowserProcesses("", [dir]), []);
});

function startProcess(script, port) {
  return spawn(
    process.execPath,
    ["-e", script, "x", "--", `--user-data-dir=${dir}`, `--remote-debugging-port=${port}`],
    { stdio: ["ignore", "pipe", "inherit"] },
  );
}

test("rejects a listener whose process doesn't use the skill profile", async (t) => {
  const server = createServer().listen(0, "127.0.0.1");
  t.after(() => server.close());
  await once(server, "listening");
  const { port } = server.address();
  assert.deepEqual(findListenerPids(port), [process.pid]);
  assert.equal(findSkillBrowser(port, dir), null);

  const decoy = startProcess("console.log('ready'); setInterval(() => {}, 1000)", port);
  t.after(() => decoy.kill());
  await once(decoy.stdout, "data");
  assert.equal(findSkillBrowser(port, dir), null);
});

test("accepts the process that uses the skill profile and owns the port", async (t) => {
  const probe = createServer().listen(0, "127.0.0.1");
  await once(probe, "listening");
  const { port } = probe.address();
  probe.close();
  await once(probe, "close");

  const owner = startProcess(
    `require("net").createServer().listen(${port}, "127.0.0.1", () => console.log("ready"))`,
    port,
  );
  t.after(() => owner.kill());
  await once(owner.stdout, "data");
  assert.equal(findSkillBrowser(port, dir)?.pid, owner.pid);
  assert.equal(findSkillBrowser(port, `${dir}-other`), null);
});
