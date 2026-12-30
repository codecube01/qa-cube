# Changelog

All notable changes to qa-cube are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the versions are the ones in
`.claude-plugin/plugin.json` — that field, not a git tag, is what `claude plugin update`
reads. A release tag `vX.Y.Z` must always match it.

Patch versions are bumped on `dev` by the retro step of a session whenever the engine is
edited, so not every version becomes a release: a release is a merge into `main`, and its
section gathers everything since the previous one.

## [Unreleased]

## [0.20.10] — 2026-12-30

### Added

- planning, report: a finding whose mechanism spans the client and the server is re-read, after a build swap, in the half the swap moved before
  it is called «still there» — in the report and in an issue file alike; the unchanged half confirms nothing.
- SKILL: a third manager exception — a step that needs the user's hands in real time is run by the manager with them, written into
  `<N>-manual-notes.md` and cited like a result; the brief's pause protocol and planning send such a step there.
- planning: a human action the product times (a signature the page waits on, an expiring code) is asked as «act at once, describe afterwards».
- manual-brief: a manager writing to the environment in parallel with an executor signs with a key the executor does not send from, or the key is named as shared with a nonce check before each send.
- api-techniques: a two-leg burst from the shell is held on one HTTP/2 connection (`curl --http2 --parallel`, no `--parallel-immediate`), `num_connects` checked per burst.
- playwriter: a step in the user's hands — `handoff`; its wait, keyed to the step's response rather than «Done», is manual-brief's watcher rule. A snapshot of a screen that shows a secret reads only its controls.
- executor: what a confirmation screen announces is committed once on an own entity before it is written as a finding.
- manual-brief: substeps that edit one carrier each write the full set of compared fields, with the baseline restored between scenarios.
- manual-brief: the gate of an irreversible step that uses up a carrier also reads whether the measurement it feeds is still possible; an interrupted series of presses can be finished.
- report: a closure measured on a sibling screen that shows the same element says «not reproduced there»; the finding stays open for the entry it names.
- shell-pitfalls: a helper subagent with a shell (recon, audit, lookup) gets the secrets files it may not print, and the sanctioned lookup, in its prompt.
- shell-pitfalls: a poll that meets a status in neither known set ends into a bounded read series, not a verdict.
- planning: a selection or ordering rule whose every measurement is won by a candidate an open analyst question contests gets one measurement without that candidate.
- **the project profile, contract version 8**: three sections every profile has — «Permissions» (eight classes of action, `do` / `ask` / `never`
  with a limit and the environments it holds on; missing → `ask`), «Out of scope for good», «Settled — do not ask». `/qa-setup` asks about them in one table.
- one permission message after the plan is reviewed carries every permission it needs, numbered and priced; a `do` action is only stated at preflight.
- the delivery gate: every «Not covered» row of the report says who it waits for (`user`, `external`); a row the session can close itself (`self`)
  is run first, and `check_session.py` fails the report until it is.
- the executors no longer change a shared setting or write to the TMS on their own judgment: the brief's «Permissions» line decides.
- planning: the merge request's description is read at step 1; «role A grants access» is proven by an account with role A alone; a rule about a field is
  a matrix over the operations that write it; two linked fields are made different before an edit of one is measured.
- api-techniques: a filter is believed after a value that matches nothing returns nothing; a screen drawn during a `429` proves nothing.
- executor: an unchanged `updated_at` no longer counts as proof that an entity was not touched.
- manual-brief: «no such log line / letter» counts only beside a neighbour found by the same query.
- browser-techniques: a hidden tab and a tab's time zone are handled through CDP emulation where the tool has it.
- report: a side finding of the two top priorities is raised to the verdict line. The automator's test fails, not skips, without data.
- shell pitfalls: a helper that switches a shared setting raises instead of exiting below its restore, and the rollback is rehearsed
  on a stub.
- shell pitfalls: every `curl` is bounded by `--connect-timeout` and `--max-time`; a dead tunnel stays silent instead of refusing.
- planning, a scenario sensitive to cost: a granted budget is not the supplier's remaining quota — read it at preflight, or run the paid
  scenarios by importance; the brief template has a slot for it, and manual-brief's «cheap repeats first» yields to it.
- planning, a server guard hidden behind the client: under a substituted read a form that saves the whole record is not edited or saved —
  the substituted value would be stored.
- planning and report: a requirement that forbids an outcome is measured on every path to it, other roles' controls included; until then
  its verdict is `partial`.
- planning, recon of a frontend feature: one required «everywhere» a component opens is planned per branch of the component, not only
  per entry point.
- the brief template's pause protocol: the path that decides the verdict is asked alone, its substitute only after it failed.
- planning, the gate before an irreversible step: a precondition the product shows from its own copy of another system's data is read at
  the system that enforces it.
- browser-techniques, the network section: a lost connection is made by switching the tab's network off, not by a mock, and the recovery
  of every failed control is measured after it returns.
- manual-brief, the build's fingerprint: it is also a stop condition in the gate of every irreversible press; the brief template's
  «Who presses» line says it.
- manual-brief, the «Fixture» column: an expectation that names a neighbouring row needs a carrier and neighbours that all
  differ in the list's sort key, or the list re-read after the change.
- manual-brief, «A retest round»: an earlier round's mutating script is read before a retest brief calls it ready — one-time ids, relative paths,
  borrowed state, the place of its restore step.
- manual-brief, a gate step: a condition on a later step names what it protects from and the move when the earlier step returned
  nothing; the brief template's line says it.
- manual-brief, «What a recon fact may claim»: «this step costs nothing» is read off every past record of the step's kind, not
  off a page of them; the brief template's «negative» kind says it.
- report, «What not covered is allowed to claim»: an uncovered path sharing its mechanism with a measured one is weighed by the difference
  no passed run carried; a new consequence of a filed finding goes into its registry row in the same pass.
- the brief template, «Pause protocol»: a slot for where the user finds an approval window that does not surface by itself, and which older
  request to reject first.
- manual-brief, «While the executor is running»: another person working on the round's carriers makes the executor wait for a quiet
  window with a ceiling, not end the round; the brief template has a slot for it.
- planning, a past «always / never» finding: a setup step the plan skips because a past finding makes it unnecessary is checked
  against the finding's newest dated mention before the skip enters the plan.
- shell-pitfalls, secrets: a helper's request log is masked in the parsed object — a pattern over the raw text stops at an escaped
  ampersand and leaves the signature of a signed link in the log.
- manual-brief, a sanctioned probe shaped as a timed burst: a branch that rests on a grade a third party assigns at run time is gated
  on that grade before the first paid press; a forbidding grade swaps the carrier, one budget unit is reserved for the draw.
- planning, «Before a requirement is planned as not covered»: access to another environment is requested together with the question whether
  the fix is deployed there.
- session-folder, «A `waiting` round»: a wait with no date behind a measured part closes the round with its report; the rest is the next round.
- manual-brief, the acting identity: a read on a screen gated by a permission of its own takes its role from that permission list,
  like a mutating row.
- manual-brief, the build's fingerprint: a fingerprint that changes mid-round is followed by a diff of the two artifacts for what the
  round measures, which decides whether passed scenarios stand or run again; the brief template's fingerprint slot says it.
- browser-techniques, patching a response: a non-zero substitution counter is no proof; the value the screen renders is.
- planning, the main run and its control: a synthetic input reused from an earlier round has its extras neutralised before a
  metered attempt.
- report, «Wording a finding»: a state the round set by a lever is named by the lever, not by the natural event its status is called after.
- planning, the gate before an irreversible step: an input meant to be refused by a downstream component is chosen by that component's
  published schema for the exact field, then rehearsed through every component on its way, the product's own entry point included.
- report, «Is this a finding at all»: a quoted clause is read with the operation its section describes; another path → a requirements gap.
- manual-brief, the sanctioned probe: every condition of the user's permission is a stop in the gate's code, and each paid unit
  is matched to the verdict only it can move before its price is put to the user; a packaged step's latch closes before the request
  leaves, not on success; the brief template's block has a place for all three.
- planning, recon: a requirement that a check or a warning stands before every action of a kind takes its population from the
  operations that perform the action, not from the call sites of the check.
- browser-techniques, the fail-closed wrapper: the body is parsed as JSON before the operation is matched — a pattern on the raw
  text passes a query that opens with a line break.
- automation, the decision: an option that rebuilds an existing test names the asserts it gives up, and a neighbour is said to
  cover them only after its asserts are read.
- planning, scenario shapes: a requirement of the form «the same for the second entity» has its cheap read-only scenarios
  planned on both entities.
- the manual brief's pause protocol: a form prepared for the user's click is checked against the values the product serves
  and for its own error messages before the request goes out.
- browser-techniques, the client cache: a list restored by «Back» may send no request — the kept filter is proven by row ids,
  the total and the variables of the next page's request; `pushState` is never used before a «Back» check, since it erases the
  router's position.
- playwriter, files: a file cannot be dragged into a drop zone through the extension (trusted drag refused, synthetic drop
  never fills a file input) — a drag scenario is a human step or «not covered» in the brief; a large file gets a minute's
  timeout and the product's file list is read back after any tool error.
- planning, the gate protecting other objects: its reads run once at preflight, so a gate phrased by class is rephrased
  before the brief, not fired in the run.
- planning, a round changing its own fixture: a scenario that decides on a shared fixture inside the round gets its own
  fixture or runs last on it, and a metered plan counts the undecided fixtures.
- manual-brief, «Expendables»: a scenario expected to cost nothing of a paid budget is named with its reserve, and the stop
  rule says whether it runs after the budget is spent.
- manual-brief, preflight: where the product routes the round's operations among candidates, the recon lists other people's
  candidates too, with their dates; a foreign one is routed around or its side effects budgeted and its owner named.
- report, «Is this a finding at all»: a task that fixes a known defect's mechanism going forward — the known id is judged on
  the mechanism, records damaged before the fix are a requirements gap with an id of their own.
- qa-manual, autonomy rules: a blocker resting on a project file's contents is written only after re-reading the file during
  the run, its `grep` quoted in the result.
- browser-techniques, the delayed-response race: a dialog that copies the screen's data at the click is opened once with
  the screen's read held back.
- manual-brief, «WHICH object takes the mutation»: «can serve» also reads the bundle's condition for offering the sanctioned
  action against the named object's state; a mismatch puts a spare object into the same question.
- playwriter: whether a tab stays visible between calls differs from round to round and is read at the start, not assumed; where it
  stays visible, the return half is substituted, the throttling half goes to «not covered»; one long call can watch tabs of several
  sites at once, so parallel waits cost one wait.
- browser-techniques: a timed action that the app's tabs share through storage is forced in the observed tab by substituting the read.
- manual-brief, «Set the retest of a finding on substituted responses»: a substitution meant to outlast the client's retries ends by a clock or
  a switch, not after a number of reads taken from the bundle; a substituted body the brief writes (and its template slot) gives the values
  only, the shape (type markers, fragment fields) comes from the client's own intercepted operation at run time.
- planning, «What arrived WITH the fix»: where a fix tightens what an input accepts, a value saved before it is copied from the product's own
  screens and fed back to that input.
- check_session, manual-brief «Accepting the result» and the brief's «Deliverable» slot: every registered finding the brief names gets a
  line in the manual result — reproduces / fixed / not looked at; the checker names the missing ones.
- planning, recon: a requirement about every page takes its population from the routes, the views without a route and the shared component's
  call sites, each view opened under the role that has its action controls.
- planning, «Claims in the task description»: a branch promised only by the developer's description of the fix gets its own row and never
  tightens the requirement's `pass` condition; a fix extended to a neighbouring kind of object is judged by that kind's own clause.
- report, the first bold sentence: «missing from a form» is proven on the form filled in up to its submit, or by the served bundle.
- manual-brief, the retest verdict (and its template slot): a finding that offered several ways out is closed by any one of them; what
  the other would have added is a question for the analyst, not a `partial`.
- check_session lists cited PNG screenshots that are almost one flat colour, and qa-manual opens the file that stays after its last crop.
- planning, «FLIPS A SETTING»: a refusal after a setting is lowered or removed counts only when the previous value, already in force, would
  have allowed the operation.
- browser/playwriter, «Connect and pick the tab»: a call dropped after `newPage()` is retried by looking for the tab's marker first.
- automation, «A merge reuses the host's setup»: a test that reaches the feature only through a temporary swap in the product is not offered
  as a host; the test creates its carrier directly.
- browser/playwriter, a channel that drops every few seconds: a chain of timed steps runs inside the page, in an `iframe` held by a
  same-origin page that itself never navigates. browser-techniques: an overlap is looked for apart from clipping; `sips` crops from the centre at offset `0 0`.
- planning, «Before a requirement is planned as "not covered"»: before a paid carrier or a wait on a third party, the whole population is
  scanned for the needed state by a grouping, a neighbouring subject kind included; a wait is offered with its cadence and «no guarantee».
- planning, «Borrowing an object»: an object is borrowed for a probe only when the probe succeeding would be harmless and undoable without
  its owner; otherwise a spare one, and the start question prices both outcomes. The same condition now
  stands in executor (a guard checked on someone else's entity) and manual-brief (a negative that needs someone else's entity).
- report, «Setting the priority»: damage that rests on a service the test environment shares is rated after production's wiring is looked up.
  A priority moved in a retest with the behaviour unchanged names the measurement that moved it and what would move it back.
- report, «What "not covered" is allowed to claim»: «worked on <date>» in an uncovered row is read off that round's own result file.
- manual-brief, the build's fingerprint (and its template slot): where an answer names the build that served it, the helper prints it
  beside every answer.
- planning, «Overlapping operations»: a race its developer has already re-checked is planned from the phase their calls did not reach, read
  off the log; a burst aimed by the trigger's lag hits that phase only when the lag's spread and one call's latency are shorter than
  the phase, otherwise density or «not reachable from outside», and no attempt is voided wholesale.
- preflight run, «Nobody answers»: a scenario the round can close with levers it may move and restore itself goes into the plan, not onto
  the card as a question.
- planning, the requirement split by «and»: a line that says to look at what happens on a failure gets a step that causes the failure, or
  a «not covered» row written together with the plan.
- report, «Wording a finding»: how long a state lasted is the distance between two timestamps in the evidence, not the polling step.
- planning, «Requirements about filters, search and sorting»: the records a filter should return are picked by the raw field it compares,
  not by the column, which may show a fallback value; a range filter is run with each bound alone and with a bound cleared; a filter
  kept across navigation is judged by the request and the total, not by its chip.
- planning, the fallback table for expendable artifacts: a fallback that gives up a requirement names the free step that makes the same
  carrier fit first, and the cleanup of a paid carrier waits for it.
- planning, «The gate before an irreversible step»: a process that spawns its steps one by one counts as stopped only after everything it
  spawned has been re-read past its terminal status.
- manual-brief, «Accepting the result»: what the manager measures at acceptance is written into the result file before the report cites it.
- planning, «Dating the build»: a build that arrived before the team could read the round's findings is no retest trigger; the next
  round takes the «not covered» lines only and asks for the paid steps those lines need.
- planning, «Before a requirement is planned as "not covered"»: a requirement left out only to keep the round small stays in the
  plan unless the user drops it — a priced line in a start question already being asked; the plan's «Out of scope» slot quotes that answer.
- planning, the stuck-state family: a delayed operation the system closes early is watched past its original due moment by its effect,
  with the closing condition put back.
- planning, «Before a requirement is planned as "not covered"»: a requirement about the code (tests added, a path removed) is the
  manager's read at the served build's tag and its pipeline's job log, not an «unobservable» row.
- manual-brief, «An orchestrator step reported COMPLETED»: work done by a third party is judged by the status inside its answer, not by
  an accepted call, a callback's arrival or the product's own «completed»; report, «the other side changed state», reads a signal the same way.
- manual-brief, the rehearsal of a package, and the «Who presses» slot: a form's required fields are read with its switches in the final position;
  a gate that re-checks state between steps is rehearsed across a step boundary.
- manual-task template, «Deliverable»: a «Candidates from» slot — a round split across several executors numbers its candidates on from the
  last one; qa-manual never overwrites a screenshot already in `screenshots/`.
- shell-pitfalls, helpers: two files never differ by case alone — on a case-folding disk a redirect between them appends a file to itself.
- browser-techniques, icon-only controls: a drag selection in a clickable row ends in a click and opens the record; it is done on
  a row of the round's own.
- browser-techniques, component-library interaction: «this option cannot be selected» holds only beside a control — the
  same method selecting an enabled option of the same list in the same call.
- report, «A finding about TEXT THE USER SEES»: a server refusal that answers with a bare code is looked up in the served client before
  its clarity is rated; mapped, the message is judged, not the code.
- report, «"Not covered — no access to X" is a claim about a fact»: an anonymous refusal or a truncated credential listing is no
  proof of no access; the try is the authenticated tool's query for that host.
- preflight-run, «The continuation»: besides «Entry state», every window the brief counts up to «now» (log slices, nights, «the latest»
  fixture, bounded counts) is moved to the launch time.
- planning, «The order of the server-side checks»: required-field checks listed without their message type are mapped to the type
  that carries each field before the brief writes a probe body.
- automation, «The decision» and «The brief»: with no manual round the run's price takes one operation's duration from the host test's
  own recent step timings on the priced channel, not from the helpers' constants; a negative control of a step deep in a long host
  test runs in the short form (the step copied to the method's head, then an early return).
- manual-brief, «A state created by preflight»: the browser instance is one where no other live round of the project has a session, not
  merely one already logged in; in a shared instance a sign-in entry that forces no prompt is not navigated to, the round's identity goes
  in by cookie transfer.
- browser/playwriter: page-script `fs` reaches only the session's allowed directories and is imported per `-f` file; cookies are
  written and deleted one at a time over CDP, never by `context.clearCookies`/`addCookies` on the user's profile. The session's network
  listeners, like `context.pages()`, never see another tab group — other tabs' traffic is read from the server's access log.
- SKILL.md «Red flags»: an executor that stopped on a timer with a PENDING line leaves the round `waiting`, set in the same turn the
  continuation is scheduled.
- check_session `--passport` (and so the Claude Code hook on every write of `0-session.md`): a `waiting` status needs its
  `(<what for>)`, and every clock time in it is a full moment `YYYY-MM-DD HH:MM ±HH:MM`. session-folder, «A `waiting` round», and the hook's description say so.
- preflight-run, «The finale: the card»: where one layer of the task's own fix is absent from the served build, the `❗` line offers
  «run the deployed layer only» beside «run all» and «wait», and the brief marks each row's layer and each irreversible step's channel so that answer is a cut; the file gains a «Contents» index.
- templates/4-automator-task: a scenario or branch that runs only if a fact the run will measure holds carries «only if <fact>» in
  its own row of «What to automate», not in a facts section above the table.
- session-folder, «Continuing a session»: a residual round — one «not covered» line is the whole scope; its «needed» is the
  scenario verbatim, no new plan file, one catalogue reviewer; so the delivery's «needed» slot (SKILL.md, 6.5) names the measurement too.
- planning, «The oracle is DEGENERATE on live data»: a check that a per-row attribute is DISPLAYED (author, owner) needs at least two rows with non-empty,
  different values; on blank or shared fixtures a value taken from the wrong row reads as correct.
- manual-brief, «What a recon fact may claim»: a value read off the bundle (a page size, a limit, a timeout) belongs to the product
  only where it sits in the product's own code — inside a bundled library it is that library's default; the brief writes it as a hypothesis.
- manual-brief, browser-profile egress entry: an address the round writes into an allow-list (a key's allowed networks) is measured
  as the environment records the caller, never by a public IP echo.
- executor, «A run that resumes after a gap»: a state that must HOLD through a window is witnessed by the same background journal; «the
  whole window» is claimed only for the span the journal covers, earlier reads are named as points.
- planning, scenario shapes: an observation waiting for an event the round does not trigger is sized by the event's measured cadence;
  longer than the round, it becomes the manager's later check with a saved query, the round `waiting` on its deadline.
- qa-manual: a page that shows a credential or a contact in clear text is captured as the element, never the whole page.
- manual-task template, «Carriers»: a helper that opens tabs takes their marker prefix as a parameter.

### Changed

- shell-pitfalls, playwriter, api-techniques: retold precedents and repeated explanations cut, every rule kept, so each catalogue has room
  under its size budget again.
- playwriter, files, and browser-techniques, «Downloads»: a download may stay a hidden temporary file that never gets its name — list the
  folder with hidden files before blaming the browser's block, judge content and requested name at the source; the name on disk is a human step.
- `browser-techniques.md`, the fail-closed wrapper: the stub's own toast stays on screen, so the tab is reloaded before the next
  evidence screenshot; a sweep that clicks controls across many screens picks them from an allow-list of controls that only open
  something, never by skipping a deny-list of write verbs.
- report, a plausible explanation: a fact quoted inside an analyst question is measured on the screen before the question goes
  out, not read off the bundle.
- manual-brief, «a deadline the executor holds DURING a pause»: enforced by a background alarm the executor arms just before its turn
  ends on the request, never by a clock only the manager holds; the manual-task template's «Pause protocol» gets a slot for it.
- planning, «an ADJACENT system's own preconditions»: a scenario chaining several systems' acceptance reads every downstream gate on
  its own object at preflight, after every submission of it (a re-submission included) and again right before the first human or paid
  step it could waste — a verdict on the object, a receiving limit against the sender's minimum.
- planning, «DATED evidence» (automation-only tasks): commits the tracker logs at the merge are checked against the request's head and the
  build the round ran — a squash and a merge commit are not late fixes.
- shell-pitfalls, helpers: the unique-name rule for a helper's output covers re-runs too, so a re-check does not overwrite the evidence.
- The «Not covered — what is needed» block is a numbered list, and the report's «Not covered» table carries the same numbers in a `#`
  column (`SKILL.md`, step 6.5; `templates/99-report.md`): the user picks rows by number.
- browser/playwriter, «Network» and «an init script cannot be taken back»: the read-only tab's in-page guard wraps
  `XMLHttpRequest` as well as `fetch` where the bundle sends by XHR (browser-techniques' fail-closed rider now defers the XHR case to
  it); a removed init-script wrapper is proven by the restored function reading as native, not by a reference comparison with the
  saved original — and the disarming script returns too, so a later round reusing the tabs re-arms by a third one, its brief saying so.
  A guard installed from now on reads an on/off key in `sessionStorage` and is switched by that key, never by more scripts: a disarm
  script also undoes every later re-arm in the same tab.
- session.py max-id: warns (stderr) of an id mentioned anywhere in the sessions above the assigned maximum — an id a draft
  assigned and withdrew before delivery is burned, not free.
- planning, «Before a requirement is planned as "not covered"»: a WRITE the round needs on a console held read-only is asked for with its
  price like any access; one grant closes every uncovered row it reaches in the same pass.
- check_session: a secret-shaped key is caught inside a body logged as an escaped JSON string (`\"key\":\"…\"`).
- planning, «The order of the server-side checks»: the made-up-id deployment probe dates only the front service when the change lives
  in a component behind it; the component is dated by its first real execution.
- planning, overlapping operations: the server's clock may also be read off a time-bearing id in each response (UUIDv7, ULID), and
  it, not a client mark, orders a series of calls against a stored state change.
- browser-techniques, «The hidden tab»: whether the tab runs hidden is a fact of the tool, stated in its adapter (Claude in Chrome: usually; Playwriter: read per round).
- **Budgets +10%, the files being full** (`check_engine_edits.py`): planning.md 286 165, manual-brief.md 204 975, report.md 114 950,
  browser-techniques.md 47 915, session-folder.md and browser/playwriter.md 21 960, automation.md 19 965, executor.md 18 150,
  shell-pitfalls.md 16 500, qa-manual.md 27 500.
- manual-brief, manager-pressed packages: over an API the package's gates ship as one read-only script printing GATE OPEN or GATE CLOSED.

### Fixed

- hooks/rename-session: numbers in a comment typed after the task no longer name the session. The order is a work item / issue link,
  a `browse/<KEY>-<num>` link, `#<num>`, the first `<KEY>-<num>` (requirement labels like `AC-7` skipped), the last number.
- hooks/rename-session: a mid-session re-invocation of the qa skill no longer renames the session after a step or round
  number from its args; the Skill path names only an untitled session, a typed `/qa …` still renames.

## [0.19.157] — 2026-12-09

### Added

- the passport's front block: `0-session.md` opens with `qa-session: 1` / `scope:` / `related:`, every task id on the Tasks line
  in one of the two lists; `check_session.py --passport` checks it, a Claude Code `PostToolUse` hook (`hooks/check-passport.sh`) runs it
  on every passport write, `qa_day.py` takes a session's tasks from `scope`. Budgets: SKILL.md +10%, session-folder.md +10%.
- session status `waiting (<what for>)`: a round paused on an external event (development's answer, a deploy, a moment written as `YYYY-MM-DD HH:MM ±HH:MM` for watchers to read) — parked, not abandoned; the report and the retro wait for the round's end, the next `/qa` continues the same round (template, SKILL.md steps 2 and 8, session-folder). Budgets: session-folder.md +10%, SKILL.md +500.
- planning: a «without a role — refused» requirement on a feature's new operations gets one control read of an older protected registry under the same identity — the new guard proves nothing about the old operations.
- browser-techniques: a padded substituted list follows the tab's filter variables, the frozen template serving the tab that answers empty.
- manual brief template, «Retest»: a slot for the sanctions the previous round's rows rested on — re-asked in the retest's start message with the rows and the price of «no», since a sanction does not carry over.
- planning: a price the product itself offers a third party is gated on its offer against the floor, not on the floor's level.
- executor: a read every hypothesis predicts (a counter 0 → 0 under «ignored» and «resets») is no evidence — repeat from a state where they part.
- api-techniques: a read serving as an absence oracle reports «read failed» on a transport error, never an empty list.
- manual-brief: the body of a write the brief spells out is assembled from the served contract of that operation, required set first, never from a knowledge-base example.
- playwriter adapter: a re-bind removes the old `page.on` logger handler before re-arming it, or the logger doubles every record.
- manual-brief (pointing to the adapter's «Network») and the playwriter adapter: a read-only round's mutation guard is an in-page wrapper installed before the application's script, not a request route — a route switches the HTTP cache off and fast navigations meet rate limits and empty roots.
- planning: a state of milliseconds caught by polling — the poller's minimal step through the real transport is measured at preflight; a step that does not fit makes the stretching lever a start question, one attempt without it.
- executor: a scripted chain after a create gates on the create's own body verdict (a refusal under a success code; a success classed by its returned id, as the manager's packages are), or the create goes as its own call.
- manual-brief: a manager's package classes each create by the id its response names (new / existing ours / another's / none), latches on a delta against the baseline snapshot, and stops on a class the step did not declare.
- manual-brief: a negative read off a store with a retention window names that window — «none in it» is not «unused», a fresh action decides.
- playwriter adapter: `Meta+V` pastes nothing in extension mode, like `ControlOrMeta+a`; a real paste is the CDP editing command `paste`.
- browser-techniques: the fail-closed wrapper's one-click arm is disarmed in a `finally` of the arming call.
- planning: a retest of a long-filed bug reads at step 1 whether the path it was filed on still exists; a removed path is named in the goal verdict.
- playwriter adapter: a body rewritten by `route.continue({postData})` is not in the request log — read what went out from the route's own journal.
- planning: a filtered non-zero gets a nil-id control; a defect's after-the-fact control is checked state by state against the carrier, its condition named from the differences.
- api-techniques: a read batch built from introspection selects object fields two to three levels deep.
- api-techniques: a batch response with `errors` is «not measured», never an empty result.
- planning: an access with no renewal — time the manager's re-login to the action window; a `401` mid-block ends the executor's turn with «LOGIN NEEDED».
- executor: act at the external unblocking transition; hours away — close the round with the moment named for the manager's scheduled resumption and an observer journal.
- executor: a library version inside an error text discriminates its origin against the served bundles.
- manual-brief: acceptance asks whether a «not covered — out of the budget» item closes by a route that spends nothing (an intercepted dry run, a read) before publishing it.
- manual-brief: an executor that cannot be resumed (provider quota, another harness) is handled as a kill — state read and restored first, then a new launch with an addendum.
- playwriter adapter: a channel that drops every few seconds for a whole round is worked in short idempotent calls — target state, arguments inside the script, `state.page` read at run time, results saved per measurement.

### Changed

- **A paid third-party call is matched by the sending component and the operation's path, not the vendor's host**
  (`manual-brief.md`, the «Expendables» paid-call rider, its two precedents merged): a vendor address can change without a deploy.
  One action's worst case is the product's retries on every failure class (an unparsed answer included): reserved before each step,
  cheap repeats before the real input.
- **The zsh history-modifier pitfall is no longer about `:e` alone** (`shell-pitfalls.md`): `"$tx:abc…"` turns an `<id>:<uuid>`
  key into a path when the uuid opens with a modifier letter (`a`, `e`, `h`, `t`, `r`…).
- **zsh MULTIOS added to the shell pitfalls** (`shell-pitfalls.md`, «zsh is not bash»): `cmd 2>&1 >file | cat` sends stdout to
  the file and down the pipe at once — stderr goes to a file of its own, no pipe.
- **A brief inherited from a manager session that stopped mid-round is re-preflighted in the harness that launches the executor**
  (`manual-brief.md`, the launch-after-a-WAIT entry, new rider and index item): the Entry state and harness-specific lines are dated
  hypotheses — who is logged in, the tool's session ids, the proxy/env instructions are re-verified and rewritten before launch.
- **A control arm chosen because someone says it lacks the change is checked at preflight** where the claimed difference is
  free to read (its request, config, bundle); a revocation is measured on a credential captured before the action
  (`planning.md`, «The main run and its control» and the revoking-side-effect rider).
- **A package of irreversible steps is rehearsed with every step's request built and sent on an inert target**, and the
  package function returns its partial result on an exception (`manual-brief.md`,
  the burst entry, now headed «A paid probe run by code», its two precedents merged into one; the template's «Who presses» slot carries it).
- **A preflight reads a precondition only a later identity can query** through the log line of its last write, and **asks whether the
  user holds a value they are to type**, not only whether they accept its risk (`preflight-run.md`, «What needs the user's hands» and
  «What a normal preflight does»).
- **A restriction with an exception gets a positive probe under the restricted role** (`planning.md`, the «and» entry, rewritten
  tighter, and a rider of its own), its expendable sanctioned in the brief.
- **A shell command carries no backtick substitution either** (`shell-pitfalls.md`, the files-the-round-produces entry and its index
  line): the permission check reads it as it reads `$(…)`.
- **An incident from one build reproduced on another rules out a branch only for the measured build** (`planning.md`, «The main
  run and its control», a new item and entry): fixes between the builds are listed, each branch's verdict names its build.
- **The knowledge base is searched by every requirement's noun, not picked by file titles** (`planning.md`, «The tracker is
  searched at step 1», a rider): a subject a later module took over lives under that module's file.
- **A job listing that ran out of pages with no match is not «not deployed»** (`planning.md`, «Dating the build», a rider of its own
  beside the minutes-old one): it is paged on to the environment's last deploy — a stale neighbour is the round's baseline build without the task.
- **A burst's overlap is proven on the server's clock** (`planning.md`, the overlapping-operations entry; a burst rehearsal's
  offsets in `manual-brief.md` and the template are reported on it): legs fired in parallel
  by the client may reach the service as a sequential repeat; the service's access log decides, and one multiplexed connection keeps them together.
- **A retest whose fix moves the behaviour into a shared helper widens the search zone** (`planning.md`, «what arrived
  with the fix», whose head now covers new code as well as new fields): the helper's semantics diffed against the old per-site code, one probe per consumer, the widened scope a start question.
- **Which layer answered is read off every log line of the window, unfiltered and in the log's own order** (`api-techniques.md`,
  «Requests and answers»): a keyword filter drops the layer that passed the request.
- **A negative control is not aimed at an assert that separates the conditions only by timing** (`automation.md`, the negative-control
  entry): «the record exists at the response» is checked against the measured background lag first; shorter → aim at an outcome.
- **The role of a mutating row in the brief is read off that operation's permission list** (`manual-brief.md`, the «Acting
  identity» entry): the knowledge base or the target operation on a non-existent id at preflight, never the role's name.
- **A step the manager presses for the page under test still goes through the page** (`manual-brief.md`, the sanctioned-probe
  entry): held from the page, sent by the manager, the result handed back — or the client's own-action path stays unmeasured.
- **A literal's count across two builds is handed over with each match's context** (`manual-brief.md`, the minified-code entry):
  a changed or unchanged count is no verdict on the fix.
- **A requirement that access survives by renewing is judged across two renewals** (`manual-brief.md`, «survived / did not
  reproduce», the twice-the-boundary rule): the first proves the mechanism, only the second its repetition.
- **A retest row's finding text is copied from the finding's own record** (`manual-brief.md`, the quoted-finding entry): never from
  a plan's one-line gloss, which keeps one half of a two-defect finding.
- **Red flags: masking the fields that look secret** (`SKILL.md`): a secrets file is printed by structure or a whitelist, never a mask.
- **A gate step's failure is planned in the brief** (`manual-brief.md`, a new entry, and the template's «If a gate step fails» line):
  per step whose success later rows need, the scenarios that fall with it and the ones that run anyway.
- **A user's action in the environment mid-round is relayed as a dated addendum quoting the user, and the executor is stopped and
  relaunched from its result** (`manual-brief.md`, «While the executor is running», a rider and an index item).
- **Red flags: applying a background reviewer's return before its notification** (`SKILL.md`, step 3 and «Red flags»): a duplicate
  notification is not a new pass.
- **The manager's own login mid-round uses an account the executor is not working under** (`manual-brief.md`, «While the executor
  is running»): one session per account ends the executor's session; otherwise the executor is told first.
- **The automation recommendation weighs four grounds, not size beside the run's price** (`automation.md`, `SKILL.md` step 5):
  size, regression risk, cost to build, a run's price; a step in an existing test also checks the fixtures its class asserts.
- **executor, the playwriter adapter, manual-brief and automation tightened**: the same rules in fewer words, the precedents
  the tightening had dropped restored.
- **Budgets +10%, the files being full** (`check_engine_edits.py`): planning.md 260 150, manual-brief.md 186 340,
  browser/playwriter.md 19 965.

### Fixed

- `session.py max-id`: a prefix given without its separator (`ABC` where `ABC-12` is assigned) is refused with the right flag instead of answering «none assigned yet, next ABC1».
- **The Playwriter adapter's `context.pages()` claim is corrected** — it lists only the tabs of sessions sharing the group,
  never another group's; on 0.13.0 a new session sees only orphaned tabs, so live tabs are reused via the owner session
  (`browser/playwriter.md`).
- **`check_session.py` matches a result to the brief just before it** when a suffix repeats in one folder (an older
  round's `-3` brief next to round 3's), instead of the last brief with that suffix.
- **Playwriter prints the full URL of a tab a click opens** (`browser/playwriter.md`, «No output filter»): a link carrying a secret
  is read off its `href`, never clicked open; a check that needs the link's own tab becomes a question.
- **Playwriter: a page that rewrites its own address is read through `page.evaluate`** (`browser/playwriter.md`): `snapshot()` throws
  «Page navigated while the accessibility snapshot was being captured» there.

## [0.19.117] — 2026-12-01

### Added

- **The validator refuses a CHANGELOG version section that is not a release** (`check_engine_edits.py`): a section added under a
  number other than `plugin.json`'s is a patch bump, and its lines belong under [Unreleased].

### Changed

- **A paid call to a third party is counted by the request the sender's own log shows going out** (`manual-brief.md`, the «Expendables»
  line): the brief's stop rule is keyed to that request, not to the result the product records in the vendor's name.
- **A pause the user asks for mid-round closes the round's live operations first** (`manual-brief.md`, «any message to a working
  executor»), or lists each with its timer: a long pause turns them into records left behind.
- **The chat delivery carries a block «Not covered — what is needed» right under the status list** (`SKILL.md`, steps 6.5 and 8): one
  line per uncovered item, sorted by an importance mark (🔺 · 🔸 · 🔹), naming whose action closes it; the report's table gains that column.
- **`check_session.py` scans a folder target's data files for secrets** (request logs, captured bodies, step scripts), quoted and
  `_`-prefixed keys included (`"access_token": "…"`); acceptance runs it over the result plus the round's log folders (`SKILL.md`, step 4).
- **A probe series the executor widens beyond the brief is checked row by row against the brief's bans** (`executor.md`, the
  line on an operation that is not what the brief thought): a value naming a foreign object is a write against it once accepted.
- **A race burst's legs go out with no throttle-retry** (`planning.md`, «a race on a GUARD»; `agents/qa-manual.md`): a retried
  `429` leg turns the race into a sequence that reads like a working guard — the pair is replayed instead.
- **Locale independence is measured by a key-gated in-page locale substitution** (`browser-techniques.md`); a tooltip's keyboard path
  by real Tab presses; a delay that holds a state for a screenshot is set above the capture's own time.
- **Acceptance opens every screenshot cited as a finding's evidence before the id is assigned** (`manual-brief.md`).
- **A red flag for drifting out of the session's language** in short status lines between steps (`SKILL.md`, «Red flags»).
- **A round resuming after a calendar wait reuses only what the session folder holds, and starts at the known moment** (`manual-brief.md`):
  the collection round is launched by the harness's one-shot scheduler — the Claude Code adapter gains «A round at a set time».
- **A filed finding that decides a scenario's outcome goes into that scenario's «Expected effect» cell** beside the requirement's
  expectation, with its last measured actual (`manual-brief.md`).
- **Every verdict row of the report is transcribed from the executor's table on every round, not only on a retest** (`report.md`):
  a `partial` gets its own line and is never folded into a «confirmed» bullet.
- **The brief carries the profile's severity scale as a slot** (`templates/2-manual-task.md`, «Deliverable»), read from the profile's
  reporting file at step 4.

### Fixed

- **The frontend candidate's screenshot is taken by the browser tool's own lossless save** (`agents/qa-manual.md`), not only by Claude in
  Chrome's `zoom`; the Playwriter and Playwright MCP adapters now save to `screenshots/` instead of a non-existent artifacts path.
- **Playwriter** (`browser/playwriter.md`): page code longer than one line runs from a file with `-f <absolute path>` (`-e "$(cat …)"`
  stops on the permission prompt); an init script is disarmed by a second one restoring the original; an element taller than the
  viewport is shot by a `clip` from its own box; locale and time-zone overrides are recorded as refused.

## [0.19.105] — 2026-11-24

### Added

- **One shape for every issue file — `templates/issue.md`** (`report.md`, «When the customer files the finding by hand»): it outranks
  the profile and the tracker's habits; the files live in `bug-reports/`, their `📎` markers resolve against the session's `screenshots/`.

- **An earlier round's automation recommendation is re-derived before it is quoted** (`automation.md`, «The decision», a
  rider of its own): its insertion point and price were sized for that round's shape — read the host for every path and recount the requests.

- **The shared client action every UI scenario passes through is exercised once through the real UI before the batteries**
  (`manual-brief.md`, «A check able to REFUTE the round's central hypothesis»): a sibling change can break that action itself, and the
  served code read at recon is only a lower bound.

- **One executor verdict row stays one report row** (`report.md`, transcribing verdicts): merged rows inherit each other's verdicts and
  drop rows silently.

- **A preflight told to produce one thing stops at it** (`preflight-run.md`, «Where it stops»): an input like «only prepare the
  bug texts» ends the run once they are written — the session is closed and the card offers no executor and no retest.

- **A seeding test is read for what it does to the environment, not only for what it needs** (`manual-brief.md`, the seeding-route
  entry): the shared settings it switches for its run and restores at the end, and whether it is disabled at all — before the brief
  plans windows or names it as a fallback.

- **What the reverse leaves behind is planned before the probe** (`manual-brief.md`, reversibility questions): a switched-off process
  gets its residue and drain named; a probe parked on an unproven cleanup runs conditionally, never «not covered».

- **A retest of a bug without acceptance criteria is planned by the smallest set** (`planning.md`, the bug-task entry): the task's
  own steps, one probe per path and binding field with its own «does not exist» reference, one neighbour per axis — about six to
  eight scenarios; the full grid only after a row fails.

- **A path through an adjacent system is searched in that system's own records before a carrier is made there** (`planning.md`,
  «The tracker is searched at step 1»): its tracker and QA sessions by the path's mechanism — a documented limitation closes the path
  by citation, with no sign-up or submission spent.

- **Several irreversible steps the manager presses go over as one package** (`manual-brief.md`, «Who presses»): ordered commands, each
  with its own gate and a latch against a second run — one read, one run, no relay per step.

- **A seam between two systems is crossed by the sender itself at preflight** (`planning.md`, recon entry): one «send test» from the
  sending system's own worker to the real receiver address before the return path is sliced — a call from the tester's shell proves the
  receiver's logic, not the seam, since the shell sits on the environment's allow-list and the worker may not.

- **`transcripts.py` shows what a session paid and what filled the context** (step 7, «Numbers»): a «processed» column (the sum
  of the context over calls) and a table splitting it into start, engine, profile+KB, this session, other sessions, model output
  and product work — measured by the context's growth between calls, not by characters.

- **«No such control» needs a listing of the block's interactive elements** (`browser-techniques.md`, «Component-library
  interaction»): icon-only buttons and `menuitemradio` options escape a search by text or by the usual roles.

- **A prepared press opens its own dialog** (`browser/playwriter.md`, «Another actor's tab»): a function the manager calls for the
  executor opens, fills and checks the dialog inside the call — a modal left open in a background tab can close by itself.

- **A round on one layer dates every layer its state comes from** (`planning.md`, «Dating the build», the fresh-deploy entry): a backend
  redeploy wipes the fixtures a screen renders, so the plan reads the other layer's live registry before naming one.

- **A method filter misses a read that writes** (`browser-techniques.md`, «Intercepting…», the block-every-write rider): a zero-mutation
  round names the application's writing GETs and third-party beacons, and proves «nothing went out» by the route handler's own journal.

- **The reference of a scope assert comes from another role's channel** (`automation.md`, «The brief»): a role's own listing is widened by
  the same regression as the result under test, so the brief names an unfiltered administrator read instead.

- **Files a round produces are written by Write/Edit at absolute paths** (`shell-pitfalls.md`): no shell redirect, no `cd $VAR`, no
  zsh expansion flags — the harness's permission check cannot resolve them and stops the round on a manual approval.

- **Cookies of a browser session for shell-side calls** (`browser/playwriter.md`, «Known failures»): `context.cookies()` fails in
  extension mode — read them per page through `getCDPSession({page})` + `Network.getCookies`, into a file, never printed.

- **A long shell command in Claude Code** (`shell-pitfalls.md`, «A wait is a bounded poll»; `harness/claude-code.md`; `browser/playwriter.md`): a foreground
  call past ~3 minutes is backgrounded whatever its `timeout`, so a long test run starts in the background and is waited on by
  foreground polls of ~160 s — `qa-manual` and `qa-automator` no longer wait «synchronously with a generous timeout».

- **A folder another manager is running right now stops the session before its first write** (`session-folder.md`, «Continuing
  a session»; `preflight-run.md`): fresh files or a live transcript that wrote into it → no rename, no file, no sign-in; a preflight
  run's card says `BLOCKED: run by <session>`.

- **A catalogue reviewer's return is rejected only after reading the cited entry's body** (`SKILL.md`, step 3 and «Red flags»): the index line
  states the rule, the body the case it was written for, and a rejection resting on the line alone judges a case nobody read.

- **The executor's verdict table gets a «what stands against it» column** (`templates/2-manual-task.md`, «Deliverable»): findings,
  new or filed, and halves of the item never measured; any entry there means the verdict is not `pass`.

- **A role guard is proven only by a refusal on the caller's own object, and that probe runs on the round's expendable object**
  (`planning.md`, «The order of the server-side checks», a rider of the proven-guard entry): a refusal on a non-existent or foreign
  target proves the ownership check; a shared fixture never carries the role probe.

- **A brief step that differs from the plan is corrected in the plan or marked «departs from the plan because …»**
  (`manual-brief.md`, «What goes into the brief»).

- **Values, fixtures and pauses in the brief** (`manual-brief.md`; `templates/2-manual-task.md`, «Sanctioned probe»): a full value the
  round writes to is copied from its source read, never retyped; a STOP fixture condition is settled at preflight; a step resumed on a
  recorded user action is continued by a watcher; the acting identity is stated once, in the scenario's row.

- **Playwriter routes, actions and versions** (`browser/playwriter.md`): no route across a `goto`/reload; an action on an unsure control
  carries its own short timeout; the session id taken by pattern, never `tail`, in both output forms (0.11.0: `Session <N> created`); an outdated-CLI notice is a brief decision, and a CLI
  matching the running relay restarts nothing; guards re-armed after a re-bind.

- **A slow channel told from a broken tool** (`browser-techniques.md`, «The page-scripting sandbox»): the bundle timed from the shell
  against a public file; a stalled load freed by `window.stop()`, mutations first.

- **API helpers** (`api-techniques.md`): GraphQL variable types printed from the type-ref with their wrappers; a session store never
  written back after an error answer; the open tab parked before a dense shell series; a «new bundle» path that downloads is no deploy.

- **Shell pitfalls** (`shell-pitfalls.md`): separator lines quoted; no helper named after a standard-library module; timezone-aware
  waits; a poll that ends when the value leaves its pending set, never on a list of expected outcomes; a dump whose keys you did not
  write printed through a whitelist of fields, never a mask.

- **Planning order and earlier evidence** (`planning.md`): a write whose undo needs the same session goes early; a session-revoking
  scenario goes last; a check marked uncovered is looked for in earlier rounds' results before it is re-run.

- **Every screen the requirements name is looked up in the served route map before the brief** (`planning.md`, the recon entry): an
  absent one is dated against older builds and goes to the analyst, instead of the executor being sent to find it.

### Changed

- **Size budgets +10%** for `manual-brief.md`, `report.md`, `browser-techniques.md`, `automation.md` and `browser/playwriter.md`
  (`check_engine_edits.py`): the rules and precedents squeezed out to fit are back.

- **The liveness probe navigates to the application's own entry page and waits for it to load** (`manual-brief.md`, the
  human-entry entry; the «Identity oracle» slot; step 1): a static resource of the host does not renew the session and reports a live
  session as dead.

- **A user click that needs nothing the executor prepares is asked for as soon as its event goes out** (`manual-brief.md`, the pause
  entry), in parallel with the run, not in the end-of-turn series.

- **A dry run asking which request a control sends blocks every write of the tab** (`browser-techniques.md`, the fail-closed
  wrapper), sign-in endpoints included — not only the expected operation.

## [0.19.78] — 2026-11-17

### Added

- **The noun test routes a lesson between the engine and the profile** (`SKILL.md`, step 7 and «Red flags»; `engine-edits.md`;
  `qa-setup`, the feedback reconciliation): a rule that needs the product's own nouns is a domain rule and stays in the project.
- **An optional «Domain rules» profile subfile** (`PROFILE-CONTRACT.md`; `SKILL.md`, step 0): read whole before planning, each row an
  entry at its engine address; sibling projects share one master. No contract bump — the section is optional.
- **A fix made as a data edit with no deploy is retested as «pass by data»** (`report.md`, the latent-pass entry): the same round asks
  whether the release's migration carries the change.
- **`check_session.py` catches text glued right under a table** (it breaks the rendered table) and **accepts decimal scenario ids**
  (`1.5`, `13.2`) in a brief, matching them whole in the result's headings.
- **Playwriter: the extension dropping mid-run is handled as the dead-handles loss** (`browser/playwriter.md`, «Known failures»):
  the user's click on its icon, then the re-bind by the tab's marker.
- **The brief's control instance states its expiry beside the observation window** (`templates/2-manual-task.md`, «Control instance»).
- **A red negative control that leaves a live timed artifact delays the green run** (`automation.md`, the negative-control entry).
- **Playwriter: `setViewportSize` sticks in the session** (`browser/playwriter.md`, «Known failures»): a narrow window goes over CDP.
- **A screen's list said to come from source X is checked where X and the screen's other sources disagree** (`planning.md`, «The main
  run and its control», a rider of the degenerate-oracle entry).
- **A question after delivery about an artifact is answered from a fresh read of it** (`after-delivery.md`, «A question»), not from
  memory; a connector that failed to start sends the read to the profile's other route.
- **A sanction's object is also checked for whether it can serve the probe** (`manual-brief.md`, «WHICH object takes the mutation»).
- **Claude Code: a subagent that dies at launch with an API authentication error is relaunched once on another model**
  (`harness/claude-code.md`, «Launch a role»), and the user is told `/login` in one line.
- **Every journal of a round is keyed by its event, not deduplicated by text** (`browser-techniques.md`, the request-logger entry), and
  a call's decisive fields are kept as fields of their own.
- **A finding reproduced only through a trigger no user produces is published only with a realistic path** (`report.md`, «Is this a
  finding at all»): an upload from a second tab or a call only the product's own client makes puts the candidate in side findings,
  not the task's table; for a server-side guard or an API its users call, the direct call is the realistic path.
- **A binding check (a token to its challenge, a code to its session) is planned with another owner's half too** (`planning.md`,
  «A binding check is planned across owners»): a same-owner swap proves no escalation and leaves the priority a guess.
- **Playwriter: a file upload goes as a payload, not a path** (`browser/playwriter.md`, «Known failures»): `setInputFiles(<path>)`
  hangs in extension mode.
- **A series that may hit a rate limit runs outside the page where the tool allows** (`api-techniques.md`, the read-back helper
  entry): a `429` reload kills an in-page loop and its count.
- **A sanctioned action that must fall between two steps of a scenario is written into that scenario's row** (`manual-brief.md`,
  «A sanctioned mutating probe», «WHEN it runs»; `templates/2-manual-task.md`, the «When it runs» slot): left in the sanctions block
  alone it runs too late.
- **Component libraries: an option outside the visible part of a scrolled list is picked by keys** (`browser-techniques.md`,
  «Component-library interaction»): arrow keys and `Enter`, reading `data-highlighted`.

### Changed

- **Domain-specific rules moved out of the catalogues into the projects' profiles**, and the remaining precedents retold in class
  words: the engine's rules no longer describe the products they were learned on.
- **A blocked host no longer brings a standalone test as the default second option** (`automation.md`, the «step in an EXISTING test»
  line): a follow-up gets «written, not run» or «no test»; a standalone test only for a feature large enough on its own.
- **Playwriter: a route comes off by its pattern or by the same handler object** (`browser/playwriter.md`, «Network»): an
  `unroute` with a fresh function, as handler or as predicate pattern, removes nothing and the stub answers later probes.
- **On a security-themed round the catalogue reviewer's brief opens with the authorisation context** (`SKILL.md`, step 3): a
  reviewer whose answer the classifier refused had read the whole catalogue for nothing.
- **A property of the user's instrument already on record is stated for confirmation, not asked open** (`planning.md`,
  «The human's instrument has PROPERTIES»): only what the environment snapshot or an earlier round lacks is a question.
- **A preflight card puts the fact that decides whether the round should start on a `❗` line under its first line** (`preflight-run.md`,
  «The finale: the card»): typically a layer the round rests on that is deployed but not in testing — no longer one question among several.
- **A session opened with the automation question itself puts its options only after the plan and its review** (`automation.md`,
  «The decision», the price line): the price and the brief's lever window decide whether an option is feasible at all.
- **The automator's «Host class» slot also names how to see every runner on the environment before each run**: `automation.md`,
  the host-class line, and `templates/4-automator-task.md` — a class whose hooks change shared state breaks another session's local
  run, which no CI pipeline listing shows.
- **A finding «the same value comes out different by different paths» names its culprit only after the documented formula is read
  to its named inputs** (`report.md`, «Wording a finding»): where the formula sides with the minority path, the finding is the inconsistency.
- **The executor re-runs a recorded rule's original inputs before calling the record stale** (`executor.md`, «When an outcome looks
  like a defect»): a probe that changed two compared quantities at once refutes neither reading.

### Fixed

- **`session.py max-id` counts an id written in code quotes** (`` `ABC-12` · Minor ``): such an assignment was missed and its
  number handed out again.

## [0.19.61] — 2026-11-09

### Added

- **A label or a deploy only minutes old is re-read right before the start question and again at the launch**: `planning.md`,
  «Dating the build» — the environment a fresh task names can still move, and a job listing can lag a finished deploy.
- **A Playwriter screenshot on a high-DPR wide viewport is taken at CSS scale and cropped**: `browser/playwriter.md`, «Screenshots» —
  device scale with a clip comes back blank.
- **What a round leaves on a shared environment is judged against the automated runs' preconditions**: `manual-brief.md`, the
  «harmless» write line — a test that waits for «no live record of that kind» times out on a leftover it never reads.
- **A deadline the executor holds during a pause is sized from the other side's step and counted from the request**: `manual-brief.md`,
  the «Pause protocol» line.
- **A host class's hooks that change shared state without restoring it go into the automator's brief**: a «Host class» slot in
  `templates/4-automator-task.md`, ruled by `automation.md`'s line on a test new to its host class — with the snapshot to take and the
  restore after each run.
- **A carrier that only a paid or irreversible operation can manufacture is first looked for among the background writers**:
  `planning.md`, «nothing to show» — the history of a subscription or sync that writes such records is read before the probe is
  priced, and the population is re-scanned right before each paid call.
- **`/qa --preflight <task>` — a preflight run**: `references/preflight-run.md`, pointers from `SKILL.md` — prepares the
  round unattended (plan, preflight, brief) and stops before the first executor with a decision card; no report, no retro, no
  tracker write, no question that waits. `0-session.md` gains the statuses `preflight-done` and `dropped`.
- **A long run on a laptop starts with a read of the lid and the power source**: `shell-pitfalls.md` — a closed lid on battery
  sleeps the machine and the sleep reads as a network fault; a run killed from outside skips its teardown, so the fixture's
  mutations are restored by hand from its log; `manual-brief.md`, «The executor stopped», names the same case beside a killed executor.
- **A seconds-long state whose verdict is about a composed view is polled through that view**: `planning.md`, the stuck-state
  family — a narrow single-value probe plus a control read of the view arrives after the state has left.
- **The call that disarms a shared fixture is held to the rule for a probe's body**: `manual-brief.md`, the «Disarm after» line —
  each value checked against the knowledge base's latest measurement, not a test helper's default, and a second route named for a refusal.
- **A receiver the round sends to is checked against the system's own registry of receivers before the brief calls it neutral**:
  `manual-brief.md`, «What goes into the brief» — a receiver the system knows turns every outgoing operation into an inbound event
  with its side effects.
- **A gate before a write is a call of its own; in a series it lives inside the write helper**: `executor.md`, «The round's
  limits» — a gate packed into the write's call reports after the write has already gone out.
- **The step-1 search runs by the noun of every requirement and through the project's own findings registry by the screen's name**:
  `planning.md`, «The tracker is searched at step 1», pointer from `SKILL.md` step 1 — a cross-cutting ask is often owned elsewhere,
  and a filed mechanism today's data hides makes the requirement partial, not pass.
- **A start question names the source of a premise the task never states**: `SKILL.md`, step 1 (where the start question is
  asked), and `planning.md`, «What the plan rests on» — options built on an implementation limit or an earlier measurement say where
  the fact comes from and that the task is silent on it.
- **The object a sanction question names is checked free first**: `manual-brief.md`, «A sanctioned mutating probe», and the
  «Probe» line of `templates/2-manual-task.md` — the test code, the object's description and the environment snapshot are read
  before the user is asked, so no swap follows the answer.

### Changed

- **The bundle fingerprint is taken only from a tab on the application's own origin**: `browser-techniques.md`, the stale-bundle
  entry — a relative `fetch('/index.html')` from a tab redirected to a return URL reads a foreign SPA and fakes a redeploy.
- **An error substitution in the fail-closed wrapper stays armed for every request of the click, and the requests are counted**:
  `browser-techniques.md` — a client may repeat an erroring mutation on its own; a one-shot arm shows the stub's text on screen.
- **A multipart upload is read by a wrapper installed before the bundle runs** (`browser/playwriter.md`): a spy set on a loaded
  page sees nothing; without a reload, the file count is proven by the server's trace of the request.
- **A verdict with a narrowing qualifier is partial** (`agents/qa-manual.md`): «pass (desktop)» against an expected outcome that also
  named mobile goes into the totals as partial, with the breakdown.
- **The status list is read before the automation question, and the report holds the round first**: `automation.md`, «The decision»;
  the Claude Code adapter's «Ask the user»; a red flag in `SKILL.md` — no dialog in the turn that prints the list, and verdict rows and
  analyst questions go into the report at acceptance even in a round with no finding.
- **The dated bundle is kept, not only read**: `planning.md`, «Dating the build», and the «Build fingerprint» line of
  `templates/2-manual-task.md` — where the target is served from a branch that keeps being redeployed, each fingerprint saves the
  bundle into the session folder, so the next retest can diff builds; the browser cache is the fallback, not the store.
- **One Playwriter tab group per task, shared by every actor and round**: `browser/playwriter.md`, «Connect and pick the tab», and the
  «Tab group» line of `templates/2-manual-task.md` — `qa-<task>` with no role or round suffix; the actors stay apart by session and marker.

### Fixed

- **`check_session.py` no longer flags `📎` markers inside quoted lines**: a tracker comment quoted into the raw source names another
  session's screenshots.
- **A Playwriter round's loggers are removed by the reference kept when they were attached, never `removeAllListeners`**:
  `browser/playwriter.md`, «Page scripts and their budget» — the old advice also stripped the tool's own listeners and contradicted
  the CLI's skill, so executors had to overrule the brief.

## [0.19.42] — 2026-11-03

### Added

- **A substituted success carries the real response's shape**: `manual-brief.md`, «A retest round» — a dry run of the client's
  reaction to success uses the contract's ids, not `{}`, since the client may branch on them; the brief template's «Substituted
  responses» line says so.
- **A merge into an existing test is offered with what its host needs to reach the new step**: `automation.md`, «The decision» — the
  host's skip reason and the unmerged changes its earlier steps rest on are read before the question; where no build carries both,
  the option says «written, not run until both land» and a standalone test that runs today stands beside it.
- **A lever named in the automator's brief is checked for a window in the host test first**: `automation.md`, «The brief» — the
  window is computed from the host test's own coefficients and earlier filters before the lever is named, and where the arithmetic
  already predicts the existing test's outcome, it replaces the confirming run.
- **A burst that proves «served while supply lasts» is sized by the per-caller maximum**: `manual-brief.md`, «What goes into
  the brief», the «Fixture» entry — where one caller may take several units, supply must outlast what the earlier callers may
  legally take, or a correct product fails the burst by design.
- **A third party's paid outcome is priced by its population first**: `planning.md`, «A scenario already blocked by a SANCTION» — where
  the state a scenario needs is an outcome a vendor decides after a paid action, the environment's earlier real outcomes are read before
  the price question and their count goes into it; a count arriving after the sanction re-opens it before the first press.
- **Playwriter cuts long output**: `browser/playwriter.md`, «Known failures» — about 10 000 characters on 0.9.0, silently; a dump goes to
  a file and only its summary is printed.
- **A paid burst is rehearsed free before its one attempt**: `manual-brief.md`, «A sanctioned mutating probe» — a timed burst of
  calls runs first with the paid mutation swapped for a harmless read under its alias, no budget flag, nothing stored; the brief
  template's «Sanctioned probe» block gets a «Timed burst» line.
- **Playwriter: a function kept in `state` returns its result**: `browser/playwriter.md`, «Page scripts and their budget» — its own
  `console.log` stays in the call that defined it; the caller prints the return value.
- **A failing call prints the access in its arguments**: `browser-techniques.md`, «Responses carry access» — a call carrying
  cookies or tokens runs inside a catch that masks the error before printing; the value never stands in the call's text — the call's
  code reads it from its file, or from the page's `localStorage` where the tool's scripts cannot read files.
- **A new branch's refuting check is its first trigger**: `manual-brief.md`, «What goes into the brief», scenario 0 — where the round
  rests on «the task's new branch fires», scenario 0 triggers it once on a minimal fixture before the round's fixture is built, in the
  requirement's central case rather than at an edge of its input range; a proof of deployment does not replace it.
- **Playwriter: dead page handles with live tabs**: `browser/playwriter.md`, «Known failures» — a call that returns «Target page… has been
  closed» while `context.pages()` still lists the tabs is the channel failing; re-bind by the `window.name` marker, readings in the gap are
  «observed after the event».
- **A UI round compares the screens with the linked design**: `manual-brief.md`, «What goes into the brief» — the manager names the
  frames per screen (a slot of the brief template), the screen verdicts get a «design» column; a look the design prescribes is a
  question for the analyst, not a defect.
- **A case's expected results reach the automator by step number**: `automation.md`, «The brief» — where the scenarios are steps
  of an existing case, the brief cites the steps instead of retelling them; the brief template's case column carries the step numbers.
- **Several guards over several creation paths are planned as a grid**: `planning.md`, «The order of the server-side checks» — guards
  × paths, every cell its own probe failing on a later check; a guard found on one path no longer stands for the others.
- **A behaviour seen for the first time is not read as a sign of delivery**: `manual-brief.md`, «Accepting the result», the no-deploy
  entry — where no earlier round reached its condition, it is «first observed», dated only by a release note that names it.
- **An unpublished previous comment carries its questions forward**: `session-folder.md`, «Date the round's trigger» — «posted» is
  checked in the thread itself, a paste of the tables alone included; questions never asked go into the new comment in full,
  re-rated against the thread and the spec.
- **Round 2+ first checks that the previous round was finished**: `session-folder.md`, «The previous round is read whole» — a retro,
  the automation decision and the report's promises (registry rows, the tracker comment) are checked; what was left undone is done
  in the new round, with one retro for both.
- **A carrier reached through a form's picker is checked in that picker**: `manual-brief.md`, the «Fixture» entry — typed into each
  form's picker before any irreversible sanction and in every later round, the limit recorded against the population; where the fix
  RAISES the limit, re-typed at the round's end with the count at both moments.
- **Playwriter: route globs and leftover listeners**: `browser/playwriter.md` — a string route pattern matches the whole URL, query
  included, so routes match by a function on the pathname; loggers and pollers in `state` are removed at the round's end.
- **Several tabs prepared for one pause series carry numbered titles**: the brief template's «Pause protocol» — each tab's
  `document.title` names its number and step, and the request asks the user not to close the tab.
- **A long planning pass counts as a wait before the launch**: `manual-brief.md`, the thread re-read entry — the thread is re-read
  right before the executor is launched, and the brief's timestamp is that read's.
- **A guard held by an in-flight state is judged by reads that bracket the repeat**: `planning.md`, overlapping operations — the
  state is read before and after the repeat in the same call, so a window shortened by a failing dependency no longer voids the probe.
- **A change that feeds an existing branch reads that branch's documented outcome as its requirement**: `planning.md`, the
  no-requirements entry — a new rejection routed into an existing fallback is checked against that path before the round is recording-only.
- **A negative control of a new step names the assert it is aimed at**: `automation.md`, «The brief» — the step's precondition asserts
  are suspended for the control run, so the red proves the step rather than its precondition.
- **The entry state's time carries a measured zone**: `manual-brief.md`, the preflight state entry, and the «Entry state» heading of
  `templates/2-manual-task.md` — the stamp comes from `date -u`, never from the conversation's local clock.
- **Every identity the plan uses is signed in at preflight**: `manual-brief.md`, «under another role» — one sign-in per role, a dead
  one becomes a start question for a human instead of a «check it is alive» line in the brief.
- **«Was the data wiped» is read off the named fixtures and the count**: `planning.md`, dating the build — seeded records keep their
  original dates through a wipe, so the oldest record proves nothing.
- **Playwriter: an entry around a login page that closes from outside**: `browser/playwriter.md`, «Known failures» — the auth
  requests go from a same-origin page that does not boot the app (a GET endpoint's JSON answer, a static asset); failed attempts count
  against the link budget.
- **A window that needs two states at once**: `planning.md`, the stuck-state family — the second trigger's own duration is compared
  with the shortest run first; where it does not fit, one trigger is watched through a view prepared before it.
- **A control the fix renames or merges**: `manual-brief.md`, retest, and the «Value as quoted» column of
  `templates/2-manual-task.md` — the retest table carries each option's previous raw request value, so a value dropped under a
  surviving caption reads as a regression.
- **Playwriter: WebSocket frames logged from Node**: `browser/playwriter.md`, «Network» — `page.on('websocket')` survives navigation
  and shows `subscribe` / `complete` / close, so «never subscribed» is told from «no event came»; `browser-techniques.md` points there.
- **Playwriter page scripts: two limits, the relay's cwd, the `[log] ` prefix**: `browser/playwriter.md` — `--timeout` does not
  lift the harness's own shell-call limit, so both are set above a wait; page-script code runs with the relay process's cwd, so every
  path in it is absolute; every printed line comes prefixed with `[log] `, stripped before decoding JSON.
- **An edited contract is a new source**: `report.md` — when the fix comment says the spec was corrected, the served contract is
  pulled again and diffed before behaviour is rated against the previous round's copy; an unchanged version header proves nothing.
- **A retested property late in the flow**: `manual-brief.md` and a slot of the «Retest» section in `templates/2-manual-task.md` —
  the brief says what an unforeseen earlier failure gets: the bare failure reproduced twice and kept as a candidate, the checks on a
  scaffold that removes only that obstacle, every result marked.
- **The request logger records every response ≥400 whole from its first call**: `browser-techniques.md` — status, headers and body,
  so a throttling answer is told from an expired session on the first refusal; `qa-manual.md`'s probe helper keeps a ≥400's headers too.
- **A text for an earlier round's finding is dated against the served build**: `report.md`, «When the customer files the finding
  by hand», with a pointer from `session-folder.md`'s «requirements arriving» entry — where the build moved since the observation,
  each finding's mechanism is read in the served artifact, and the text ends «file» / «look once before filing» / «cannot tell — look once».
- **Playwriter: select-all does not select a field on macOS**: `browser/playwriter.md`, «Known failures» — values are replaced
  with `locator.fill` and read back.
- **Red flag «only a question — a quick curl first»**: `SKILL.md` — `/qa` with a question still reads `shell-pitfalls.md` before
  the first shell command.
- **The validator resolves section pointers** (`check_engine_edits.py`): a «`file.md`, «Title»» between engine files must land
  on a heading or a bold lead sentence, so a retro sees a pointer to an italic rider before CI does.

### Changed

- **A fix that raises a bound is a partial fix**: `manual-brief.md`, «A retest round» — a raised list limit or polling window leaves
  what lies past the new bound under the finding's own id; the plan does not pre-label it «a boundary, not a defect».
- **Playwriter network notes corrected**: `browser/playwriter.md`, «Network» — on CLI 0.9.0 a fulfilled response does reach
  `page.on('response')`; `route.continue()` on every GET does not drop the relay, unlike `route.fetch()`.
- **Size budgets raised by 10% where they were full**: `SKILL.md` (71 500), `planning.md`, `browser-techniques.md`, `automation.md`,
  `session-folder.md`, `executor.md`, `browser/playwriter.md` — the validators' numbers, by a deliberate commit, not by a retro.
- **A wide-context search goes through `python3` + `re` on non-Latin markdown too**: `shell-pitfalls.md` — ugrep's complexity
  limit trips on ordinary markdown with multibyte text, not only on minified bundles.

## [0.19.15] — 2026-10-26

### Added

- **Playwriter: multipart bodies, `route.fetch()`, downloads**: `browser/playwriter.md` — a file upload's body is read
  by an in-page `fetch` wrapper, `route.fetch()` is replaced by `route.fulfill` (it crashed the relay once), and `saveAs` falls back to
  the download folder.
- **A requirement's text beside its label is the plan's, word for word**: `report.md` — a qualifier dropped while
  retyping flips the verdict.
- **A number the user reads says what it is**: `SKILL.md`, next to the language rule, and a «Red flags» row — a task, merge
  request or pipeline number carries its kind and title in brackets, in the chat at every mention; `report.md` points there.
- **The manager presses in the executor's tab through the executor's Playwriter session**: `browser/playwriter.md` — one call
  checks the page marker, the identity and the armed interceptor before the click; the request carries session id, marker, selector.
- **A mock that pads a list from a real row keeps its template from a non-empty response**: `browser-techniques.md`;
  `browser/playwriter.md` — a route is re-installed only after `unroute(pattern)` with no handler.
- **A Playwriter CLI upgraded mid-round restarts the relay and drops every session**: `browser/playwriter.md` — the preflight
  version goes into the fingerprint, the restart is dated as a tool incident, tabs are recovered by an in-page marker
  (`window.name`, which survives a reload).
- **A sanctioned probe's body is written out whole**: `manual-brief.md` and a «Body» line in the template's «Sanctioned probe»
  block — each field checked against the knowledge base for a value known to crash or page someone; `planning.md`'s made-up-id
  probe points there.
- **`textContent` returns the tail an ellipsis hides**: `browser-techniques.md`, pointed to from `executor.md` — an
  inventory of visible text checks clipping per item or by screenshot.
- **A call quoted into an automator's brief uses the signature's types**: `automation.md`.
- **A closed task with no body is not «related»**: `report.md` and `SKILL.md` step 4 — a defect is anchored on the
  document that states it, never on a closed task whose title alone shares a word with the defect's source.
- **«Requires context C» is tested by C's absence, not by omitting it**: `planning.md` — a gateway may fill a missing tenant from
  the identity's only membership; one probe at planning, and an identity with zero or several memberships as a start question.
- **A relayed answer to a pause carries a clock time**: `manual-brief.md` — never an estimate, and a late answer is flagged against
  the deadline the pause rested on.
- **A gate is phrased by the property its side effect consumes**: `planning.md` — a gate protecting other objects names what
  is at risk and exempts the snapshot's permanent residues, instead of stopping on a whole class of objects.
- **A mechanism fact names the branch it was read on**: `manual-brief.md` and the brief template — a process history read off a
  success says nothing about the failure path a fix may live in.
- **A retest reads every thread the previous findings went into**: `session-folder.md` — the customer's triage of a layer's
  findings lives in the task where that table was pasted; `report.md` points there.
- **A replicated client artifact is proven first**: `executor.md` — a copy of what a client builds (a signed payload) carries a
  verdict only after the incident's own instance is rebuilt from its parts byte for byte.
- **Version 0.19**: the engine runs in any agent harness through its adapters, and Playwriter is the default browser — the
  harness, browser and install entries of this section.
- **Lessons from the live Playwriter round**: `browser/playwriter.md` — a tab closed from outside is read from inside the page
  (`addInitScript` + `exposeBinding`); `harness/claude-code.md` — print mode stops background subagents after 10 minutes.
- **Onboarding picks and checks the browser**: `/qa-setup` recommends Playwriter, offers Claude in Chrome and Playwright MCP
  only where they are connected, installs the chosen tool as a channel and opens a tab through it in the live check.
- **The profile names the browser tool**: `browser: playwriter | claude-in-chrome | playwright-mcp | none`; the older
  `default`/`dedicated` read as `claude-in-chrome`, no contract bump. A tool the harness cannot run falls back to Playwriter.
- **Browser adapters, Playwriter by default**: `skills/qa/references/browser/` — Playwriter, Claude in Chrome, Playwright MCP;
  what is true of one tool only (budgets, the output filter, the tab group) left `browser-techniques.md` for its adapter.
- **Install on any agent harness**: README gives Claude Code, Codex (`.codex-plugin/`, `.agents/plugins/marketplace.json`) and
  opencode (`.opencode/INSTALL.md`) routes, plus `INSTALL.md` an agent follows in any other harness; Playwriter is the default browser.
- **The engine speaks through the harness adapter**: `SKILL.md`, `qa-setup`, `qa-day` and the references name an action
  by its role — «launch the role», «ask the user», `<plugin root>` — and the adapter says how; `0-session.md` records the harness.
- **Harness adapters**: `skills/qa/references/harness/` — how each harness launches a role, asks the user, finds the
  plugin root and its transcripts; the README says how to tell the harness and the fallbacks when a capability is missing.
- **An invalidation is verified by replaying the old credential**: `report.md` — a sign-out, a revocation or a role change
  that should end sessions passes only when the credential captured before it is refused after it.
- **A customer's order to file a bug is not a violated clause**: `report.md` — where the spec is silent on the ordered aspect, the
  finding goes to the second table with the customer's priority, and the cell asks whether the order outlived the fix.
- **A red flag for the liveness oracle**: `SKILL.md` — «I'll read the task first» is the thought before skipping step 1's first call.
- **Inducing a race deterministically**: `browser-techniques.md` — the spy's wrapper delays one selected response.
- **An issue file for an older finding starts from its latest verdict**: `report.md` — the id is grepped across later reports and
  the knowledge base before the text is written; a requalified finding filed by order names the two clauses that disagree.
- **Tool parameters decode `\uXXXX`**: `shell-pitfalls.md` — an escape typed into a file's content lands as the invisible character;
  double the backslash and scan the file before handing it over.
- **A «no browser selected» reply after a successful selection is the tool losing it**: `browser-techniques.md`, beside «No tab
  group exists» — list the connected browsers before asking the user; the chosen one may already be in use.
- **A title that names the model («as in X») binds every row, refusals included**: `planning.md`, beside the twin search — the
  scope of the model is decided once at planning; a row passed by the model cannot sit next to its refusal declared «not required».
- **The retest table's «Was» names what already held**: `templates/2-manual-task.md` — for a fail row, the previous round's control,
  so old behaviour is not reported as the fix narrowing.

### Changed

- **The report holds a round's findings before its status list goes out**: `automation.md` — the list names ids the user opens the
  report to read; only the automation section waits for the answer.
- **A backgrounded Python script buffers its stdout**: `shell-pitfalls.md` — long scripts run as `python3 -u`.
- **A regression run that fails early leaves its later steps unverified**: `automation.md` — the brief names the step the run reached,
  and the old negatives after it are replayed by hand before the automator starts.
- **A seeding route through the project's test framework**: `manual-brief.md` — the framework's own preconditions (hosts it pings,
  channels its asserts read) are checked at preflight, one call each.
- **A «dead» session is re-checked from a new tab every time**, not only on the first probe: the tab that answered `401` is a
  leftover from then on (`SKILL.md` step 1, `manual-brief.md`).
- **A journal count is read against its scope** — the namespace holding the records on this build — not only its window (`planning.md`).
- **A secret captured only in the page rests where the tool can put it**: a file written unprinted (Playwriter) or page storage under a
  named key (Claude in Chrome) — the route is in `browser/<tool>.md` (`manual-brief.md`, `qa-manual.md`).
- **A stale build can render whole, not only as a white page**: a deep route served from a long-lived cache runs the previous
  build complete — compare `document.scripts` per directly navigated screen and cache-bust each direct navigation
  (`browser-techniques.md`, «Bundle and route discovery»).
- **A non-ASCII Python script starts with a coding line**: the system Python rejects even a valid UTF-8 file written by Write
  when its lines are long (`shell-pitfalls.md`).

### Fixed

- **`session.py max-id` reads the side-findings registry too**: an id assigned only there was handed out again as «next».
- **Review of the multi-harness work**: Claude Code is told by `AskUserQuestion` (older `Task` too); its plugin root comes from the
  skill's base directory; the browser preflight reads the tool adapter first; a clone bump moves both manifests; `transcripts.py`
  exits 1 where no Claude Code transcripts exist; `/qa-setup` offers Playwriter to a `default`/`dedicated` profile.

## [0.18.44] — 2026-10-19

### Added

- **A «harmless» write is a mutation when a concurrent run reads the newest of its kind**: `manual-brief.md`, what goes into
  the brief — report requests or exports go behind the same «run finished» gate as the other mutations, or carry a discriminator.
- **Capturing the page's request bodies from outside the page**: `browser-techniques.md`, intercepting network — where a page-script
  hook runs in an isolated world and sees nothing, a debugger-protocol listener on the tab captures bodies and trace ids.
- **A neighbouring build is «without the task» only when proven**: `planning.md`, the reference environment — dated before the task or
  excluded by a merge base; a task with no merge request is never excluded, and nothing stronger is built on the comparison.
- **An operation the brief misread**: `executor.md`, the round's limits — when the schema shows a write is not what the brief took it
  for, the executor stops that probe instead of inventing a «safer» body under a role the guard admits.
- **An empty list is not junk, and a schema-only operation is placed by its domain doc**: `planning.md`, the order of the
  server-side checks — `[]` may make a handler create defaults; an operation found by introspection enters a sweep by its docs, not its name.
- **A fix that moves a boundary**: `planning.md`, the bug-task checklist — the new boundary (an inclusive end, a new cut-off)
  is a neighbour of its own, probed at the store's precision by closing a window at an existing record's whole unit.
- **An undo that answers success where a refusal was expected**: `planning.md`, the gate before an irreversible step — such a
  gate is phrased by its effect (the object read back unchanged), and dry-called on the round's own object before a shared fixture.
- **Every entry point of a frontend feature**: `planning.md`, recon — presence is checked by the feature's UI strings across the
  served bundle, and every screen they land on gets a scenario of its own.
- **A helper handed to the executor prints the trace id**: the brief's «Carriers» slot — body to stdout, status code and trace id
  to stderr.
- **A run that resumes after a gap reconstructs it first**: `executor.md` — what finished and whether anyone acted is read from the
  object (state, last-modified), then the system's history, before any action, the gap is recorded, and a background logger's
  ceiling is the operation's end plus an hour.
- **A click timed against a running multi-step operation**: the brief's pause protocol gets a «Window in time» line — anchored at
  the previous step's observed start plus the shortest («during») or longest («after») observed duration, never the mean.
- **Four shell pitfalls**: `shell-pitfalls.md` — a buffering stage after `grep --line-buffered` silences a monitor; `"$id:e…"`
  is a zsh history modifier; a credential header never rides curl's argv; a helper resolves its path arguments before its `cd`.
- **The fail-closed wrapper is removed right after its last guarded click**: `browser-techniques.md` — a tab that leaves the tool's
  group otherwise keeps blocking, the user's own actions included.
- **`automation.md` — a change that removes or renames a contract element**: the automator's brief lists every existing test it
  breaks, from a scheduled run on the build with the change plus a search of all test classes, not only the test the manual result named.
- **`transcripts.py` — the retro's numbers from the transcripts on disk**: per manager and executor, time, context peak,
  tool errors, refusals, retries after a failure, compactions. Step 7 runs it, keeps the table in `7-retro.md` (transcripts
  expire) and answers every note: a lesson or a «normal, because».
- **`check_session.py` matches the brief's scenarios against the result's headings**: a scenario id from the brief's `#` column
  that no heading names is reported; the lines that ask a question are listed for the manager. `qa-manual.md`: headings carry the ids.
  A brief that numbers its scenarios bare (`| 3 |`, `| 0a |` with a letter in any script) is answered by `S3` / `S0a` headings.
- **`session.py shot`**: a candidate's screenshot takes the finding's id, its `📎` markers in the folder follow — a marker that
  ends a sentence (`📎 c1.png.`) included.
- **A «Red flags» table at the end of `SKILL.md`**: nine thoughts that come just before a known rule is broken, each with
  what it actually is and the step that holds the rule; `engine-edits.md` sends such a lesson there.
- **Processes are stopped by PID, never by a pattern**: `shell-pitfalls.md` — `pkill -f`/`killall` on the user's machine
  matches their own applications; a hung foreground call is left to time out.
- **An automation price includes the host class's fixed cost**: `SKILL.md` step 5 — provisioning, per-test hooks and
  stabilising reads, read off a neighbouring test's run log.
- **A launch after a wait on the environment re-reads the comment thread first**: `manual-brief.md` («Preflight and
  access») — the team that fixes the environment often posts the contract in the same motion.
- **When and how wide a round runs is a start question** (`planning.md`, «What the plan rests on», pointed to from step 1
  of `SKILL.md`, since the answer decides the folder): a task in testing
  whose other layer is still in development, or a parent with several siblings in testing, is put to the user before planning.
  A layer word the user ties to an instrument («the frontend, in profile X») names where to observe it, not a narrowing.
- **An identity switch that passed before is not cleared for the next one** (`manual-brief.md`, «Your own harness refuses
  a call»; a slot in the brief template's «Pause protocol»): the brief names the fallback for every switch, and an
  irreversible step waits for the switch it depends on. The first fallback is the manager's own session — the executor
  asks with «LOGIN NEEDED: <account>» — and the user logs in by hand only when that attempt is refused too.
- **Two new shapes of «The tracker is searched at step 1»** (`planning.md`): a task's contract may sit in a SIBLING's
  comment thread, searched by the task's own operation and field names before the requirements are rated; and a description
  REPLACED by a sibling's text is recovered from its edit history before «no requirements of its own» is written anywhere.
- **Two output-reading riders** (`browser-techniques.md`, «Output censorship»): a form's state is read as its whole visible
  text, not through a whitelist of expected words; a link that may not be printed is checked inside the tab it opens (status, sha256).
- **An external signer's request is a human click too, free confirmations included**: `manual-brief.md`
  («Your own harness refuses a call») — a page script records or refuses the signer's calls, never originates them.
- **An irreversible step the user sanctioned in chat is the user's click or the manager's call, never the executor's**:
  `manual-brief.md` («A sanctioned mutating probe») and a «Who presses» slot in the brief's «Sanctioned probe» block.
- **A size budget for every catalogue and agent instruction** (`check_engine_edits.py`): each is read whole, so an
  edit past its budget makes room — folds a family, merges a precedent — instead of growing; `engine-edits.md` says so.
- **The form of a rule is chosen by what failed** (`engine-edits.md`, «Before writing»): a rule broken under pressure,
  an output of the wrong shape, an omitted element, a mechanical slip and a situational case each get their own form —
  an entry, a recipe, a template slot, a script check, a condition.
- **`scripts/session.py`**: `next-file` names a round-2+ file, `max-id` finds the highest finding id assigned across
  every report, `sweep` archives past months' folders, rewrites their links and checks every session path resolves
  (`links` on its own); SKILL.md step 2 and the ID numbering call it instead of counting by hand.

- **Two files of a session folder on one number** are refused by `check_session.py` over the folder; round-2+ names come from
  `session.py next-file`, one call per file (`SKILL.md` step 2, `session-folder.md` «Continuing a session»).
- **The read channel for a sanctioned probe's effect is a question of the sanction** (`manual-brief.md`, «A sanctioned mutating
  probe», now eight questions; a «Read channel» slot in the brief template).

- **A mock-up board is read through its structure** (`browser-techniques.md`, «Design mock-ups»): one structure-listing call, read
  from the file the tool saves; frame captions often sit in neighbouring title frames and are matched by coordinates; text layers'
  names are their text, so no code-generation call is needed.

### Changed

- **A bounded poll also exits on an error response**: `shell-pitfalls.md` — a wait loop that only tests its condition spins to
  the limit on a malformed request.
- **The status list precedes the automation question**: `automation.md` and step 5 — before the automation dialog, the round's
  🟢/🟡/🔴/⚪ status list goes to the chat as a message of its own; the dialog's three lines no longer stand in for it. A red flag row added.
- **A fix with a condition of its own is a partial fix, not a new finding** (`manual-brief.md`, the brief template's «Fix scope»):
  the inputs the fix leaves out keep the finding open under its id, narrowed; a new id is only for what it never covered.
- **«Observable» in the automation decision means distinguishable from the build without the task** (`planning.md`): where only
  the branch that behaves as before can be reached, the answer is «no automation» straight from recon — no round is offered to
  look for an oracle.
- **The automator reads `executor.md` too**: its «Contents» is on every automator brief's reading list, read before the first
  assertion — a computed reference value, rendered text and a refused request bite a test as they bite a manual run.
- **`qa-manual.md` holds the executor's procedure again** (29k → ~23k characters): the run's situational lessons — the per-field matrix,
  the retry of a refused operation, single-use artifacts, TTL bisection, a computed reference value, the control experiment, the human in
  the loop, a guard checked on someone else's entity, rendered text — move to a new rules-index catalogue `references/executor.md`, on the
  brief's reading list beside `shell-pitfalls.md`.

- **`SKILL.md` holds the procedure again** (70k → 60k characters): the step-5 lessons move to a new rules-index catalogue
  `references/automation.md`; the container task, the compound and draft verdicts, the parent's scope and «cheap reads first» move to
  `planning.md`; twins of `report.md`, `manual-brief.md` and `engine-edits.md` become pointers; precedents shrink to a clause.

- **The «Contents» of `manual-brief.md` and `report.md` are the rules too** — the manager reads the index with a `limit` at steps 4 and
  6, opens one entry per fired line, and a context-free reviewer reads the bodies against the brief (before the executor is launched)
  and against the report (before delivery). The same scheme as `planning.md` at step 3; `report.md`'s budget raised to 95000.

- **The «Contents» of `planning.md` are the rules, and the manager plans from them** — one line per shape, a trigger and what the plan
  does about it; the bodies are opened per line that fired, and a reviewer subagent reads them whole against the plan once it is written
  (`SKILL.md` step 3). `engine-edits.md` says how such an index is edited; the validator refuses an index line without an arrow.

- **The round's budgets and limits are a section of the brief template**: expendables by the formula, the control instance, parallel
  waits, the spend cap with its cost beside it, the neighbouring contour, reference values, window and focus; five `manual-brief.md`
  entries and the cap section are rewritten around the slots.

- **The scenario table of the brief template has its columns and its mandatory rows**: expected effect with its channel, fixture as a
  selection criterion, acting identity, session-bound, closable alone, disarm after; scenario 0 is the refuting check, the last row reads
  the journal after the negatives; ten `manual-brief.md` entries are rewritten around them into nine (the unstable-access entry
  merged into the order entry).

- **The entry into the environment is an «Entry state» section of the brief template** — the instance id, the identity oracle, whose
  session, the role, the carriers, what to do on a refusal, the values the round depends on, when the requirements were last read; seven
  preflight entries of `manual-brief.md` are rewritten around it, `qa-manual.md` and `SKILL.md` step 4 point at it.

- **A round-2 rename rewrites the links to the old folder name** (`session-folder.md`, «Renaming brings the whole name
  to the convention»): grep the repository for the old name, a sibling session's files included, then `session.py links`.

- **A retest brief has a «Retest» section in the template**: the fingerprint, the fix's scope verbatim, the previous round's verdicts
  line by line, what remains, what is already filed, what is forbidden during a check; `manual-brief.md` «A retest round» is rewritten
  around it, `session-folder.md` and `qa-manual.md` point at it.

- **Issue files are made on request only** (`report.md`): with a read-only tracker the session no longer writes
  `issue-<ID>.md` by default nor offers them; the user asks after reading the report.
- **The action block skips routine** (`SKILL.md`, step 8): no line for pasting the tracker comment or committing the clone; `⚠️` is
  left for a blocked verdict and broken access.
- **A «dead session» verdict comes from a fresh tab only** (`manual-brief.md`, preflight): an identity call from a tab left over
  from an earlier round can answer `401` while the session is alive.
- **One screenshot per frontend candidate, nothing else saved** (`qa-manual`, the brief template, `manual-brief.md`); a backend
  finding's cell carries no `📎` marker (`SKILL.md`, step 6).
- **The pause protocol is a section of the brief template**, not a catalogue entry: `templates/2-manual-task.md` carries the
  request line's fields and what the executor does after the pause; the `manual-brief.md` entry keeps the manager's half and
  the precedents.
- **Recon facts are a table of the brief template** with a kind, a source, a date and a boundary per row; five
  `manual-brief.md` entries on what recon may hand over become one family, «What a recon fact may claim».
- **Open hypotheses and the sanctioned probe are sections of the brief template**: the eight shapes of «handed over as a
  question» and the six questions of a sanctioned mutation are filled in, not remembered; their `manual-brief.md` families
  keep the precedents.

### Fixed

- **Long typed strings are not exact, and a drawer can resize the screenshot frame** (`browser-techniques.md`): a length
  boundary is reached by a fill plus typed tail with `value.length` read back; the fresh screenshot is taken after a drawer opens.
- **A page-script call is sized for ~30 s** (`browser-techniques.md`): the ~45 s budget is not reached in practice — a ~36 s
  call was already cut off.
- **A candidate's screenshot is a `zoom`, readable**: `qa-manual.md` saves a lossless PNG of the region, at the display's pixel
  ratio, instead of a plain screenshot, which came back shrunk and, with `scale` below 1, unreadable; `check_session.py` flags a
  JPEG under 1000 px wide and an extension that does not match the file's format.

## [0.17.56] — 2026-10-05

### Added

- **A device-class branch reached by spoofing detection**: `report.md` (the appearance entry) — proves the branch
  exists, not what that device's user sees; check the screen at that device's width before writing findings there.
- **The pause protocol: a session that dies, a human's reload, one target**: `manual-brief.md` — re-entry in a separate
  tab, the page holding an unsaved artifact is never navigated or reloaded; an in-page recorder is guarded by «do not
  reload» and re-armed after; the request names the only target where confirming is allowed.
- **A probe that is accepted and starts a background process**: `manual-brief.md` («A sanctioned mutating probe»,
  now six questions) — the executor records the process and leaves the decision to the team.
- **Asking the user to create an instrument**: `planning.md` («The human's instrument has PROPERTIES») — say what
  it is for, what to name it, and that its secret is not wanted.
- **A blocked value is unmeasured**, a lost tab group is reselected by device id, a tiled hidden-tab screenshot
  is retaken with `scale`: `browser-techniques.md`.
- **The manager reads the shell pitfalls too**: `SKILL.md` step 0, `shell-pitfalls.md` header.
- **A scenario that needs a NEW login is a human step**: `planning.md` («A step that requires typing a
  financial or credential-shaped value») — a sub-user or a narrower-role account the environment lacks is
  registered by the user before the round; the brief hands over the identity, not the sign-up recipe.
- **A no-requirements round: its twin first, a case on invariants**: `planning.md` («the task has NO
  requirements at all») — a twin found by title in a neighbouring project gives the reference spec; the case
  holds only the invariants, behaviour awaiting the analyst stays out.
- **A check with two carriers of one proof is probed with the pair that disagrees**: `planning.md` («The main
  run and its control») — the required carrier wrong beside the old one right shows whether the server
  combines them by «or»; single-carrier matrices cannot.
- **The result's headings are listed against the brief's steps before acceptance**: `manual-brief.md`
  («Accepting the result») — a step with no section is missing evidence, whatever the summary cites.
- **Mid-file edits of the result go through Edit, not a slicing script**: `qa-manual` — a forgotten tail
  term silently truncates the file; re-list the headings after any scripted write.
- **A contradiction between the task and a later neighbour is reconciled before it is asked**: `planning.md`
  («The tracker is searched at step 1») — a later text by the requirements' owner is the answer; only its residue
  becomes a question, and the reading a preflight check.
- **An automation price is computed, not guessed**: `SKILL.md` step 5 — the waited-on operations times the
  durations the manual result measured, plus propagation lags, before the figure is put to the user.
- **A manual scenario keeps its discrimination in the autotest only if the brief restates it**: `planning.md`
  («The main run and its control», degenerate oracle) — ask of every step whether it would fail on the
  build without the task, given the state the host test leaves behind.
- **A recon link between two records is joined by id, never by time**: `manual-brief.md` («What you
  have not checked yourself is handed over as a question») — a value matched to an event, or a change
  to an actor, by a coincidence on the clock goes into the brief as an unjoined hypothesis.
- **No session-folder paths in test code**: `qa-automator` — comments, javadoc and disable reasons
  name the fact, not the folder it was found in; the way back to the evidence is the case link and
  the task id.
- **The restore of a shared fixture is timed by the decision, not the trigger**: `planning.md` (flipping a
  setting inside a window) — a disarm «right after the operation» re-arms the setting before a lagging
  decision reads it; `manual-brief.md`'s «disarmed the moment its scenario is done» now points there.
- **Every carrier of one state is counted from the schema**: `planning.md` («The main run and its
  control», «the field is not saved») — a scan for every field returning the type, not only the
  endpoints the task names.
- **Screenshots of on-screen defects**: the manual tester saves one per candidate into the session's
  `screenshots/`, the manager renames it to the finding's id and the report cell names it as
  `📎 <ID>.png`; `check_session.py` confirms every marker resolves to a file.
- **Reading-list partition and the bulk dump on a page-session contour**: `manual-brief.md` —
  the shell pitfalls stay before the session-bound block whenever it touches the shell; a dump
  reachable only through the page lives in the page's memory, derivatives go to disk.
- **A precision fix is calibrated on the old build first**: `planning.md` («The reference
  environment») — when the fixed build rounds its own read channel, the old build is the only
  place the oracle can be calibrated; accumulating series, one account per series.
- **The automation question travels with the round's result**: `SKILL.md` step 5 — three
  lines (the change and its merge state, the verdict, what the test would assert) above the
  options, since the user has not seen the delivery yet; a reply that is itself a question is answered,
  then the choice is put again — it is not acted on.
- **The old build's own logs as a reference**: `planning.md` («The reference environment») —
  a low-traffic service may still hold the previous build's records on the environment itself.
- **zsh's special parameters** (`path`, `status`, `argv`) that a helper must not use as names, `local`
  included: `shell-pitfalls.md`.

### Changed

- **The `SKILL.md` budget is 70k characters** (from 66k) — the file had reached 65.8k.
- **An unnamed finding is read as «left out of the fix» only if it ever reached the tracker** —
  one the customer never pasted stays in the table and goes into this round's comment.
- **Tabs of headless libraries: `focus()` and a real click after the pointer sequence**, since
  which one works changes with the library's build.
- **Dating the build: the replaced bundle can be pulled from a browser cache**, and two builds
  are diffed by their literals, not by minified code.

## [0.17.39] — 2026-09-29

### Added

- **`references/browser-techniques.md`** — browser recipes that projects kept in their
  profiles. The brief names the sections a round needs.
- **`references/api-techniques.md`** — request-level recipes for any round with API calls, shell
  rounds included; its «GraphQL» section is named only for a GraphQL API.
- **`references/shell-pitfalls.md`** — macOS/zsh harness pitfalls for both executors, waiting
  included, in one place instead of two agent prompts.
- **~100 process lessons moved in from project profiles**: retest dating, asynchronous
  read-back, identity per contour, consuming oracles, browser-tool quirks, a goal verdict.
- **A second findings table, «Findings without a violated clause»**: requirements gaps,
  blocking known defects, latent defects. The first table keeps only quoted violations.
- **More browser and shell recipes**: the ~1000-character output cut, the Apollo cache as a
  totals oracle, an expired session that still shows data, the SPA catch-all, alias batches,
  a secrets file inspected with its values replaced rather than masked by guessed key names,
  per-call unique temp files for a helper that runs in two processes at once.
- **Recipes for design mock-ups and the stale-bundle white page**; the output filter blocks
  the reply, not the execution.
- **Write-probe hygiene** for `qa-manual` (snapshot first, read back after every write) and an
  identity check before an irreversible call for `qa-automator`.
- **Security findings**: severity against the standard, a bypass proven by a symmetric
  before/after set.
- **Report sections «Closed by a development decision» and «Awaiting the analyst's decision»**:
  a decided item is not a finding; a scope a comment left open awaits the analyst.
- **A partly covered case names its manual steps**: `qa-automator` sets the automation flag and
  writes the coverage boundary into the case, drawn from the test's code rather than the brief.
- **Planning lessons**: a permissions fix dated by a call on a non-existent id, a fixture built
  through an admin API diffed against a working object, the operation that really is irreversible,
  a reported number searched for in the reporting layer, a component with no executions dated
  by its neighbours, a fix meant to let a workaround be removed branched on the workaround's state,
  a deploy behind a gateway dated by the round's own executions rather than the router's schema.
- **Retest and reconciliation lessons**: a finding closed in passing by a neighbouring session is
  closed only for the halves it measured; a value stored at the event is retested on a fresh record.
- **Window and lever lessons**: a short-lived window is sized by its shortest run and prepared in
  full before its trigger; a lost event is manufactured by suppressing one subscription, not the handshake.
- **A `pass` about the other side** («the remote device switched», «the peer accepted») rests on that
  side's own signal, not on the client's state.
- **Browser and API recipes**: screenshot-first batches when the selected tab drifts, a feature
  gated on tab visibility, a write-then-read helper that checks the read's own status, a
  substitution that fakes an ABSENT object by replacing the `null` whole.
- **`references/engine-edits.md`** — how a retro with an engine clone edits the engine: find the
  twin entry first, rewrite rather than patch, a CHANGELOG line, the checks, a fresh-eyes review.
- **`validate-plugin.py` checks the edit in progress against HEAD**: a bump without CHANGELOG, an
  engine change without a bump, a new entry without an index line, a stale count in words.

### Changed

- **The manager's address probe hands over the values it saw**, not only that the fields' keys exist —
  an empty field on one endpoint is visible in the probe already.
- **A ready-to-paste issue file carries the finding's id in its body**, so the filed task is
  found by id later.
- **The step-1 tracker search also reads task descriptions**: an entity specified inside a
  module-titled spec is found there, and that spec says what a field is for before the report does.
- **Profile contract 7: runs leave nothing in CLAUDE.md.** The environment's state lives in
  `<sessions>/environment-state.md`, read at planning and by the executor's sanity check.
- **The registry is a table and nothing else**, per `templates/registry.md`.
- **One defect, one id; two defects, two ids.** A finding split across layers keeps its id for
  its own half.
- **A requirement whose surface is missing is sorted in one order**: a live carrier task gives
  a line under the table, no carrier gives an analyst's gap, own scope gives a FAIL.
- **A round is a browser round by its instrument**: an API round from the page console gets
  `browser-techniques.md` too.
- **The one repeat of a refused mutation is made by the manager**, in its own session: a
  permission relayed to the executor does not reach the executor's classifier.
- **A fixture that changes shared behaviour is disarmed right after its scenario**, not in the
  final cleanup; `localStorage` keys are named per run and removed by exact list.
- **Harness refusals are one family** in `manual-brief.md`: a permission buys one repeat, only
  a harmless call is reworded, a refused mutation never is.
- **A brief on a fragile session splits its reading list** into «before the session-bound steps»
  and «after»; `qa-manual` reads it in that order.
- **A merge into `main` is a release.** Work goes to `dev`; the merge tags the version and
  publishes the release. See CONTRIBUTING.md.

### Fixed

- **The leak checker covers more than task ids**: hosts and URLs, emails, legal entities, IPs,
  home paths, entity ids, secrets and a private denylist, over the files and the published history.
- **Example names that traced back to a project** (skill names, domain vocabulary) are replaced
  with neutral ones.
- **A fixed finding leaves the table**, and one that breaks again returns under its own id
  as «regression R<n>».
- **Agent frontmatter is valid YAML.** The `description` of `qa-analyst` and `qa-manual` held
  an unquoted colon, which strict parsers reject.

## [0.17.0] — 2026-09-24

Two layers of rules. **Profile contract 6**: `/qa` reports the profile as behind, and
`/qa-setup` migrates it.

### Changed

- **Engine lessons apply from the next session, without a clone.** They go into
  `.claude/qa-cube-feedback.md` next to the profile, and every session reads its open rows.
  Before, they sat in `<sessions>/engine-feedback.md`, which no session read.
- **Every rule lives in one layer.** Rules true only for this project go into the profile, and
  rules true for any project go into the feedback file. A lesson with both halves is split.
- **`/qa-setup`**: a row that has arrived in the engine is closed and no longer read. Past
  15 open rows, it offers to hand them upstream at every update.

### Migration (contract 6)

`/qa-setup` moves the feedback file to its new place, and moves the profile's universal
rules into it.

### Also in this version

Retro patches 0.16.1–0.16.34: entries in `planning.md`, `manual-brief.md`, `report.md`.

## [0.16.0] — 2026-09-17

First public release. Nothing is asked of the projects already running the engine: the
profile contract is untouched, so `.claude/qa-profile.md` stays as it is. This version also
folds in the patches 0.15.3–0.15.7, which were cut by retros without a section of their own.

### Added

- **The fixer's correction to the description of YOUR previous finding is quoted as theirs,
  never adopted as the round's expected state** (`manual-brief.md`). A team that accepts a
  finding often amends how it was described, and the amendment arrives with the authority of
  whoever owns the code — so it slides into the brief and the executor ends up measuring
  against the author's model instead of against the requirement. Quote it verbatim, attribute
  it, name the observation that settles it. Precedent: a fix comment said a safety pause
  «never engaged once»; the retest found it engaging and clearing normally, and the whole
  block had been framed around the author's version.
- **A lever that works can still be unable to produce the state a scenario needs — check
  what it CONSERVES, not only that it moves** (`planning.md`). A transfer conserves the
  total, a reassignment conserves the count, a rename conserves everything but the label, so
  «empty both warehouses by moving stock between them» is not hard but arithmetically impossible.
  Where the lever only redistributes, the state is usually reachable from the other side.
- **A lever handed over BY THE USER is verified at preflight like any other, and a
  credential is only half of one** (`planning.md`). The value's authority exempts it from the
  control experiment it most needs; and it is exercised through a contract of use — which
  header carries it, which bytes it signs, whether a timestamp participates — which has to be
  asked for in the same breath as the value.
- **Provenance of the fixture is established before an autotest is promised, and a fresh
  deploy dates more than the code** (`planning.md`). A manual round needs the lever to exist
  today; a test needs it to exist after every deploy. An object somebody configured by hand
  is a finding about the delivery, not a note about the round — and the deploy that makes the
  build verifiable is commonly the one that wiped the data the brief's fixtures name.
- **Two numbers from different sections of the brief are multiplied while slicing**
  (`planning.md`). A setting flipped inside a window of the process is unrunnable when its
  propagation lag exceeds the gap between the phases; a scenario whose running time
  approaches the lifetime of its access renews that access inside the scenario rather than
  around it. Both figures are normally already written down, in sections that never meet.
- **A checklist item carries the framing its finding will inherit** (`planning.md`). A
  regression checklist grows from requirements and from observations of how the product behaved
  last time; written down they read identically, and a finding then goes out as «violates clause
  N» when clause N never said that. Mark the source of every expectation, treat a mismatch on an
  observation-derived item as a question for the analyst rather than a defect, and re-read the
  cited clause verbatim before assigning a priority. Precedent: an item lifted «and the status»
  from a knowledge-base line and cited an access matrix that was silent on the screen's contents;
  the Major regression had to be requalified to Minor along with every derived artifact.
- **A guard you could not satisfy is not a defect until the LEGITIMATE caller fails it too,
  and retest verdicts are transcribed from the executor's own table** (`report.md`,
  `SKILL.md`). A trail of refused attempts establishes that this caller was refused, which is
  what a working guard does; one execution of the real thing dissolves the candidate into a
  blocker of the round. And on a retest the previous report is the richer document, which is
  exactly why a shifted row gets carried across in its old framing — copy the verdicts
  mechanically, then reconcile the totals against the executor's count.

## [0.15.2] — 2026-09-15

### Added

- **A hypothesis read out of minified code is handed over as the excerpt, not as its meaning** (`manual-brief.md`, «What goes into the
  brief»). Recon on a bundle yields quotable strings plus control flow that has to be reconstructed by eye from renamed identifiers — and
  the brief flattens the two, so the manager writes down what they concluded the code does. That conclusion carries an unverified model and
  is worse than no hypothesis, because the executor spends probes on the invented branch. Precedent: a brief described a label as produced
  through a lookup with a fallback, so a collapse of several statuses into one caption would only appear on a missing key; the code held a
  plain conditional, the collapse was the main branch, and probes went into disproving the fallback theory first.
- **«First the batch capture» describes the wrong volume when only PART of the round depends on the fragile access** (`manual-brief.md`,
  «Preflight and access»). Where one contour hangs on a short session and another has its own credentials, the honest partition is «what
  dies with the access» against «what can be done at any time», and it cuts across the capture/interact line: the session-bound contour's
  interactive scenarios outrank the independent contour's snapshots. Precedent: an executor deliberately departed from the briefed order
  for exactly this reason and recorded why.
- **When the manager's own tooling refuses the re-verification of a cancellation, the boundary is published rather than papered over**
  (`manual-brief.md`, «Accepting the result»). The claim «the destructive operation now refuses» can only be re-run destructively, which a
  safety guard may block. Take every independent read that constrains the claim, keep the executor's evidence attributed to them, and write
  the split in the report in one sentence. Precedent: a re-run of a delete mutation was blocked by an irreversible-deletion guard;
  acceptance closed the gap with reads in two contours plus an explicit line about whose evidence the refusal texts were.
- **«The channel does not exist» is asked of every contour — visibility is scoped per identity, not per environment** (`report.md`, «What
  "not covered" is allowed to claim»). An empty listing under the credentials the round happens to hold is a fact about the identity that
  asked; the give-away is that the round holds two ways in and consulted one. Where contours disagree, the disagreement is itself the
  finding. Precedent: «no delivery channel is configured» came from an empty listing under a client's API key, while the admin
  contour showed two active subscriptions of that same client, one of which had accepted four deliveries from the round's own actions.

## [0.15.1] — 2026-09-15

### Added

- **A round on a task with NO requirements at all** (`planning.md`, «What the plan rests on»). The degenerate case of a `draft` verdict —
  an empty description, no acceptance criteria, no comments, nothing but a title — is a different kind of round, not a weaker one: there is
  no expected result, so every observation fits both «works» and «broken», and an executor left to their own judgment invents the missing
  expectation and files it. The entry fixes the two moves that keep such a round honest — say in the brief that no verdict on the subject
  will be passed, and enumerate in advance the defect classes that survive any answer (internal inconsistency, a divergence between what the
  system records and what it does, outright failure) — plus the two riders: measure the cost of each answer in the same round, and hand the
  case over as a candidate with its expected result open instead of canonising behaviour that may be the defect.
- **An oracle read off a FIELD NAME is a third kind of recon constant** (`manual-brief.md`, folded into «recon constants are two kinds»).
  A pair of fields whose names promise exactly the distinction the round needs comes from the same schema as the real contract values and
  inherits their authority, while being a guess about semantics — and live data will not refute it in advance, because on the records
  available at planning time the two fields are equal. Such an oracle is handed over as a hypothesis with its own failure sentence, and never
  as the primary one.

## [0.15.0] — 2026-09-15

### Changed

- **The lesson catalogues are organised into families.** `planning.md`, `manual-brief.md` and `report.md` had grown to ~35 000 words read
  in full every session, and the cost was not the number of rules but the repetition: twelve entries across three files each explained, from
  scratch, that «not covered» is a claim verified by trying; six explained the order of the server-side checks; six more, the fingerprint of a
  build. Those are now **families** — a head entry stating the mechanism once, with its shapes under it, each carrying only what is particular
  to it plus its own precedent. Thirteen families in all (the reference environment, the order of the server-side checks, searching the tracker
  at step 1, dating the build, the main run and its control, «not covered», the gate before an irreversible step, what you have not checked
  yourself, a sanctioned mutating probe, the observation channel, the executor stopped, the first bold sentence, the table copied out whole).
  No rule and no precedent was dropped — the entries the families replaced were verified one by one. The contents blocks now list single
  entries first and families after, so a family is found and read whole.
- **The retro's addressing rule gained the finer half** (`SKILL.md`, step 7): a new lesson either stands alone or joins a family, and where a
  family already states the mechanism the entry says only what is particular to it. Three entries in one catalogue sharing a mechanism are a
  family, not three entries — which is how the catalogues doubled once already.
- **The finale repeats the whole result delivery under a «Test results» heading** (`SKILL.md`, step 8). The results are delivered at step
  6.5, before the retro, and the retro that follows is minutes of edits across the engine, the profile and the knowledge base — so whoever
  comes back once the session has finished lands on a screen of housekeeping and has to scroll up for the verdict. The finale's order is now
  fixed: Test results (the status list with its icons, the verdict per task, the findings with priorities, the answer to the session's
  question, what stayed uncovered, the tracker comment, plus what was automated and the path to the session folder), then the retro edits,
  then the action block. It is a verbatim repeat, not a digest — a digest is exactly what sends the reader back up the scroll. The detail
  still lives in `99-report.md`, and the icons still stay out of every file.

## [0.14.1] — 2026-09-15

### Added

- **The round's status list opens the chat delivery.** The manual tester already returns a verdict per requirement out of four values, and
  until now the user met them as prose. They are now rendered as one line per requirement — 🟢 pass · 🟡 partial · 🔴 fail · ⚪ not covered
  with its reason in the same line — so the round is legible before the findings are read. Greens are listed one by one up to five and
  collapse into a single count past that: a screen of green buries the two rows that needed reading. In round 2+ a changed verdict carries
  its transition («🟢 FR-5 — was 🔴, fixed»), which is exactly what a retest is read for. **The icons never enter a file**: the report is
  copied into the tracker whole, where an emoji fares as the HTML in a cell does, and every line must read correctly without its icon — a
  terminal may not render it and a reader may not separate red from green.
- **Every entry point closes with an action block: `⚠️` and `💡`.** `⚠️` means «I cannot close this without you», `💡` means «worth doing,
  safe to ignore», and each line states an action rather than a problem — «Paste the comment into <task>: the tracker token is read-only»,
  never «no write permission». The engine already produced plenty of such requests and scattered them through prose; they are now one block,
  in one place. **`⚠️` is rare by rule** — zero or one line is a normal round — and the instruction names the only three things allowed to be
  red: a deliverable only the user can land, a verdict blocked on someone else's decision, and access that must be fixed before the round
  closes. Everything else is `💡`. If everything is urgent then nothing is, and a red line that proves optional costs the trust of every red
  line after it. The block appears at the end of a `/qa` session (and in a message where it stops and cannot continue at all — the same
  statement), at the end of `/qa-setup`, and after a `/qa-day` digest, where an empty block is simply not printed. Subagents print none:
  they never address the user, which keeps `⚠️` rare by construction rather than by discipline.


### Changed

- **Step 9 became a fifth reference catalogue, and three findings paragraphs moved into `report.md`: `SKILL.md` is back to 54.4k of its 64k
  budget** (from 58.8k). `references/after-delivery.md` is read **by trigger** — the moment the user says something once the report is
  delivered — which most sessions never do, so most sessions stop paying for it; the step keeps only what decides the first two moves (a
  question is answered, an objection is re-checked by your own eyes before anything is edited) and points at the file for the rest. The
  three paragraphs about shaping a finding for the tracker — the title line, the table surviving a copy-paste, what goes to the
  side-findings registry instead of the report — moved into `references/report.md`, which step 6 already reads whole, so the move buys
  headroom and legibility rather than tokens; saying which is which matters, because the budget exists to stop the manager paying for
  lessons that do not apply to the round in front of it.

## [0.13.0] — 2026-09-14

### Added

- **`skills/qa/scripts/check_session.py`: the checks the engine used to ask an agent to perform by eye.** Three rules stated in prose and
  enforced by nothing — no secret value in a session file, every table row carrying the same number of `|` as the separator, no finding's
  cell over ~850 characters — are now a script the pipeline runs: at step 4 and step 5 over an executor's result before the manager reads
  it, and at step 6 over the finished report before it is delivered. Step 6 had literally asked for «the two-line check over the finished
  table»; a stray bar shifts the columns invisibly in a rendered preview, and an oversized cell comes back from the customer. The secrets
  half matters most: the rule is repeated in four instructions because an instruction was the only thing enforcing it, while session
  folders are committed into the customer's repository and backed up off-site. It catches assigned credentials, bearer values, JWTs,
  private-key blocks, cloud and forge tokens, and one-time links (a magic link is a credential too, even one the executor requested
  themselves), while the masked forms the engine mandates — `<TOKEN>`, `***`, `$VAR` — stay quiet.
- **28 tests for it, paired by design.** A checker over somebody else's writing fails two ways, and only one is visible: it can miss a
  token, or it can fire on correct work and be switched off within a week. So every «must be caught» case has a «must stay quiet» twin, and
  one test runs the whole engine corpus — the largest body of correct prose available, full of masked credentials and wide tables — and
  requires silence. It caught a real false positive: the first rule flagged the phrase «a wall the executor cannot pass: signing a
  transfer» in the lesson catalogue, which is how the value-shape guard (letters **and** digits) got in.
- **`ROADMAP.md`: what is deliberately not built yet, and why.** `/qa --plan` with a checkpoint on the first session in a project,
  `/qa-doctor`, a budget for the round, `qa_day.py --registry` — each with the gap it closes and the shape it would take, plus a «not
  planned» section (a web-tester role, parallel executors, a schema for the profile) so the same proposals stop being re-litigated.


## [0.12.0] — 2026-09-14

### Added

- **38 unit tests for `qa_day.py`, and CI now runs them.** The digest is the only real code the plugin ships, it is parsing end to end,
  and nothing checked it: CI compiled no Python at all and the shell check covered `.sh` only. Parsing does not fail loudly — a parser that
  quietly stops recognising a file prints a shorter digest, and a shorter digest looks exactly like a quiet day. The cases pin the rules
  the skill file states out loud (the day comes from the folder name and never from an mtime; task ids come from the folder name and the
  passport's title only; both folder levels are walked; a localized passport is parsed by structure, not by caption; the fenced tracker
  comment is not repeated in the tail) plus the shapes live projects actually hold — legacy file names, a numbered report from an older
  scheme, a profile with `sessions: none`, a folder with no passport, a root that is not a directory. `validate.yml` gained two steps:
  `compileall` over every tracked `.py`, and `python3 -m unittest discover -s tests`. Unlike the eval suite these are free and
  deterministic, which is exactly why they belong in CI and the evals do not.
- **An eval suite: five behavioural cases over the decisions the engine most easily loses.** Everything CI checked until now was
  structure — file names, frontmatter, the size budget, the absence of project identifiers — and structure cannot tell you whether a rule
  still fires. `evals/` holds a case per invariant: a session refuses to start without a profile and points at `/qa-setup`; a profile of
  `none`s is honoured (no autotest, no case, no tracker comment promised, and the mode asked about); `language: ru` governs the output even
  though every instruction in front of the agent at that moment is English; a second round lands in the existing session folder and updates
  the one `99-report.md`; an `engine-clone` pointing at the plugin's installation is refused and the lesson is re-addressed. Each case
  builds its own fixture project with a scaffold script, and everything in the fixtures is fictional — the no-identifiers rule covers the
  suite too. It is deliberately **not** wired into CI: every run is a real Claude session on a personal credential, so the suite is a
  pre-release gate a human runs (`claude plugin eval . --scaffold --allow-tools Write Edit`, a measured $3.50 for a one-run
  pass), documented in CONTRIBUTING and in the suite's own README.
- **A fourth reference catalogue, `skills/qa/references/session-folder.md`, and step 2 shrinks around it.** The step had grown to 9.4k
  characters — the monthly sweep with its link-fixing passes, the retest specifics, the migration of folders from older naming schemes —
  and the manager paid for all of it in every session, including a first round in an already-swept month where not one of those situations
  occurs. The situational half moved out with its precedents intact, and **unlike the other catalogues this one is not read once per
  session**: step 2 names three triggers (the sweep actually moved something · a session for this task exists · the folder holds old-scheme
  files) and each owns a section. `skills/qa/SKILL.md` is back to 55.9k of its 64k budget, from 60.0k.
- **The plugin manifests carry what a public listing reads.** `plugin.json` gained `homepage`, `repository` and `license`, and its keywords
  were widened; the marketplace entry gained `$schema`, `category: testing`, `homepage`, `author`, a fuller description and keywords. The
  field names are the ones attested in marketplaces in the wild, not invented.
- **The engine now knows when it is behind, and `/qa-setup` is what updates it.** Nothing updates a plugin on its own, so a
  user who installs qa-cube once stays on that version forever while the engine moves on, and no part of the flow ever said
  so. Step 8 of a session now compares the installed `version` against the upstream `plugin.json` and prints a single
  optional line when it is behind; every failure of that check (no network, a 404, a slow answer) is passed over in silence,
  because a courtesy fetch may not add noise to a session's finale. `/qa-setup` gained a step **−1** that actually performs
  the update, then reads `PROFILE-CONTRACT.md` from the newly installed directory rather than from its own root — the update
  applies only after a restart, so a run that migrated a profile against its own stale copy of the contract would quietly
  write yesterday's `contract-version` into it.
- **`<sessions>/engine-feedback.md`: engine lessons stop evaporating for anyone without a clone.** A retro used to write
  process lessons «into the local qa-cube clone», which only exists for someone developing the engine. For everyone else
  `engine-clone` pointed at an installation — the marketplace copy (no `.git`) or the version cache (a flat copy the next
  update writes past) — so the edit disappeared without an error while the version bump was reported as if it had landed.
  Step 7 now verifies the address before touching anything (the directory exists, holds a `.git`, and is not inside
  `~/.claude/plugins/`), and without a valid clone the lesson is re-addressed instead of applied: whatever can be phrased
  through the project goes into its profile or skills, where it works from the next session, and the universal remainder
  becomes a row in `<sessions>/engine-feedback.md` with the plugin version it was written under. Rows are never deleted.
- **`/qa-setup` reconciles that log after an update and, rarely, offers to hand it over.** Open rows recorded under an older
  version are checked against the freshly installed engine; whatever arrived moves to a «Closed» block with the version it
  arrived in — the only place a user sees their own observation land in the original. When three or more rows remain open,
  the onboarding offers **once** to pass them upstream: anonymised text plus a link to the issue tracker, with the posting
  left entirely to the user. The offer and any refusal are recorded in the file's header, so the next one waits for three
  new rows — a request repeated at every run stops being an invitation.

### Fixed

- **The session-rename hook no longer breaks every prompt where `jq` is missing.** `UserPromptSubmit` carries no matcher, so the hook
  script runs on every message and decides «is this /qa?» only after parsing the payload — with `jq`. Without it the script died at that
  first parse, before the early exit, so an ordinary message in an unrelated project earned a `jq: command not found` and exit 127, every
  time. A `command -v jq || exit 0` guard turns the absence into a silent no-op: the session is not renamed, nothing else is affected. The
  cost of the hook itself was measured at the same time and is ~9 ms per prompt, so the early exit needed no further optimisation.

### Changed

- **The README shows the product instead of describing the architecture.** It opened on what the engine *is* — a portable engine, one
  flow, many projects — which answers a question nobody has before they have seen the thing work. It now opens on what a session does,
  then shows it: a 60-second quickstart, the session folder as it actually looks after two rounds, and an excerpt of the report with a real
  findings row, rendered from the engine's own template so the picture cannot drift from what it produces. A **«When you don't need this»**
  section was added for the same reason — a project with no tracker and no environment, a one-off check, and a team that wants a different
  process are all honest non-fits, and saying so costs less than a disappointed first session.
- **The identifier check now also scans `.py`, `.yaml` and `.yml`.** It was written when the engine was markdown and shell only; the eval
  suite and the tests added case files and fixtures, and a fixture is precisely where a real project's task id would get pasted in without
  anyone noticing.
- **The «Boundaries» section no longer promises a web-tester role that is never coming.** It claimed browser testing was «outside the
  starting composition», while the `browser` capability, the manager's preflight at step 4 and a whole section of the `qa-manual`
  instruction had been doing UI checks all along — a reader who opened that section first would conclude the engine cannot test a frontend.
  Browser work is stated as belonging to `qa-manual`, and the sequential-executors rule keeps its own rationale instead of resting on the
  arrival of a role that does not exist.
- **`engine-clone` now defaults to `none`**, and `/qa-setup` asks for it outright («do you develop the engine itself?»)
  instead of proposing the plugin's own root — `${CLAUDE_PLUGIN_ROOT}` resolves to the install cache, so that default was
  wrong for every user but the engine's author. The key keeps working exactly as before when it names a real clone; the
  profile contract is unchanged and needs no migration.

### Changed

- **Step 9 became a fifth reference catalogue, and three findings paragraphs moved into `report.md`: `SKILL.md` is back to 54.4k of its 64k
  budget** (from 58.8k). `references/after-delivery.md` is read **by trigger** — the moment the user says something once the report is
  delivered — which most sessions never do, so most sessions stop paying for it; the step keeps only what decides the first two moves (a
  question is answered, an objection is re-checked by your own eyes before anything is edited) and points at the file for the rest. The
  three paragraphs about shaping a finding for the tracker — the title line, the table surviving a copy-paste, what goes to the
  side-findings registry instead of the report — moved into `references/report.md`, which step 6 already reads whole, so the move buys
  headroom and legibility rather than tokens; saying which is which matters, because the budget exists to stop the manager paying for
  lessons that do not apply to the round in front of it.

## [0.11.0] — 2026-09-10

### Added

- **A new skill, `qa-day`: the digest of a day's (or a week's) test sessions across projects.** The engine already lays
  the work out into session folders but had no answer to «what did I test today», so every consumer wrote that sweep by
  hand — pure mechanics over the engine's own file scheme, which is where it belongs. `SKILL.md` plus a stdlib-only
  Python 3 script (`skills/qa-day/scripts/qa_day.py`, called through `${CLAUDE_PLUGIN_ROOT}`): several project roots in
  one run, `--date` / `--days N` for the window, and a secondary `--task <ID>` mode for «the task has left the testing
  status, what did its session end with». It reads the sessions path from each project's profile (`sessions:`, falling
  back to `docs/test-sessions/`), walks both levels (the live root and the month archives), takes the passport and the
  report under the current names and the legacy ones, and prints the facts for the agent to retell in the project's
  `language`. Nothing is written anywhere and no profile key is introduced — the skill works the moment the plugin is
  installed, with no onboarding question of its own. Two parsing rules are load-bearing: the day of a session is the
  date in its **folder name**, never a file's mtime (an mtime digest counts a typo fix as a round), and a session's task
  ids come from the folder name and the passport's title only, never from the passport's body (whose text lists parents,
  neighbours and past rounds). A localized passport is parsed by the template's structure rather than by field captions,
  and findings are counted off the untranslated `Blocker/Critical/Major/Minor` scale, so the digest works in any project
  language.
- **`/qa-setup` now closes a first onboarding with a short briefing instead of a profile listing.** The person has just
  configured a tool they have never used, and the listing answers «what did you write down», not «what can I do now»:
  the new final step prints ~20 grouped lines in the project's language — how a session is started and how the next
  round of the same one is run, the day digest (already working, nothing to configure), that `/qa-setup` is safe to
  re-run and also migrates a profile to a newer contract, what happens by itself (the subagent roles the profile
  declares, the session file scheme, the mandatory retro), what to edit by hand (the profile and its subfiles are
  ordinary markdown; `language` sets the output language) and how engine edits reach a project. Precedent: an onboarding
  that ended on the profile listing was followed by the question «and what do I type to start a session». In update mode
  the memo is not repeated — the closing is one line about what changed.

- **A round about APPEARANCE settles the window and the focus with the user at preflight.**
  Where the round observes through an environment the user also works in, «may the executor
  resize it and take the focus» is a load-bearing condition, not a detail: asked late, the
  restriction arrives as a scope correction after the measurements are already spent. The
  request is «do not work in this environment for the duration of the round», not «keep the
  window in front», and the ban on taking the focus programmatically goes into the brief from
  the start, with what to do instead. Precedent: both corrections arrived mid-round, and the
  whole width-threshold scenario was struck out with its measurements already taken.
- **Three new entries on the observation channel while the executor runs.** (1) The tool did
  something, and what it did was break the channel — then the instrument is banned outright
  rather than wrapped in «three attempts, then escalate», and its health is read after every
  application, not only at the start (precedent: a resize tool moved the window off-screen,
  which occluded the tab and froze the measured width). (2) The stamp of the channel's health
  is taken in the same call as the numbers it certifies — otherwise the gap between the check
  and the reading silently voids the measurement. (3) A shared resource is addressed by the id
  the tool handed you, never by a substring of its name or URL: in the user's own environment
  the matcher stops being unique the moment the round moves to a second environment, and the
  next call operates on somebody else's object (precedent: a script navigated a stranger's tab
  and cost the round an unattributable measurement).
- **A RECOMPOSITION fix makes the reference environment mandatory and first.** A relaid-out
  screen, a table turned into a list, a restructured payload: the new state is visible, but
  only the pre-task build says what «everything» was, and after the rollout that list is
  unobtainable. Enumerate the old surface first and make the verdict a mapping «every old
  element → where it lives now»; comparing the served artifacts dates the fix for free.
  Precedent: an optional final control scenario turned out to be the round's most valuable —
  it dated the fix by an unchanged stylesheet hash and yielded the baseline that proved
  nothing was lost.

- **A finding's title line now has a required shape: `Area \ what happens, under what
  condition`.** The report step spells out the mechanics — one line of ~90 characters, the
  observable behaviour rather than the cause, never «X does not work», numbers and selectors
  in the body, one defect per title, and a re-read of the title after the body is written. The
  title is what a tracker search matches, so it is the dedup key for the «reconcile the
  finding's class against the tracker» rule, and where the tracker already has a title
  convention the report follows it. Precedent: a Critical went out with a 144-character title
  chaining three defects while its own tracker had been using `Area \ symptom under condition`
  all along, leaving neither the finding nor its duplicates findable by title.

### Changed

- **The step-6 lesson corpus moved out of `SKILL.md` into a third catalogue, `references/report.md`.** SKILL.md had grown
  past the 64 000-character budget the validator enforces, and the overflow was all in step 6: twelve situational lessons
  about findings — is this a finding at all, how its business sentence is worded, what a stray `|` does to the table — which
  the manager paid for in every session, including the ones with no findings to write. They now live in
  `references/report.md` («Is this a finding at all» · «Wording a finding» · «The table's own mechanics», with a Contents
  list), read whole at step 6 the way `planning.md` is read at step 3 and `manual-brief.md` at step 4; the wording of every
  lesson is unchanged. SKILL.md keeps the procedure — the report's structure, the table's contract, the title line, the
  priority scale, report versus side-findings registry, ID numbering, the cell format and its pre-delivery check — and is
  back under budget with room for the next retros (55 100 characters). The retro step's address list now names the new
  catalogue, so a situational lesson about a finding has somewhere to land instead of growing SKILL.md again.

## [0.10.15] — 2026-09-04

### Added

- **The executors are told their output language in the prompt, not left to find it in the
  profile.** `Output language: <language>` is now the first line of every executor's prompt
  and a line of the brief templates, and the three agent instructions state that the language
  governs everything the executor emits — the result files and cases as before, but also its
  reasoning, its progress notes and its final summary, which the user reads in the same
  console as the manager's. The engine's own instructions stay in English; the profile's
  `language` alone sets the output. Before this, a round in a non-English project produced
  artifacts in the project's language while narrating the whole run in English, because the
  language lived in a profile the subagent only reached after it had started working.
  Test code is the one exception: it follows the project's code style.

### Changed

- **The planning and briefing corpora grew the lessons of a trimmed-scope round.** Planning
  (`skills/qa/references/planning.md`): a task that re-states requirements already tested (an
  MVP cut, a phase two) is planned by first re-rating the previous round's findings against
  the new text; an «always / never» finding is only as wide as the inputs actually tried; a
  retest whose trigger the tracker never dated is dated by the served build; a contract is
  pulled with its types, not only its field names. Briefing
  (`skills/qa/references/manual-brief.md`): listing a probe's expected outcomes biases the
  executor; a sanctioned mutating probe needs its unanticipated-refusal branch written in
  advance; a negative that needs someone else's entity gets a verified identifier; a browser
  profile is addressed by id, never by its user-editable label; a tool that reports success
  has not necessarily done anything.
- **A link sweep after archiving is proven by existence, not by an empty grep** (step 2): a
  mechanical prefix rewrite keeps pointing at folders that were themselves renamed, or never
  migrated, and the grep for the old pattern still comes back clean.
- **A report's business sentence may use no noun that is neither visible in the UI nor
  verbatim in the evidence** (step 6), and its quantifiers are checked against the evidence
  the same way: a term borrowed from the spec brings a model with it that nobody verified.

## [0.10.4] — 2026-09-03

### Added

- **The anonymisation rule is now enforced beyond file contents.** Commit messages, file
  names, PR titles and PR bodies are checked too — the gap that let `Fix per ABC-123` reach
  the published history while the files themselves were clean.
  - `.githooks/pre-commit` inspects added lines and file names; `.githooks/commit-msg`
    inspects the message. Enable in a fresh clone with
    `git config core.hooksPath .githooks`.
  - The CI job reads the commits a push or PR adds, plus the PR's title and body; the
    release workflow checks the tag name, since the release title is built from it.
  - The pre-commit hook also checks the current branch name, which travels into PR
    listings and merge commits.
  - `.github/scripts/check_identifiers.py` is the single definition of «an identifier»,
    shared by the validator, the hooks and CI, so the rule cannot drift between them.

## [0.10.3] — 2026-09-03

### Changed

- **No identifiers from real projects anywhere in the engine.** Every precedent that carried a
  tracker id from the project it was learned in is now anonymised: the mechanics of the lesson
  stay, the address goes. 77 references across the skills, the agent instructions, the hook,
  this changelog and the contributing guide. The engine is published outside the projects it is
  written in, and those numbers are a client's data.
- The retro step (step 7) now states the rule for future edits, and `CONTRIBUTING.md` documents
  it: session files, project profiles and project knowledge bases may name anything, the engine
  may not.

### Added

- CI enforces the above — `validate-plugin.py` fails on a task-shaped identifier
  (`ABC-123`, `service#456`) in the engine's files, naming the file and line. Requirement
  markers (`FR-1`, `AC-2`) and the fictional `ACME-` examples stay allowed.

## [0.10.2] — 2026-09-03

Lessons from live sessions, written straight into the engine by their retro step (this
includes what was bumped as 0.10.1, which was never released separately).

### Added

- **The reversibility gate covers permissions, not the recording of the result.** A dry call
  of the reverse operation proves the form opens and the rights suffice — nothing about whether
  the platform will register the forward step. The destructive step now counts as finished only
  once the request reaches a terminal status, and «executed in the external system, the platform
  says failed» is a signal to stop rather than to continue. The brief must also say what to do
  when the rollback proves impossible through the product's own fault: record it, report it, do
  not repair it by bypassing the product.
- **Two fields every «click needed» request to the user must carry**: what the step does to the
  environment (cost, target, which entity changes) and what kind of window it is — a free
  reversible confirmation or a paid irreversible operation. Plus: a confirmation and the
  submit cannot be merged into one request (the executor's turn ends between them), and the brief
  states what happens if the user clicks the wrong thing.
- **Acceptance requires the version of the artifact the run actually exercised** — the served
  bundle's hash, the deploy ref, the image version. Without it a verdict cannot be tied to a
  build and the next retest starts with archaeology.
- **On a retest, check that the observation path is still alive and rest the verdict on the final
  artifact**, not on an intermediate UI state: a defect's symptom goes stale together with the
  build.

### Fixed

- The trailing newline in `.claude-plugin/plugin.json`, dropped again by a version bump — now a
  failing check in CI rather than an invisible detail.

## [0.10.0] — 2026-09-03

### Changed

- **The whole engine is now written in English.** The skills (`/qa`, `/qa-setup`), the three
  subagent instructions, all seven session templates, the profile contract and this
  repository's own docs were translated. Every lesson, precedent and number was carried over —
  the translation is a rewrite, not a summary.
- **The output language is unchanged and still belongs to the project.** `language` in
  `.claude/qa-profile.md` governs the conversation and every artifact — plan, briefs, results,
  report, retro, TMS cases, the tracker comment and the profile itself. The rule is now stated
  explicitly in three places (the manager's step 0, each agent, `/qa-setup`), together with the
  reason: the language of the instructions says nothing about the language of the output.
- The default when a profile has no `language` field is therefore English rather than Russian.
  Existing profiles are unaffected — they all declare the field.
- `README.md` now opens with an installation note for non-English speakers.

### Added

- The engine's own repository grew GitHub scaffolding: structural validation on every push,
  releases built from a tag, this changelog, an MIT license and issue templates.

## [0.9.2] and earlier

The history before 0.10.0 was squashed into a single root commit, so the per-version detail
is gone. The shape of it:

- **0.9.x** — the `qa-analyst` role and the `test-cases` key (`upfront｜inline｜none`):
  test cases can now be written from the requirements *before* the manual run, which is what
  makes a mismatch read as a product defect rather than as a sloppy case. Profile contract v5.
- **0.7.x–0.8.x** — token economy (contract v4): a thin `CLAUDE.md`, TL;DR headers on profile
  subfiles, knowledge organised per domain, and targeted reading lists in the executors' briefs.
  One report per session under `99-report.md`, updated by every round.
- **0.3.x–0.6.x** — the `secrets` and `logs` capabilities, the access-channel step in
  `/qa-setup` (MCP → CLI → a generated REST skill), contract versions 2 and 3.
- **0.1.x–0.2.x** — extraction of the flow from a single project into a portable plugin: the
  manager plus the manual and automator subagents, the session file scheme, retros.
