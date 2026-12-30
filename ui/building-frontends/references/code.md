# Code decisions

## State
- Give each piece of state one obvious owner. Compute derived values instead of storing copies. An effect or watcher that copies state into other state usually marks a missing owner.
- Model states so impossible ones can't be written. Use the data library's own states where it has them, and keep usable data visible during a refresh or after one fails.
- Make state global only when distant parts of the app need it. Keep server data distinct from local UI state.
- Put what someone would reload, go back to or share, such as the selected item, a search or a page, in the URL.

## Async
- Handle loading, empty, failed and success. A failed mutation must reach the user, not only `console.error`.
- Prevent accidental duplicate submissions. Disabling a button doesn't make a retry after a timeout safe.
- Match timeouts to the operation. An upload or long job needs more than a lookup, and a client timeout doesn't stop the server.
- A slow earlier response must not overwrite a newer one.
- Run independent requests concurrently.
- Keep one recognizable way to fetch, cache and report errors. Enforce permissions on the server for every protected operation. Client checks only shape the UI.
- Validate untrusted data where it enters. A type annotation on a response checks nothing.
- Contain failures so one broken widget doesn't take down the page.

## Browser
- Links navigate, buttons act, and forms are `<form>` elements with a submit button. A clickable `div` loses keyboard and screen-reader behavior.
- Use semantic elements before ARIA. Label every input, keep focus visible and manage focus in dialogs.
- Lay out with flow, flexbox and grid. Question magic pixel values, escalating `z-index` and `!important`.

## Structure
- Both thousand-line pages and layers of trivial wrappers hide the data flow.
- Keep business rules out of rendering code. Extract a shared abstraction once real callers need it.
- Don't add memoization or other optimizations without a measured problem. Do check heavy dependencies, very large lists and image and font sizes.
- Test important user flows and integration boundaries through behavior. Heavy mocking just to render a component points at tangled ownership.

## Framework notes
- React: derive during render. Use effects only to synchronize with something outside React, and clean them up.
- Solid: check the major version first. Keep props intact and read reactive values in JSX, memos or an effect's tracking function. Event handlers may read current values. In Solid 2, put side effects in `createEffect`'s second function and don't write signals while deriving.
