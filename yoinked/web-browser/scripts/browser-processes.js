// Modified from mitsuhiko/agent-stuff at 0865c84. See ../../README.md for the changes.

import { execFileSync } from "node:child_process";
import { homedir } from "node:os";
import { join } from "node:path";

export const SKILL_PROFILE = join(
  process.env.HOME || homedir(),
  ".cache",
  "agent-web",
  "browser",
  "fresh-profile",
);

// Inspect the processes themselves: state.json can be stale or overwritten by
// another launch, and the debugging port does not identify a profile owner.
export function parseBrowserProcesses(output, userDataDirs) {
  return output.split("\n").flatMap((line) => {
    const match = line.trim().match(/^(\d+)\s+(.+)$/);
    if (!match) return [];
    const [, pid, command] = match;
    if (/(?:^|\s)--type=/.test(command)) return [];
    const userDataDir = userDataDirs.find((dir) => {
      const flag = `--user-data-dir=${dir}`;
      const index = command.indexOf(flag);
      return index > 0 && /\s/.test(command[index - 1]) &&
        (index + flag.length === command.length || /\s/.test(command[index + flag.length]));
    });
    if (!userDataDir) return [];
    const port = command.match(/(?:^|\s)--remote-debugging-port=(\d+)(?:\s|$)/);
    return [{ pid: Number(pid), port: port ? Number(port[1]) : null, userDataDir }];
  });
}

export function findBrowserProcesses(userDataDirs) {
  // Fail closed if process inspection fails.
  return parseBrowserProcesses(
    execFileSync("ps", ["-axo", "pid=,command="], { encoding: "utf8" }),
    userDataDirs,
  );
}

function runIfInstalled(command, args) {
  try {
    return execFileSync(command, args, {
      encoding: "utf8",
      stdio: ["ignore", "pipe", "ignore"],
    });
  } catch (error) {
    if (error.code === "ENOENT") return null;
    if (error.status === 1) return error.stdout || "";
    throw error;
  }
}

export function findListenerPids(port) {
  const lsof = runIfInstalled("lsof", [
    "-nPw", "-a", `-iTCP@127.0.0.1:${port}`, "-sTCP:LISTEN", "-Fp",
  ]);
  if (lsof !== null) {
    return [...lsof.matchAll(/^p(\d+)$/gm)].map((match) => Number(match[1]));
  }
  const ss = runIfInstalled("ss", ["-Hltnp", "src", `127.0.0.1:${port}`]);
  if (ss !== null) {
    return [...ss.matchAll(/\bpid=(\d+)/g)].map((match) => Number(match[1]));
  }
  throw new Error("Install lsof or ss, which are needed to check who owns the debugging port");
}

export function findSkillBrowser(port, userDataDir = SKILL_PROFILE) {
  const candidates = findBrowserProcesses([userDataDir]).filter(
    (browser) => browser.port === port,
  );
  if (candidates.length === 0) return null;
  const listeners = findListenerPids(port);
  return candidates.find((browser) => listeners.includes(browser.pid)) ?? null;
}
