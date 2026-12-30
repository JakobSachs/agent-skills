# Browser setup and other commands

Run these from the skill's directory, not from `references/`.

## Choosing a browser

By default, `start.js` only finds Chrome and Chromium in the macOS Applications folder. On Linux, or for another build, set `BROWSER_BIN` to the executable. Playwright's headless shell works for headless use:

```sh
export BROWSER_BIN=/path/to/chrome-headless-shell
```

## Other commands

- `./scripts/emulate.js iphone-14` applies a phone's screen and user agent to later commands. Reload the page afterwards. It persists across sessions until `--reset`. `--list` shows the devices. `screenshot.js --device iphone-14` emulates for one image.
- `./scripts/dismiss-cookies.js --reject` closes cookie banners. Without `--reject` it accepts them.
- `./scripts/pick.js "Click the submit button"` asks the user to select an element in a visible window.
- `./scripts/logs-tail.js` prints the latest page's console messages, errors and requests. `--follow` keeps watching.
- `./scripts/net-summary.js` counts responses by status and lists up to ten failed requests.
