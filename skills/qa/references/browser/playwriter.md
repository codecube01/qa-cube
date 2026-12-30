# Playwriter

The default browser tool: a Chrome extension plus a CLI (https://playwriter.dev) that runs Playwright code against the user's own
Chrome — their sign-ins, cookies and extensions — from a shell, in any harness. Read beside `../browser-techniques.md`
when the profile's `browser` is `playwriter`; this file holds what is true of this tool only. Measured on version 0.8.0.

## Install

```bash
npm i -g playwriter                              # the CLI; Node 18+
npx -y skills add https://playwriter.dev -g -y   # optional: Playwriter's own skill for the agent
```

plus the Playwriter extension from the Chrome Web Store, which the user installs and connects by clicking its icon once per browser.
`ffmpeg` on `PATH` only for screen recording.

## Preflight

`playwriter browser list` — the connected browsers with their keys (`install:Chrome:<id>` is the extension, `direct:9222` a debugging
port) and, in PROFILE, whether that Chrome profile is signed in. **`playwriter: command not found`** → the «Install» commands to the user;
do not launch the executor until `playwriter --version` answers. The profile's Browser section names which one holds the round's accounts.
**The list is empty, or the extension is not connected** («Waiting for extension to connect» that never ends) → ask the user to open
Chrome and click the Playwriter icon once; launch the executor only once a second `browser list` shows the key (mid-run:
below). Then one probe in a session of your own: open a tab, read its URL and title. The `playwriter --version` you read goes into the brief as part of
the build fingerprint — the CLI can change under a running round («Known failures»). An `is outdated (extension requires X)` notice
goes into the brief once, as a decision — the CLI is upgraded between rounds, with the user's go-ahead.

## Connect and pick the tab

A session per actor: `playwriter session new --tab-group qa-<task> [--browser <key>]` prints its id, then tips — take it by
`grep -oE '^(Session )?[0-9]+' | grep -oE '[0-9]+'` (0.11.0: `Session <N> created`), never `tail` (a tip line once cost a second session); every later call is
`playwriter -s <id> -e '<code>'` (or `-f <file>`, «Page scripts and their budget»). **One group per task, not per actor**: `<task>` is the tracker id in lower case (`qa-acme-412`), or
the session folder's name without its date — one string for every actor and round, given in the brief.
Sessions with one group name share one Chrome group (0.9.0) and keep their own `state`: actors stay apart by session id and the
marker below. `session list` shows the other sessions on the machine — the user's other work
included — never reset or deleted from a round. There is no default page: `state.page = await context.newPage()` opens a tab in the
session's group with no click, and `context.pages()` lists only the tabs of sessions sharing that group, never another group's — so a tab is kept in `state.page` or found by a marker
it carries (below). A call dropped after `newPage()` has usually opened the tab: look for its marker (set in that call) before opening another. On 0.13.0 a new session's `context.pages()` sees only orphaned tabs; reuse live tabs via `-s <owner>`.
Network listeners stop at the same boundary: `context.on('response')` never hears another group's tab; other tabs'
traffic is read server-side (access log by host and time). A round's tabs outlive it.

**Another actor's tab is reached through that actor's session, never by URL.** When the manager presses an irreversible step the
executor prepared, two actors' tabs may sit on the same URL, so the press goes through `-s <the executor's session id>` and its
`state.page`, in ONE call with its checks: the marker the executor planted in the page (`window.name`, naming the step — it survives a reload, below), the
identity oracle, and the interceptor's armed flag in `state` — any of them off, the call aborts before the click. The executor's
request therefore carries its session id, tab group, marker and the control's selector — or, for a step prepared as a function in
`state`, the line that calls it and prints its return value (below, «Page scripts and their budget»); for a step behind a dialog that
function opens, fills and checks it inside the call — a modal left open in a background tab can close by itself. Precedent: three irreversible submits went through this way.

## Page scripts and their budget

- The code in `-e` or `-f` is ordinary async Node with Playwright's `page`, `context` and a per-session `state`; its output is what it
  `console.log`s — under a «Console output:» header, **every line prefixed `[log] `**, so a shell parser strips the prefix before
  `json.loads`. A one-line snippet goes in single quotes (the shell leaves `$`, backticks and `\` alone); **anything longer goes into a
  file written by the Write tool at an absolute path and runs as `playwriter -s <id> --timeout <ms> -f <absolute path>`** — one plain line,
  because a command that wraps the code (`cd … &&`, `-e "$(cat f.js)"`, a multi-line `-e '…'`) stops on the harness's permission prompt
  (`../shell-pitfalls.md`, the entry on files the round produces). Precedent: a multi-line call held the round until approved
  by hand; with `-f` the rest ran unprompted.

  *And a function stored in `state` by an earlier call logs into that call, not the one that runs it* — its own `console.log` lines never
  reach a later call's output. A function prepared for another actor's call (the manager pressing a step the executor set up) returns its
  result, and the calling line prints the return value. Precedent: a stored step's unprinted dry run looked like nothing had happened.
- **One call has 10 s by default; `--timeout <ms>` raises it** (a wait up to 300 s passes in one call, the timeout
  20 s above it). Size the timeout per call instead of splitting a wait; a call that timed out has still run
  (`../browser-techniques.md`, «A call that timed out»).

  *And an action waits for an actionable target for the call's whole budget* — a disabled button, an SVG hover in a badge, a role
  name that differs, coordinates from before a layout shift: an action on a control you are not sure of carries `{timeout: 3000}`.
  Precedent: five calls in four rounds timed out on clicks that could never land.

  *And the harness's own shell call has a limit of its own*, which `--timeout` does not lift, so both are set above the wait; past the
  harness's ceiling no shell `timeout` holds the call, and the wait becomes polls (`../shell-pitfalls.md`, «A wait is a bounded poll in
  the FOREGROUND», its last rider). Precedent: a six-minute wait under `--timeout` went to the background at the shell's default.
- **The code runs with the cwd of the relay process, not of your session** — started by whichever project called
  Playwriter first, so a relative path in `-e` (a helper spawned with `child_process`, a file read with `fs`) resolves
  inside another project. Every path in page-script code is absolute. Precedent: a relative helper path resolved in a neighbouring
  project and cost a login link.

  *And `fs` reaches only where `session new` ran, `/tmp` and the OS temp folder* — elsewhere `EPERM`: a file for a page script goes
  into the project's secrets folder by absolute path, deleted after use. Each `-f` file imports `fs` itself; only `state` crosses files.
  Precedent: a cookie transfer hit both.
- **`state` lives on the Node side and survives navigation and reload; `window.*` of the page dies on reload as usual.** So `page.on(...)`
  loggers and CDP sessions persist across navigations, while an in-page `fetch` wrapper is reinstalled after each — by
  `page.addInitScript`, before the page's own code runs.

  *And they outlive the round*: a `page.on('response')` logger writing a file, a `setInterval` poller — removed at the round's end
  by the reference kept when it was attached (`state.onResp = …; page.on('response', state.onResp)` → `page.off('response',
  state.onResp)`, `clearInterval`), named in the result; the tabs stay open. Never `page.removeAllListeners(…)`: it strips
  Playwriter's own listeners too, whatever a brief says. Precedent: a logger kept writing 5 h past the round.

  *And an init script cannot be taken back*: a wrapper put in by `page.addInitScript` returns on every reload of the tab, the user's
  included. So the guard reads an on/off key in `sessionStorage` at each load from its first install, wraps nothing while the key is
  off, and is switched by the key, not by more scripts (the gating of `../browser-techniques.md`'s locale substitute): a disarm script
  returns too, and one that also clears the run's flags undoes every later re-arm in the same tab on each load. A guard already in
  without a key is disarmed by a SECOND init script restoring the saved original (`window.fetch = window.__origFetch`, XHR's too), and a
  later round in those tabs re-arms by a third, its brief saying so. Either way «off» is proven by a reload and `String(window.fetch)`
  reading `[native code]` — never by `window.fetch === window.__origFetch`, which can read `false` after a clean restore. Precedent:
  «remove the wrapper» found no removal; the disarm then met the next round, and a same-tab re-arm lost one measurement to it.
- **A secret captured only in the page reaches the profile's secrets source unprinted**: `fs.writeFileSync(<secrets path>, await
  page.evaluate(...), {mode: 0o600})` (`fs` from `await import('node:fs')`); a write the harness refuses for its shape → the page's
  `localStorage` under a named key, the route named in the result.
- `page.goto` has Playwright's own 10 s timeout, and on some sites `load` — even `domcontentloaded` — never arrives while the page has in
  fact opened. Navigate with `{waitUntil: 'commit'}`, then wait for what the scenario needs (a selector, `readyState !== 'loading'`).

## Screenshots

`await state.page.screenshot({path: '<absolute path>'})` writes a PNG there; `fullPage: true` for the whole page — not over clear-text secrets (`qa-manual.md`, «Recording»). The path is the session
folder's `screenshots/` with the candidate's name (`qa-manual.md`, «Recording»), absolute, never a guess. `screenshotWithAccessibilityLabels()` is for
your own eyes.
On high DPR with a wide viewport, `clip` at `scale: 'device'` comes back blank: shoot at `scale: 'css'`, then crop.

*And an element taller than the viewport* (a drawer, a long dialog) is cut at the window's edge by `locator.screenshot()`: scroll the
block into view and shoot a `clip` from its own `boundingBox()`. Precedent: a drawer's shot lost the very table under retest.

## Network

Playwright's own: `page.route(pattern, r => r.fulfill({...}))` substitutes a response to the page's `fetch` (on CLI 0.9.0 it DOES
reach `page.on('response')`, without server headers — mark your own); `page.on('request'|'response')` logs the page's traffic with bodies
on demand (`await r.text()`), never a route's rewrite (below);
`getCDPSession({page})` + `Network.enable` gives the debugging protocol's events. Unlike an in-page wrapper these see every request the
page makes, XHR and workers included, and survive navigation — a route goes on a loaded page and comes off (`page.unroute`) right after
the click it guards, before any `goto`/reload, as the fail-closed rule in `../browser-techniques.md` asks. A route comes off by its pattern (`page.unroute(p)`) or by the same
handler object; a predicate pattern and a handler match by reference — a fresh function removes nothing, the stub stays.

- **A route armed across a `goto` or reload can stall the page's own load, and while one is armed the HTTP cache is off**: a module
  request sits paused, the root stays empty with no `pageerror`, each reload re-downloads the bundle (rate limits). A read-only tab
  carries no route — its guard is an in-page wrapper by `page.addInitScript`, over `fetch` AND `XMLHttpRequest.prototype.open`/`send`
  where the bundle names `XMLHttpRequest` (a `fetch`-only wrapper misses XHR writes). Precedent: six rounds lost ~30 min each to an empty root.
- **A string `pattern` is a glob over the WHOLE URL, query included** — `**/path` misses `…/path?x=1`; match with a function on
  `new URL(u).pathname`. Precedent: a glob route on a GET with a query hit zero times.
- **The request log is not the wire.** A `FormData` with a file gives an empty `request.postData()`: read it with a read-only in-page
  `fetch` wrapper cloning the request (`req.clone().formData()`), **installed by `page.addInitScript` and a reload** — a wrapper over a
  global the client captured at init logs nothing; with no reload, the server's trace counts the files. Precedent: spies on a loaded
  form caught no upload; the backend's trace counted it.

  *And a body rewritten by `route.continue({postData})`* reaches the log as the page's ORIGINAL — what went out is the route
  handler's own journal. Precedent: a swapped id was logged as the real one.
- **WebSocket frames are logged from Node — `page.on('websocket')` with the socket's `framesent` / `framereceived` / `close`** — not by
  the in-page prototype patch of `../browser-techniques.md`, which dies with every navigation. It survives transitions and reloads and
  shows a subscription's whole life (`subscribe`, `complete`, the socket closing), which tells «this screen never subscribed» from «no
  event came»; it sees only sockets opened after it is attached — attach, then navigate into the screen. Precedent: a «status does not
  refresh» screen proved to hold no subscription.
- **`route.fetch()` from a route handler crashed the relay in extension mode** and dropped every session on the machine (1/1). Substitute with `route.fulfill` from a body you already hold, or with an in-page
  `fetch` wrapper. `route.continue()` for an hour did not.

## A step in the user's hands

`handoff({page, message, target})` — a card in the tab and a link for the chat (a password, a one-time code, a QR); a code fetched at
the press. Its watcher loops until the step's response is in a `state` logger (what it waits for: `../manual-brief.md`, «if a scenario
requires actions from the user mid-run», its rider on a step that resumes on a user action).

## Known failures

- **No output filter**: a query string, a cookie-shaped string and 6000 characters print whole — and so, unasked, does the full URL
  of a tab a click opens (the «New page opened» warning). The rule «Responses carry access» in `../browser-techniques.md` is the only
  guard; a link carrying a secret (a signed URL) is read off its `href`, never clicked open — that rule's check «inside the
  tab the link opens» is a question in the result here.

  *And `snapshot()` prints a secret the screen shows* (a 2FA key): read controls only there (`search: /button|textbox/`); a
  key to keep — «A secret captured only in the page». Precedent: a search for «alert» printed it.

  *And the output IS cut, at about 10 000 characters (0.9.0)*, silently: a population dump is written to a file from the page script
  and only its summary printed, or the tail is lost and the read repeated.
- **`context.cookies()` fails in extension mode (0.9.0)** (`No tab found`) — read per page: `getCDPSession({page})` +
  `Network.getCookies({urls})`, into a file, never printed. Writes one cookie at a time — `Network.deleteCookies({name, domain, path})`,
  `Network.setCookie` with attributes copied from the replaced cookie — never `context.clearCookies`/`addCookies`: in the user's
  profile a missed filter clears every site, unrestorably. Same call: an unrelated domain's cookie count before = after.
- **`page.setViewportSize` sticks (0.9.0)**: later resizes ignored, frames cropped — a narrow window goes over CDP
  (`Emulation.setDeviceMetricsOverride` / `clear…`), frames by `Page.captureScreenshot`.
- **Locale and time-zone overrides are refused (0.11.0)** — the locale goes into the page (`../browser-techniques.md`, «Independence
  from the browser's locale»).
- **Meta shortcuts never reach the page on macOS (extension mode)**: `ControlOrMeta+a` appends, `Meta+V` pastes nothing. Replace a
  value by `locator.fill(…)`, read it back; paste by CDP `Input.dispatchKeyEvent`, `commands:['paste']`.
- **Every session shares the one browser, so a tab can be closed from outside** — by another session's code, an extension or a person —
  and only on some pages. The sign is a `close` event you did not cause; prove it with a control URL in the same tab (another page of
  the site stays open). Other sessions are not touched; the page is read from INSIDE: `page.addInitScript` takes the reading at
  `DOMContentLoaded` and hands it to Node by `page.exposeBinding`, the network logger in `state` outliving the tab — named so in the
  result. Precedent: login-page tabs closed 0.4–0.9 s after every load; readings from inside
  closed every requirement.

  *And where the closing page is the one an ENTRY goes through* (a sign-in form the login helper sends from), the auth requests go
  from a same-origin page that does not boot the app (`../browser-techniques.md`, «A session is observed without the application» —
  for an entry any JSON GET serves, the logout endpoint too while there is no session to lose) and the one-time link opens in a fresh
  tab; each attempt through the closing page may have spent a rate-limited link. Precedent: three logins died on the sign-in page; from the logout endpoint's JSON page the helper entered at once.
- **A CLI of another version than the running relay restarts the relay and drops EVERY session on the machine.** The call prints
  `CDP relay server version mismatch (server: X, client: Y), restarting...`, then every session id answers `Session <id> not
  found`; the tabs survive in Chrome. The mismatch is against the RELAY, not the extension: read the running relay's version off its process
  first — a CLI at that version restarts nothing. A restart is dated in the result as the tool's incident. The executor opens a new
  session and finds its tabs by a marker in the page, never by position or title: `window.name` survives a reload, `window.__x` does not. Precedent: a mid-round upgrade; the round went on by such a marker.

  *And the same loss arrives without the version message* — a call returns `Target page, context or browser has been closed` (or
  «Page closed … for state.page», «not connected»), its `state` handles dead while `context.pages()` still lists the tabs: re-bind
  `state.page` by the marker (it may show `about:blank`) and read the state reached; its guards are re-armed — the old `page.on`
  handler `off` first (it outlives the handle: records double) — proven by one blocked
  probe before the next click; the gap is «observed after the event», never replayed as
  live. Precedent: a call hung 27 min; its handles died, its three marked tabs lived on. `browser list` empty past the brief's «N attempts» → the user clicks the extension's icon, then re-bind.

  *And where it drops every few seconds all round* (the relay log repeats `Target inventory timeout`), a chain of timed steps runs INSIDE the page:
  a same-origin page that itself never navigates holds the app in an `iframe`, journals to `sessionStorage`, keeps its timers in a Worker;
  a short-lived carrier is created only once the tab answers. Other calls are short and IDEMPOTENT («open unless open», never «click N times»), arguments in the script file, `state.page`
  read at run time, results saved per measurement. Precedent: two carriers were lost to drops before that.
- **Whether its tab is `visible` between calls differs from round to round** (0.13.0: in some it stayed so behind another tab, in one it
  was `visible` only while a call ran) — read it by an in-page `visibilitychange` log across the gap between two calls, before planning on
  either. Visible only during calls → a renewal or an expiry that needs a visible tab is watched inside ONE long call, and the
  return-to-the-tab half comes from the gap itself. Visible throughout → the return half goes by substitution
  (`../browser-techniques.md`, «The hidden tab»), the throttling half is «not covered», a human step.

  *And where several sites each need a long wait, one call polls their tabs side by side*, when each reads `visible` in it — one wait
  instead of one per site; past the harness's ceiling the call starts in the background and logs to a file (`../shell-pitfalls.md`,
  «A wait is a bounded poll in the FOREGROUND», its last rider). Precedent: two sites' tabs stayed visible in one call for 20 minutes.
- **Files cross the extension badly both ways**: `setInputFiles(<path>)` hangs to the timeout — pass `{name, mimeType, buffer}`,
  clearing a selected file through the form first where it hides the input; `download.saveAs()` fails (`ENOENT`) — take
  the file from the browser's download folder by time, and hash it there. Nothing new under a visible name → `ls -lat` the folder, no
  mask: the file may sit there as a hidden temporary one (`.com.google.Chrome.*`) that never gets its name — not a blocked download; content and
  requested name are then judged at the source (`../browser-techniques.md`, «Downloads»), the name on disk is a human step. A multi-megabyte buffer takes seconds: a minute's
  timeout; after a tool error the product's file list is read first (`../browser-techniques.md`, «A call that timed out»).

  *And a file cannot be DRAGGED in*: a trusted drag is refused (`Not allowed`), a synthetic `drop` never fills
  `input[type=file]` — a drag scenario is a human step or «not covered». Precedent: four briefed drag checks were lost.
- Controlled tabs show an automation banner — a top-edge layout check accounts for it.
- `snapshot()` diffs against its previous call — an empty diff is «nothing changed», not «nothing there»; on a page that rewrites its
  address (`replaceState`) it throws «Page navigated…»: use `evaluate`.
