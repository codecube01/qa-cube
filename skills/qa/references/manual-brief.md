# Briefing and running the manual round

Read at step 4 of `../SKILL.md`, before writing `2-manual-task.md`; the «Accepting the result» and «the control does nothing» groups are read again when
the result comes back. Each entry is a situation the round can land in and the line in the brief that costs nothing to write and a whole pass to
omit; the precedent that closes an entry is what paid for the rule. **The «Contents» below is read whole, and it is the rules** — one line
per entry, the trigger and what the brief carries; the brief is written from that list and the template's slots, and an entry's body is
opened for its mechanism and its precedent only when its line fired — that entry alone, by `grep -n` for its first words and a `Read` of
~25 lines from there, never the file without a `limit`. After the brief is written, a reviewer with no context from the session reads the
bodies against it (`../SKILL.md`, step 4): an executor is briefed once, and the situation you did not foresee is the one that reader finds.

## Contents

**Every line below is the rule: a trigger, then what the brief carries or the manager does.** Single entries first, then the
**families** — one mechanism with its shapes under it; a shape is only readable through its head. Where a line names a slot, the slot
is in `templates/2-manual-task.md`.

**Preflight and access**

- access the product issues from inside itself (an API key, a service token, a test tenant) → the manager issues it at preflight, puts it in the profile's `secrets` source, and the brief gets a contour that does not depend on a short session; a secret the round captures only in the page and may not print → the brief names where it rests by the tool's route (`browser/<tool>.md`, «A secret captured only in the page»), with a pointer in the result
- a state created by preflight (a blank, a session) → the «Entry state» section: its owner and its time («as of HH:MM it was …», the zone read off the shell's own UTC clock, never the conversation's), the profile's id as the only address (never a tab id, never a caption), and the executor's first move is to check WHOSE session they are in, not whether one is alive · the instance → one where no other live round of the project has a session (the tool's session listing), never the one merely already logged in; a shared account → a wider pause and a retry on the rate limit · the instance's single sign-on session → belongs to whoever signed in last to ANY app of that identity provider in it: no navigation to a sign-in entry that does not force a prompt (it signs in silently as that owner), the round's identity carried in by cookie transfer
- a config edit made in the same session → does not reach the executor's context: the values go into «Values the round depends on», and any claim about a file's contents is made after reading it
- an adjacent system with short-lived access → preflight hands over its entity IDs, not only their state (a «Recon facts» row of kind «ids of a short-lived contour»)
- the name you gave an environment may never reach the executor's listing → the address is an id; where the tooling exposes no id either, the «On a refusal» slot names the identity oracle to sweep the candidates with, most-recently-connected first, the handshake last; where the user can re-enter quickly, pin ONE environment and make a refusal a stop, not a search
- entering the environment needs a human → the liveness oracle is the session's FIRST call, before reading anything; a «dead» verdict is believed only from a fresh tab — every re-check, not only the first: the tab that answered `401` is a leftover from that moment on · the fresh tab → the app's own entry page, loaded, never a static resource: only the app's load renews the session · a shared single sign-on session in the instance → the answer read for WHO, another identity's is a «dead»
- each entry spends a one-time artifact (a login link, a code) → choose the role the operations need and probe the existing session first; a scripted and a browser session are independent carriers, an identity per carrier (the «Role» and «Carriers» slots) · a connected signer → its carrier is the app's ACTIVE connection, never what is advertised
- preflight proves the session → open the round's TARGET screen too, and compare the address you land on with the one you asked for; a redirect you explained to yourself is a question for the executor, not noise
- the manager's recon → verifies the ADDRESS (path, method, headers, the selection criterion) and stops at the first response that proves it; running the scenario is the executor's work; the VALUES the probe returned are handed over as «Recon facts» rows
- the round's operations are routed by a selection rule among candidates on a shared environment → preflight lists every candidate that rule can pick for the round's parameters, the round's own and other people's, each with its creation date; a foreign one → the plan routes around it, or the brief budgets what the round's traffic does to it (a threshold that switches it off, a quota it uses up) and names its owner
- access refused on every host of the environment, even without cookies → suspect the browser profile (its egress), not the environment; compare the external IP from the tab and from the shell; which profiles work goes into the project profile and the brief, asked once · an address the round WRITES into an allow-list (a key's allowed networks) → measured as the environment records the caller (its own log of your sign-in), never by a public IP echo, which may leave by another route
- a browser-native auth dialog (basic auth) → invisible to the extension, no navigation passes it: on the first symptom (an unparseable-URL error, a CDP timeout, an error page in frame 0, a new-tab address after navigation) ask the user for the entry; the same wall MID-run gets a new tab and one retry first
- preflight finds the environment in the WRONG state → ask whether that state is itself one of the scenarios, and capture it BEFORE fixing it, saying who produced the artifact, when, and that it is not to be replayed
- the scenarios are about an entity's states → one recon request answers whether an instance of each state exists on the environment; «all in one state» turns half the plan into substituted reads, and that is the manager's call · a fixture-selection condition the brief answers with STOP → evaluated by the manager at preflight with the same query, so the brief arrives with the fixture chosen; a fixture named to the user as available → confirmed by one read first
- the order of the scenarios → the order of what DIES WITH THE ACCESS (the «Session-bound» column): a batch capture into the result file within the first few calls, the interactive part under a periodic access check; the session-bound contour's interactive scenarios outrank the independent contour's snapshots; the reading list is split the same way; a bulk source is dumped ONCE and queried locally
- the waits in the brief exceed an hour → the «Waits over an hour» slot says whether isolated environments may run in parallel
- a hypothesis about flakiness or survivability → the «Control instance» slot (one instance, polled rarely, experiments elsewhere) and the «Expendables» slot (minimum per scenario + 1 control + 1 transient, the unit is what is actually spent, restorations count) · a PAID call to a third party → counted by the outgoing request the sender's own log shows (by sender and path, not host), and the brief's stop rule keyed to that request, never to the result the product records; one action budgeted at the product's retries on any failure · a scenario the plan expects to cost NOTHING of that budget → named in the slot with its reserve, and the stop rule says whether it still runs once the budget is spent
- a round about appearance in the user's own environment → the «Window and focus» slot settled at preflight: resizing yes/no, the focus never taken programmatically, the user does not work in the environment until the round ends
- the launch comes after a WAIT on the environment, or after a planning pass long enough for the thread to move (reviewers included) → re-read the task's thread in the same breath as the launch (the «Requirements read as of» slot carries the time of THAT read, never of step 1's) · the launcher is not the brief's writer (another session or harness) → re-preflight; rewrite Entry state and harness lines

**What goes into the brief**

- a scenario parameter that depends on the environment's data → the «Fixture» column carries a selection criterion anchored on the OBSERVED object, never a value; the discriminating fixture (the owner whose records differ from the majority) is named by the same query · a carrier a step reaches through a form's PICKER → typed into the picker of every form that needs it, the form closed unsent, before the sanction of any irreversible step and again in each round's brief, the picker's fixed limit written beside the environment's current population of that kind · a fix that RAISES that limit → the carrier re-typed at the round's end and the verdict dated by the count at both moments · an expectation that names a NEIGHBOUR in a list (the next row, the row after a change) → a carrier that shares its sort-key value with no row beside it, those rows differing too, or the neighbour re-read from the list after the change · a burst fixture for «every caller is served while supply lasts» → the brief states supply ≥ the per-caller maximum × (callers − 1) + 1, or the earlier callers empty it by design
- a fixture that changes shared behaviour → the «Disarm after» column: disarmed the moment the decision it steers has been taken, not in the final cleanup; re-armed explicitly where a later scenario needs it · the disarming call itself → its body written out and each VALUE checked against the knowledge base's latest measurement on that kind of object (a test helper's default is not one), and a second route named for its refusal
- several substeps edit ONE carrier → every substep writes the full set of compared fields, and the baseline is restored and read between scenarios; the edit helper refuses a partial set and stops on a refused write
- a «harmless» write (a report request, an export, a log entry) on an environment where an automated run reads the newest record of that kind → a mutation of that run's input: behind the same «run finished» gate as the other mutations, or carrying a discriminator the run filters out · a record the round LEAVES BEHIND (a seed, an open operation) → judged against the automated runs' PRECONDITIONS too («no live record of that kind» waits), not only against what they read
- which scenarios the executor can close alone → the «Closable alone» column, and the closable ones go first
- later scenarios need an earlier one to SUCCEED (an object submitted, a process started) → the template's «If a gate step fails» line: per gate step, the scenarios that fall with it and the ones that run anyway · a condition on a later step («only if B returned the same id») → names what it protects from and what to do when B returned nothing at all
- `test-cases: upfront` → the brief carries the case ids and the verdict on the requirements; an expected result sourced from `spec` is untouchable, one from an `assumption` or the `KB` is refined against the facts; steps and preconditions are always refined
- a check able to REFUTE the round's central hypothesis (a contract file, a schema, a route table) → scenario 0 of the table, never the tail of the reading list; where the hypothesis is that a NEW BRANCH of an operation fires at all → scenario 0 is its cheapest single trigger on a minimal fixture, in the requirement's central case (not at an edge of the input range), run before the fixture the rest of the round needs is built; a proof of deployment does not stand in for it · every UI scenario passes one shared client action (an upload, a submit) → that action once through the real UI, its request body captured, before the fixture and the lever window
- a profile rule the executor breaks before it reaches the paragraph that states it (what to open files with, what to read first) → duplicated as the first line of the reading list
- a scenario whose expectation is a RESPONSE CODE → the «Expected effect» column adds «and what actually happened», with the channel that shows it, even where the requirement is only about the code
- after negative permission probes → the table's last row reads the journal for the run's window: what each refusal was recorded as, each refusal's text whole
- the scenario may run into a neighbouring contour with a different entry → the «Neighbouring contour» slot: ask through the manager for <one phrase>, or record an open question and move on
- the scenario needs reference values (constants, vectors, addresses) → the «Reference values» slot: from public sources per <standard>, source cited
- a negative that needs someone else's entity → a concrete identifier in the «Fixture» column, found and verified by you, its ACCEPTANCE harmless to the owner; or where to look AND to collect it during the other contour's snapshot pass
- a counterparty the round SENDS to (a recipient mailbox, a target account, a webhook URL) named as neutral → checked against the system's own registry of receivers before the brief goes out; one the system recognises turns every outgoing operation into an inbound event of its own, side effects included — the brief names a receiver the round created
- a full value the round writes to (an address, an id, a key) → copied into the brief from the read that produced it, never retyped; an irreversible write takes its target from the source record at run time, the brief's literal only compared against it
- a step performed «under another role» → the «Acting identity» column is a role plus the exact account handle, and the step begins with «who am I» to the API under test, printed into the result before the target call; every identity the plan's steps need → signed in once at preflight, and one that does not answer is a human step put into the start question, never a «check it is still alive» line in the brief · the identity and its carrier → stated once, in the row; every other block (a sanctioned probe, a pause request) cites the row · the role of a mutating row, and of a read on a screen gated by a permission of its own → read off that operation's or screen's recorded permission list (the knowledge base, or the target operation on a non-existent id at preflight), never off the role's name or the round's default identity
- a compound requirement («and») → the brief requires a third verdict, partial, with the breakdown of which half passed
- the scenario needs the user's own click mid-run, or the round logs in through the browser → the template's «Pause protocol» section, filled in; the manager reads every request before relaying it and returns the answer by a direct message to the same agent; the pauses are grouped into series, forms filled in only while the user is available · a click the product TIMES, which a relayed pause would outlast → not a pause: the manager runs that step with the user (`../SKILL.md`, «Roles»), and the brief leaves it out · a click needing nothing the executor prepares (an emailed invitation) → the manager asks for it as the event goes out, not in the end-of-turn series · a deadline the executor holds DURING a pause (a shared setting left changed while it waits) → sized from the other side's step, its own duration plus the reaction, and counted from the request, not from the state the executor prepared; enforced by a background alarm the executor arms just before its turn ends on the request, never by a clock only the manager holds · a step that resumes on a user action the system records (a signature, a confirmation, a code typed into the page) → a watcher on that record — the step's own response, its path read off the bundle — continues the series, never the relayed «Done»; the answer can arrive hours late, after the session and the handles have died
- a UI round on a task that links a design → the brief names the frames the round compares, read by the manager at planning, and the screen verdicts get a «design» column; «do not pull the design» is never written, because a visual finding the design itself prescribes is a spec-versus-design question, not a defect
- a brief step that differs from the plan's → the plan corrected in the same pass, or the step marked «departs from the plan because …»
- after recon nothing is left that can be done by hand → do not launch the executor: file the recon as `<N>-recon-<source>.md` and say in the report why there was no manual run
- **What you have not checked yourself is handed over as a question** — the «Open hypotheses» table, a question with its stake, never a fact, a verdict or a menu: a claim about the environment → «is there an object in state X? it would close Y» · a doubt about an instrument → «check whether it can do X; if so, that closes Y» · a seeding route you have not run → «as far as I know it yields …; if not, what else produces this state»; a route through the project's own test framework → its preconditions (the hosts it pings, the channels its asserts read) checked by you at preflight, one call each, plus what it switches on the shared environment for its run and whether it is disabled · a link between two records joined by TIME → «matched by time only, the join by id is the question» · a hypothesis about the shape of the fix → «the marker not found is not a verdict, verify by behaviour» · the fixer's correction to your previous description, or the team's claim about the environment → quoted and attributed, the measurement is the verdict · a hypothesis nothing outside the product can settle → marked so, no calls, replaced by its observable consequence · a list of expected outcomes → illustrations only, «any other outcome is also a result»
- **A sanctioned mutating probe: what the permission must also say** — the «Sanctioned probe» block answers in advance what the executor would otherwise decide mid-probe: is the read channel for the effect alive → asked before the sanction, a dead oracle defers the probe with its carrier · who presses an irreversible step → the user through the pause protocol or the manager, never the executor; several pressed by the manager → one ordered package of commands, each with its own gate (every condition of the permission a stop in its code) and a latch against a second run (a delta from the baseline, plus a marker set before the request leaves), a create classed by its response's id, a step that uses up the carrier of a later measurement gated on that measurement still being possible (its control passed, its budget is left) and able to finish a half-done run, an API package's gates as one read-only script; a step the PAGE under test would take itself → held from the page, sent by the manager, its result returned to it, or the client's own-action path stays unmeasured · may the hostile values be combined → yes if each stays identifiable, unwound on a failure · an unanticipated refusal → a literal cause needs no control, a generic one authorises one control call with a value known to resolve · an overshoot → capped at the smallest amount that proves the guard is gone · a reverse already known to be missing → declared, the stuck value is the expected artifact; a reverse that switches a process off → the residue it leaves (a queue, a retry, a job) and its drain named, gated; a reverse not yet known → parked probes run conditionally once a scenario proves it · the budget's unit → the PROPERTY being demonstrated, not the round · each PAID unit the sanction question lists → names the verdict only it can move, checked against the plan's free scenarios before the price is put to the user; none → not asked for · a background process the accepted probe starts → not terminated, its id and state recorded · a paid probe shaped as a timed burst (simultaneous and offset calls) → its mechanics rehearsed first, free: the same code with a harmless read under the mutation's alias, no budget flag set, nothing stored, the offsets on the server's clock reported before the pause; a PACKAGE of steps → each step's request built and sent on an inert target, the function returning its partial result on an exception; a step that fills a FORM → its required fields read with the switches in their final position; a gate that re-checks state between steps → the rehearsal crosses a step boundary, the gate run against the state the previous step leaves · a branch that rests on a value a third party assigns at run time (a grade that can forbid the action) → the gate reads it before the first paid press, a forbidding value withdraws the carrier by its free reverse and takes a fresh one, one unit reserved for that draw · the probe's BODY → written out whole by the manager, each field checked against the knowledge base for a value known to crash or page someone, the other fields chosen by the order of the checks (`planning.md`); its shape → the served contract, required set first, never a knowledge-base example · the OBJECT the sanction question names → checked free before the question is put (the test code by its id and name, the object's own description, the environment snapshot) and able to serve (holds what the probe consumes; its state meets the client's condition for offering the action, read in the bundle — a mismatch puts a spare object into the same question); an object swapped after the answer → put back to the user as a question of its own, the sanction covered the old name · an action that must fall BETWEEN two steps of a scenario → a step in that scenario's row, never the sanctions block alone
- **What a recon fact may claim** — a row of the «Recon facts» table: the value, its kind, its source, its date, its boundary: a value, not a retelling → the numbers themselves, and «is the fix deployed» by a grep of the served bundle · an endpoint → path and method verified by one probe, or marked unverified · dated, with the boundary of the sample → state re-checked, counts with their window, a mechanism dated by the build and by the BRANCH of the process it was read on, a negative naming the places looked and a store's retention window, «this step costs nothing» only off EVERY past record of that step's kind · contract values are fact, the composition of the interface is a hypothesis → confirm by looking · a field-name oracle → a hypothesis, never the primary · a minified excerpt → the fragment, never its meaning, and a LOWER bound on what the product does · a literal's count compared across two builds → each match with its surrounding text, a count is no verdict on the fix · a VALUE read off the bundle (a page size, a limit, a timeout) → the product's only inside its own code, a bundled library's default otherwise — written as a hypothesis · an identifier scheme → a convention; the object's own id field is the address · a client query document → names only, types unknown, never «can be relied on»

**A retest round** — the template's «Retest» section, filled in

- the build's fingerprint → an item of the brief, taken first, last, after any anomaly and as a stop condition in the gate of every irreversible press, and printed beside every answer where the answer or the process it starts names its build; a negative («development must confirm the fix is in the build») is a full result, and acceptance requires the version the run exercised; «nothing has changed» is a claim it cannot establish — one behavioural probe of the previous round's sharpest finding does, before any measurement is inherited · the fingerprint CHANGES mid-round → the two served artifacts diffed for the components the round measures and the halves of each finding's mechanism that the swapped layer carries: unchanged → the earlier verdicts stand and the report says on which build each was taken; changed → those scenarios are measured again
- a round resuming after a calendar wait → read the OBJECT and its last-modified first, never the process's history; sweep the whole waiting interval · what it reuses (helpers, series logs) → saved into the session folder by the seeding round and named by that path, never the scratch directory · a moment known in advance → the round launched at it by the harness's scheduler, the series keyed to absolute times
- a mutating script of an earlier round handed to a retest → read before the brief calls it ready: one-time ids replaced, targets that round deleted swapped, relative paths and state it borrows from sibling scripts resolved, its restore step placed right after its last mutation
- a retest → check that the observation path itself is still alive, and rest the verdict on the final artifact, never an intermediate UI state
- the finding is about the client's reaction → retest on substituted responses, the real refusal once as the control, not on expendables; a substituted success carries the real response's shape (its ids included), never `{}` · a body the BRIEF writes → its values only; the shape (type markers, fragment fields) is taken from the client's own intercepted operation at run time · the substitution must outlast the client's retries → it ends by a clock or a switch the executor flips, never after N reads counted off the bundle
- the retest verdict → scoped to what the FIX was asked to do, quoted verbatim; a defect beyond that scope is a new finding with its own id; a fix whose own CONDITION leaves out part of the inputs the finding named is partial — the finding stays open, narrowed, under its id; a fix that RAISES a bound (a list's limit, a polling window) is such a condition, and the plan never pre-acquits what lies past the new bound by today's data · a finding that offered several ways out («A, or B») → any one of them, done and removing the finding's harm, closes it, and the brief's retest row quotes them all; what the undone one would have added goes to the analyst's questions, never into the finding's `partial` (the requirement's own row is judged separately)
- a previous finding quoted into the brief → say whether each value is a raw enum or a caption on screen; a control the fix RENAMES or merges (a filter option, a status caption) → the previous round's raw request value per option goes into the retest table · a retest row's finding text → copied from the finding's own record (the registry row, the report it was filed in), never from a plan's one-line gloss
- what recon says is fixed → write out «what remains» too; it comes back as a separate finding, not a doubt
- the surfaces the round will look at → the findings already filed against them, this task's and the neighbours', named with their ids · a finding that decides a scenario's outcome → in that scenario's «Expected effect» cell, beside the requirement's expectation, with its last measured actual
- a retested property that appears late in the flow → the «An unforeseen failure earlier in the flow» slot says what such a failure gets: reproduced bare twice (one after a quiet interval) and kept as a candidate, then the checks on a scaffold that removes only that obstacle, every result marked
- a discrepancy found passively → dated, or reproduced by a fresh action of the TARGET operation alone (re-syncing operations forbidden for the check), before it is called live; a value stored at the moment of an event confirms no fix either way → secure a fresh carrier

**While the executor is running**

- any message to a working executor → dates the state («as of HH:MM, verify and work from the actual state»), never asserts it; a PAUSE the user asks for → the executor closes live operations first or lists each with its timer end; a relayed pause answer carries its written clock time; past the pause's deadline it says so; a dropped scenario keeps its evidence · a user ACTION in the environment mid-round (connects, closes, switches, reports a wall) → a dated addendum quoting the user, then stop and relaunch from the result
- another person may be working on the round's carriers → the brief sets a quiet window, not a stop: the log read before and after each block, N minutes of silence awaited, a ceiling on the wait, past it — own changes restored, then the stop; a block with a foreign write in it is repeated (the «Quiet window» slot)
- your own check during the round needs a login → an account the executor is not working under; where only that account serves, the executor is told first and the re-entry counted in its link budget · your own WRITE during the round sends from a key → a key the brief does not give the executor; a key both must use → named in the brief as shared, each send preceded by «pending nonce = latest»
- **The observation channel** — no finding rests on an observation taken while the channel was degraded; it is a candidate, re-measured once the channel is healthy: a degraded channel (a background window, a throttled tab, a stale cache) → still produces output, and an automation tab is such a channel for the whole round, so the brief promises no width · an instrument → armed in the SAME call as the action, and exercised on your own object before an empty log means anything · «no such log line», «no such letter» → counts only if the same query over the same window finds a neighbour · a tool that reports success → read the state back, and «not covered, the tool does not work» instead of variants · a tool that BREAKS the channel → banned outright, not retried; a read-only round's guard → an in-page wrapper, never a route (cache off; `browser/<tool>.md`, «Network») · the health stamp → taken in the same call as the numbers it certifies; an expendable attempt under a dying session is packed the same way (only a mutation shape the classifier already passed this round; refused once, split from then on) · a shared resource → addressed by the id the tool handed you, never by a substring · the browser itself refuses the channel (repeated downloads) → the control and the capture at the source
- a dead READ channel plus an irreversible action → the carrier is preserved, not spent: the action is deferred with the object, its state and the recipe recorded
- the tooling fails, not the product → «N attempts at an interval, then escalate» written in the brief, the thresholds from the profile
- the blocker can only be removed by the user acting in their own environment → after two failed detours, one phrase naming what exactly to do and what you will do next
- **Your own harness refuses a call** — the classifier judges the SHAPE of a call, not its purpose, and is not deterministic; a refusal is sorted before anything is asked: an external instrument the round rests on (a request sink, a tunnel) → opened at preflight, the user asked before slicing, the half that passes measured and handed over dated, the instrument configured by its own interface rather than by script · a refused mutation → moving value the harness refused is a human click; a write into foreign data is repeated once by the manager in its own session after the user's permission, paired with a control, never re-fired · a harmless call refused for its wording → reworded (roles, neutral ids, one mutation per call); a refused MUTATION is never reworded; a refusal naming an allow-list is checked against the list re-read from the file, not from memory · the classifier is sticky → switch the tool and pause, budget ~15 calls · a login refused after passing → the «Identity fallback» slot, an irreversible step waits for the switch; the first fallback is the manager's own session («LOGIN NEEDED»), the user only after that · the refusals that remain → planned around: facts never packed with a refused action, an independent channel per browser step, a refusal told from «could not reach a verdict»
- **The executor stopped** — the restart depends on WHY: an infrastructure error → resume it with a message saying what is accepted and what remains; not resumable (a spent quota, another harness) → handled as a kill, then a new launch with an addendum: accepted, redone in full, restored by you · killed by the user → a new launch that reads the existing result and continues · killed by you with the environment touched, or its test run died from outside (sleep, a background limit) → the cleanup is yours: global settings restored from the run log, every set-up line with no matching cleanup line, confirmed by reading · waiting on a background run → a checkpoint, not a failure: wait on the log yourself and resume with the verdict

**Accepting the result**

- before reading a single verdict → `check_session.py` lists every scenario of the brief no heading names; a step with no section is evidence that is not in the file, sent back at once while the executor's context is alive · a filed finding the brief named and the result never does → the same: not accepted until it has its line — reproduces / fixed / not looked at
- what the manager measures at acceptance (an extra read, a probe, a look into the served client) → a dated section of the result file before the report cites it
- your own tooling refuses the re-verification of a cancellation → every independent READ that constrains the claim, the executor's evidence kept as theirs, and the split written in the report in one sentence
- the round's result CANCELS an already-published fact → re-verify it by your own observation before editing any artifact, then grep the other artifacts for the same claim
- the CLASS of a finding (the id prefix that routes it to a layer) → assigned at acceptance against the profile's convention; a reassigned number is burned
- an aggregate that grows from other people's runs → a dated observation with the one question that separates a dead consumer from a broken producer, not a finding
- an item the executor left «not covered — the oracle does not reach it» → one deeper read of the same channel (the steps the process performed, the payload) before the row is published, the boundary kept · «not covered — out of the budget» → can a route that writes nothing (an intercepted dry run, a read) close it? yes → sent back while the executor is alive
- «survived / did not reproduce» → accepted only with the boundary of observation stated, set at no less than twice the expected boundary · access that must survive by RENEWING → twice is two renewals
- a task written as a list of MISSING things → asks for existence; each quality defect goes to the contour that will use the thing, checked finding by finding, not wholesale
- a field that exists but is empty everywhere → a defect only where the SYSTEM fills it; user-entered fields are closed by proving the write path accepts them
- no sign the fix was deployed at all → file the findings, frame the report by the deploy question, mark the block as the state as of <date>; an unchanged journal vocabulary proves nothing by itself; and the converse — a behaviour the executor saw for the FIRST time → no sign of delivery unless an earlier round reached its condition: «first observed», dated only by a release note that names it
- the result's open questions → checked against the executor's OWN earlier text (`check_session.py` lists the lines that ask; deferrals by eye), not only the brief
- an observation about an environment INCIDENT → dated to the minute and re-checked with one request before the report
- an orchestrator step reported COMPLETED → a fact about the backend, not the product's state: the verdict rests on the product's own read, each store checked separately; a derived store's gap equal to the operations still in flight is compared again once they settle, never filed as a divergence · «the third party did it» (a check, a payment, a delivery) → the verdict rests on the status inside its answer, never on the accepted call, a callback's arrival or the product's own «completed»
- the numbers in the case → reconciled against the numbers in the measurements
- a screenshot cited as a finding's evidence → opened and looked at before the id is assigned: it shows the claimed state, both sides of a comparison where the finding is one; a picture that shows the after-state, or one side only, goes back to the executor while its tab is alive
- before the findings are locked → search the tracker again by the OPERATION's name and the REQUIREMENT's subject, read what the entry found CLAIMS, and search what the round left UNCOVERED the same way

**A finding of the shape «the control does nothing»**

- a control that «does nothing» → the flow is driven to its terminal confirming control, named in the evidence with each click's DOM read; an empty log counts only with proof the last control was reached; an empty LIST needs the view's own request intercepted; «the click never landed» is told from «the handler does nothing» by an oracle (a request interceptor, an audit log), not by repeated clicking; the counter-control is the neighbouring item of the same menu; one click, then wait, then read the DOM

**When the brief caps an amount, state the platform's fee next to the cap**

- a cap on an amount → the «Amount cap» slot carries the fee or the minimum viable amount beside it, checked against each other at planning; where the cost is paid BEFORE the refusal, no figure — «measure the fee across a few amounts, take the smallest that leaves a positive result»

## Preflight and access

**What preflight establishes about the entry — the instance, the identity, the carriers, the values the round depends on — goes into the
brief as the template's «Entry state» section, dated; the entries below keep what each of its lines cost.** Everything else in this section
is what preflight does, and learns, before the brief is written.

- **access that is issued from inside the product, the manager obtains themselves during preflight.** An API key, a service token, a test
  tenant are often created by a regular operation of the product itself (a «create key» mutation, an admin panel) — and «we have no keys»
  turns out not to be a blocker but an unperformed step. Before declaring a contour unverifiable, ask the user how the key is issued and
  issue it yourself; put what you issued into the profile's `secrets` source, not into the session files. The payoff: the
  executor gets **a contour that does not depend on a short session** (in one session the REST part of the run would have survived any
  disconnect, and five findings were proven by the single fact that an operation was missing, without a single mutating call).

  *And a secret the round captures only in the page and may not print* (a one-time link, a session token the product hands out) *gets
  its resting place in the brief, by the tool's own route* — the tool adapter's «A secret captured only in the page» says whether a page
  value can reach a file unprinted (Playwriter: the round's Node code writes it) or stays in page storage under a named key the round's
  cleanup leaves in place (Claude in Chrome: the page cannot write files, and a bridge to a local listener writing into the secrets store
  is refused by its shape). Either way the result carries a pointer and the expiry, and a move into the secrets source that the tool
  cannot make is the manager's or the user's step after the round. Precedent: a brief ordered the round's verification links into the
  secrets file «by script, values not printed» on a tool whose page cannot write files; the only route was such a bridge, it was
  refused, and the executor left the links in page storage on its own judgement.

- **A state created by preflight is described with its OWNER and its time, and the executor's first move is to check WHOSE session they
  are in — not whether one is alive.** «A payment in the right status» without «whose» is taken on faith, and a shared environment lives
  its own life: one of two blanks belonged to a different client organisation and could not produce the observable effect — caught only
  because the executor printed the composite key in full; a browser profile declared to hold the required account was holding a stray
  session of another company, caught by the executor's identity check. The entry is written as «as of HH:MM it was …» and the executor
  is allowed to work from the actual state, with a note. A live session under someone else's role looks like a working one and turns its
  refusals into «the result of a permissions check» — a new tab under a stray account nearly put its «Access denied» into the report as
  confirmation of the access matrix. The address is the profile's id, never a tab or window id (the executor's tab group is its own) and
  never a caption: labels are user-editable and get reshuffled, and the label of a known-good profile once migrated onto the profile the
  environment blocks — a brief naming ids caught it, a brief naming captions would have sent the executor straight into the block.

  *And the time in that entry carries a zone measured, not assumed.* The manager's sense of «now» comes from the conversation, which runs
  in the user's local time; the environment's logs, deploy jobs and records run in UTC. A brief that stamps local times as «UTC» sends
  every log window the executor derives from it hours off — an empty search that reads as «nothing happened». Take the stamp from the
  shell (`date -u`) in the same call that records the state — the executor's own rule (`qa-manual.md`), held by the manager too, in
  every time a manager's message carries. Precedent: a brief dated its entry state three hours ahead under a «UTC» label; the executor
  caught it only by comparing the session's own creation time with the shell clock.

  *And the instance is chosen free of another LIVE round, not merely logged in.* Rounds of one project run in parallel on the same
  machine, and a browser instance (a profile) is one cookie jar: a re-login by either round ends the other's session, a navigation in a
  shared tab group moves the other's tab. Before naming the instance, list the tool's sessions (Playwriter: `session list`, the group
  column) and take the instance where no other round of the project has a live group, the alternative instance logged in from the
  scripted carrier if need be. Where both rounds act under one account, they share the product's rate limit whatever the instance — the
  brief widens the pause between reads and asks for a retry on the limit's refusal. Precedent: a preflight pinned the instance where a
  neighbouring round of the same project was mid-run, because the session there was already alive; the user moved the executor to the
  other instance, and the round still met the shared account's rate limit four times.

  *And the single sign-on session inside the instance is nobody's in particular.* Every app behind one identity provider shares the
  provider's session cookie in that profile, so it belongs to whoever signed in LAST to any of them — another project's agent included.
  An app whose sign-in request does not force a prompt (no `prompt=login` in it) signs in through that session without a form, as its owner:
  the probe «does the entry work» replaces the user's own session in the app with a stranger's, and inside a round the same navigation
  re-signs the victim of a session test as somebody else, masking the very defect. So a sign-in entry of that kind is not navigated to in a
  shared instance — neither by the manager's preflight nor by the executor; the identity the round needs is carried in by cookie
  transfer from a scripted sign-in, the provider's session cookie included where the scenario needs the round's own provider session,
  and the brief forbids the navigation for the round's duration. Precedent: a preflight probe of the sign-in entry came back as another
  project's QA account (`403`) and knocked the user's account out of the app in their profile; the scripted carrier put it back a minute
  later.

- **An edit you make to a project config file in the same session does not reliably reach the executor's context — the values go
  into the brief («Values the round depends on»).** The executor is handed its own snapshot of the file at launch, and a snapshot from the
  session's cache can predate an edit made minutes earlier: it reads the old copy, concludes the precondition is missing and escalates a
  blocker that no longer exists, with nothing in the result looking wrong. The second line of the slot protects the manager as well: any
  claim about a file's contents is made after reading it, never from the copy already in context. Precedent: three fixture identities were
  added to the project's allow-list before the launch; the executor's copy predated the edit, it reported «none of these accounts are
  permitted», and half a round was spent idle before one `grep` settled it.

- **Where a scenario reaches into an ADJACENT system whose access is short-lived, preflight hands over that system's entity IDs, not
  only their state** — a row of the «Recon facts» table, kind «ids of a short-lived contour». State is what the plan reasons about, an id
  is what the executor acts through, and both are collected in the same breath; once the fragile session dies, listing endpoints are often
  closed on the machine contour, lookups by name silently return nothing, and the evidence becomes unreadable through a channel that is
  otherwise alive. Precedent: three accounts snapshotted by name and status in a neighbouring back-office; the operator session died
  before the executor reached that step, the machine contour answered `405` to the listing and had no name-based lookup, and the executor's
  retro asked for exactly this line.

- **The name you gave an environment may never reach the executor's own listing — the address is an id, and where the tooling exposes
  no id either, a PROBE.** The manager selects the environment interactively, the user names it during that handshake, and the executor's
  listing comes back with generic placeholders; a brief naming the environment then points at nothing, and an executor forbidden to ask is
  left to guess or to wait out a handshake that costs the user minutes. Identity is cheap to measure: the «On a refusal» slot names the
  sweep — the identity oracle over the candidates, most-recently-connected first, the executor's own workspace created in each, so a
  candidate that answers wrong leaves nothing behind — with the interactive handshake as the fallback for «none answered», never the
  first move. Precedent: the executor's listing held three
  indistinguishable placeholders; the probe found the right one on the first attempt, and the executor's retro proposed exactly this
  inversion of the fallback order.

- **The probe sweep has a cost of its own: an executor that sweeps can pin a verdict on the WRONG environment — so when the user can
  re-enter quickly, the «On a refusal» slot pins ONE environment and makes failure a stop, not a search.** A sweep answers «where is the
  live session» only while exactly one candidate holds it; with several environments in different states, an executor that lands in the
  wrong one after a silent tool switch reads that environment's refusal as the truth and writes «dead everywhere». The choice is the
  user's: one id as the brief's first line, «if the tool moves you elsewhere, select this id back», no fallback list, and on any refusal the
  pause protocol. Precedent: a live session was declared dead and a scenario closed as uncovered for exactly that reason; the user set this
  rule for every following round, and no round after it lost a scenario to the environment.

- **Where entering the environment needs a HUMAN, test the access with the session's very first call — before reading the task, the
  spec or the knowledge base.** A login only the user can perform costs their attention and their latency, and everything you would have
  read anyway can be read while they do it: one call at the top of the session — the liveness oracle the profile names — turns a dead
  session from a full stop mid-round into a request the user is already working on while you build the plan. Precedent: a round read the task, the parent spec, the comment thread
  and the knowledge base, wrote the plan, and only then found the session dead — the manual re-login was the round's longest pause, and
  it could have overlapped every one of those reads.

  *And a «dead» answer is believed only from a FRESH navigation to the application itself* (the «Identity oracle» slot says so) — and
  fresh is per check, not per session: the tab you opened for the first probe becomes a leftover the moment it answered `401`. A leftover
  tab outlives what made it a valid probe — the extension reconnects, the page's own client runs its refresh-then-logout chain on the
  refusal, the page keeps a state from before the user's re-login — and its identity call keeps answering `401` while the profile's
  session is alive. The navigation goes to the application's own entry page, loaded and off the sign-in page: its load may renew the
  session (a silent identity-provider redirect, a refresh on boot), while a static resource of the host reads only the stored token. A
  false «dead» costs the user a re-login they did not need, or a wait on one they already made. So every re-check, and above all the one
  before telling the user «still dead», is a new tab → the entry page → the call — read for WHO where the instance's single sign-on
  session is shared, since that redirect then signs in as its owner («the single sign-on session inside the instance»): another
  identity's answer is a «dead» too, and the round's own identity goes in by cookie transfer. Precedent: a manager probed once from a new tab, got
  `401`, asked for a re-login and then re-checked four times over forty minutes from that same tab, reporting «still dead» each time; the
  user answered that the session was there, and a new tab in the same profile answered `200` at once. Another preflight probed fresh
  tabs on the host's icon file, got `401` twice and blocked the round, while opening the main page showed the session alive.

- **Where each entry spends a one-time artifact (a login link, a code), the identity is chosen and the existing session probed BEFORE
  the artifact is spent** — the «Role» and «Carriers» slots. Permissions differ between roles that log in identically, and entering under
  the wrong one costs the artifact; a scripted session (a cookie jar, a token file) and a browser session are independent carriers, so
  one's liveness proves nothing about the other, and the identity is handed over per carrier. Precedent: a round re-entered a scripted
  session three times while the browser one lived three hours; another spent a login artifact on a role the operation refused.

  *And a connected signer is such a carrier: its identity is the app's ACTIVE connection* (the connector its action button calls,
  read from the app's state), not what is advertised — a shared profile keeps a previous round's connection. Precedent: preflight
  recorded two advertised signers; the page acted through a leftover pairing to a third identity.

- **Preflight opens the round's TARGET screen, not just the session — and an observation you explained to yourself on the spot is a
  candidate finding, not noise.** Checking that the credentials work («the identity query answers 200 under the right account») proves the
  session, not «the feature under test can be reached»; between them hide whole classes of blockers: a guard on that one route, a flag
  off for that role, a page that redirects somewhere harmless. Both halves cost one
  navigation: request the exact address the task is about and **compare the resulting address with the one you asked for** — a silent redirect
  is the whole symptom. The second half is the expensive one: a landing elsewhere is a measurement, «probably a load-time redirect» an
  untested hypothesis — it goes into the brief as a question for the executor. Precedent: the manager got a different address back from
  the preflight navigation, read it as a routine redirect and launched — two hours later the executor found the page unreachable for the
  only available role, the round's Blocker, visible in the manager's first call;

- **The manager's recon verifies the ADDRESS, never the answer.** Confirming an endpoint's path, method, required headers and the selection
  criterion for a fixture is preflight and belongs to the manager — a brief built on a guessed header costs the executor a tour of 4xx. Running
  the scenario end to end — creating the entity, polling it to a terminal state, watching what the product does — is the executor's work, and
  doing it «just to be sure» costs three ways: the round's own evidence now exists only in your context instead of the result file, the executor
  re-runs it anyway (or, worse, quotes yours without observing it), and the environment carries artifacts nobody attributed. The boundary that
  holds: **stop at the first response that proves the address is right.** If the answer to «is this the correct call» is already in hand, the next
  call belongs to the executor. Precedent: a manager's «quick sanity» grew from four probes into a full create-poll-finalize cycle, and the user
  stopped the session to ask why the manager was running the flow at all.

  *And what the address probe already returned is handed over whole — the VALUES of the round's fields on the sampled record, as rows
  of the «Recon facts» table, never only the fact that their keys exist.* Precedent: an address probe on three list endpoints reported the
  filter's field «present in the record of each»; on one of them it was an empty string on every record — the only finding of the round —
  and the executor lost a pass rebuilding its reference data from another endpoint.

- **Where the product ROUTES the round's operations — a selection rule picking among candidates — the recon lists the candidates, not
  only the round's own.** A shared environment gains candidates between sessions: another team's fixture created this morning matches
  the round's parameters as well as the prepared one, takes a share of the traffic, and the round's abandoned operations then count
  against that object's own protections — a threshold of unfinished operations that switches it off, a quota. The listing is one query
  filtered by the round's parameters (range, method, role), each row with its creation date. A foreign candidate is either routed around
  (parameters only the round's own candidate matches) or budgeted in the brief — what the round's traffic may do to it, and whose it is,
  so a side effect is reported to its owner instead of being found by them. Precedent: a candidate created by a developer the same
  morning took three of the round's operations, a control among them, and was switched off by its own protection on the fifth
  unfinished one — three of them the round's.

- **the user usually has several browser profiles, and they differ not only in sessions but in network egress — when access is refused,
  check first whether it is the right profile, not the environment.** The symptom: the environment answers with the same error (403/timeout)
  on **all** of its hosts, including the login page and the open services, and does so even for a request without cookies; from the shell
  the same URLs answer normally. This is not an expired session, not a block on the environment and not a broken login, but the wrong
  profile — one sitting behind a VPN, say, whose address the environment does not admit. The diagnosis takes one comparison of the external
  IP from the tab against the one from the shell, and the cure is picking another profile. **Which profiles are the working ones and what
  their ids are is a question you ask the user ONCE, after which it goes into the project profile and into the executor's brief**: otherwise
  every subsequent round loses the same half hour. Precedent: half an hour spent diagnosing «the environment has been closed off» — with a
  live environment and the correct account.

  *And an address the round WRITES — a key's allowed networks, an allow-list entry — is measured as the environment records the
  caller*, from a row of its own: the client address it logged at your sign-in, an audit or workflow input. A public IP echo answers for
  whatever route reaches the echo, and a split tunnel sends the environment's hosts one way and the rest of the internet another; a value
  carried over from an earlier round is stale the moment the host's address changes. Precedent: a key issued for the address an echo
  service reported was refused as «invalid signature» on every call — the gateway saw the tunnel's exit — and the round spent a permanent
  key and a pause before the sign-in record gave the right address.

- **A browser-native auth dialog (HTTP basic auth in front of the environment) is invisible to the browser extension, and no number of
  navigations gets past it — ask the user for the entry at the first symptom.** Each of these is sufficient on its own: a page script fails
  with «cannot interact with browser-internal or unparseable URLs»; a script call times out at the CDP limit (~45 s); a screenshot reports an
  error page in frame 0; the tab list shows a new-tab address right after a navigation to the environment. One shell request with the
  credentials from the `secrets` source tells «the host is alive, the dialog is the only problem» from «the environment is down». The
  browser forgets these credentials whenever its data is cleared, so the dialog returns between sessions. **A wall of the same shape
  appearing MID-run** (`origin` null, no scripts on the page) first gets a new tab and one retry — it often clears by itself within a minute
  — and only then a request to the user;

- **when preflight finds the environment in the WRONG state, ask whether that state is itself one of the round's scenarios — and capture it
  BEFORE fixing it.** Fixing is usually destructive to the observation: logging in as the right account destroys the stray session, seeding
  the missing data destroys the empty case, restoring a setting destroys the degraded one. And the wrong state is very often a case the plan
  lists as hard to arrange — an organization with nothing in it, an account with no permissions, a resource at zero. One capture costs a
  couple of calls and buys a scenario that cannot be recreated later; it also hands the executor a reference artifact for the shape of the
  output. Say in the brief who produced that artifact, when, and that it is not to be replayed. Precedent: the live session at preflight
  belonged to a neighbouring account whose organization was empty — exactly the «nothing to report on» edge case; the export was taken from
  it before asking the user to log in, and it became the structural reference the whole round's parsing was checked against;

- **a scenario about an entity's states (statuses, roles, flags) starts with the question «is there an instance of each state on the
  environment» — one request during recon, before slicing the scenarios.** The answer «all objects are in one state» turns half the plan
  into substituted reads, and that is the manager's call to make, not the executor's on the fly. Precedent: all 23 users on the environment
  were `active`, while the scenarios checked the card of a blocked and a deactivated one — the executor worked that out themselves and
  rebuilt the plan (it worked, but at their expense);

  *and a fixture-selection condition the brief would answer with STOP is evaluated by the manager at preflight, by the same query* — the
  brief arrives with the fixture chosen, not with a stop reached after the executor's setup; and a fixture named to the user as available
  is confirmed by one read first. Precedent: a key announced to the user as present was an empty variable;

- **The order of the scenarios is the order of what DIES WITH THE ACCESS, not of the kind of work — the «Session-bound» column.**
  Where access is unstable (a short session, entry only by the user's hand, a flapping environment) the round opens with a batch capture
  of all the evidence into the result file — the contract, reference numbers for every filter value, samples of live records, anchor ids —
  within the first few calls, the interactive part after it under a periodic access check, so that a loss of access costs part of the
  scenarios rather than the whole round: one approach burned down entirely on a dead session,
  the second survived only thanks to this order. But «capture first, interact after» is a proxy, right only while the fragile access
  gates the whole round; where one contour depends on the session and another does not (an API with its own credentials, a queue read
  anonymously, a public artifact), the session-bound contour's *interactive* scenarios outrank the independent contour's *snapshots*, and a
  conscientious executor who follows the letter spends the fragile resource last. Precedent: a brief ordered the batch capture first and
  the independent API's negatives immediately after; the executor deliberately departed from it, ran the whole session-bound contour
  first and recorded why. The same partition splits the reading list (the template says so): on a session that dies in minutes, «read
  the whole list first» and «session-bound steps first» cannot both be kept — a retest brief listed a dozen files «read whole before
  anything» next to «the session might die in minutes», and the executor read two, ran the block, read the rest after, and asked for
  exactly this split. The first half is what the block cannot run safely without — the access and browser pitfalls, the contract
  snapshot to compare against, and the shell pitfalls whenever the block may touch the shell at all, because the executor's own
  instruction reads them before its first shell command.

  *And a bulk source is dumped ONCE even when it is stable* (an execution history, a log index): every later question is a local
  computation over the file — going back to the network for the same history costs minutes and shifts the sample's boundaries between
  answers. Where the source answers only inside a page session, «the file» is the page's own memory — `window.__…` or `localStorage`,
  chosen by whether a navigation lies in between (`browser-techniques.md`, «The page-scripting sandbox and its limits») — with only the
  derivatives and full ids written to disk; a brief ordering the raw dump onto disk orders a download the executor will not make. The
  parsing filters are built one condition at a time: an `A and B or C` returned every event through operator precedence.

- **if the waits in the brief exceed an hour** — the «Waits over an hour» slot says whether observations may be spread across isolated
  environments and run in parallel: «one session at a time» forbids logging in over a live session but not two isolated environments, and
  without explicit permission the executor chooses the sequential route. Precedent: ~85 minutes of nearly pure waiting where two
  observations could have run in parallel;

- **a hypothesis about survivability, flakiness or «it breaks sometimes» requires a control instance, and every expendable has a number —
  the «Control instance» and «Expendables» slots.** Without a control polled rarely, the experiment spoils its own baseline and «it broke»
  cannot be told from the norm: a non-deterministic session loss could only be described after the executor assembled a long-lived control
  session on the fly — ~15 minutes and three burned instances. Without a number the executor either economises at the expense of
  cleanliness or spends blindly, and each clause of the slot was paid for once: the unit — «no more than 8 activations» was meaningless
  because activation did not create a review, which turned out to be the round's main finding; the control term — a challenge budget of
  five was spent exactly as planned, the one outcome nobody had foreseen then needed a control, and the executor took it as a sixth, over
  budget; the transient term — a budget of «2 + 1 spare» came out at exactly zero, and had the last expendable burned on a browser-extension
  transient, the last scenario would have gone uncovered; the restoration — a budget of six status changes closed at exactly six only
  because the last negative probe happened to return the fixture to a sensible value on its way.
  *And where the unit is a PAID call to a third party,* only the calls on the round's own objects count (others share the environment), and it is counted by the request the sender's own log shows going out, by sender
  and path (the host is configuration), and the stop rule is keyed to that request: the product may answer in the vendor's name without
  calling it, and a counter read off its recorded result counts calls never made. Nor is one action one call: the product retries on any
  failure, an unparsed answer included, and a cheap input hides a real one's cost — reserve the worst case before each step, cheap repeats
  first — unless the supplier's own remaining quota is unreadable: then by importance (`planning.md`, «A scenario sensitive to COST»,
  its rider on an outside supplier). Precedent: a stop rule fired on a refusal the product wrote itself; on a retest one real input got
  an unparsed answer, the product retried it, and the action cost five calls.
  *And where a scenario is expected to cost NOTHING of the budget* — the requirement is precisely that nothing is sent — the slot names
  it with its reserve («0 expected, 1 reserved»), and the stop rule says whether it runs after the budget is spent: an executor holding
  «budget spent → no more of these actions» and «reserve one per action» skips it, and the requirement goes uncovered. Precedent: the
  last scenario of a round tested that one client's actions are NOT sent to the paid service; the budget had closed one scenario
  earlier, and the executor read the stop rule as covering it.

- **On a round about APPEARANCE, «may the executor resize the window and take the focus» is a load-bearing condition of the whole round
  — the «Window and focus» slot, settled with the user at preflight, before the scenarios are sliced.** The user shares the environment the
  round observes through, and the scenarios that measure layout are built on changing its geometry; asked late, the restriction arrives as a
  scope correction AFTER the action, with the measurements already taken and the scenario struck out. The request to the user is «do not
  work in this environment for the duration of the round», not «keep the window in front» — otherwise the executor and the user fight over
  the focus and every observation taken while losing that fight is void; and the ban on taking the focus programmatically goes into the
  brief from the start, with what to do instead, because an executor who discovers a working way to raise the window will use it, and the
  user's attention pays. Precedent: both corrections («stop resizing», «do not force the focus») arrived mid-round after the corresponding
  action; the whole width-threshold scenario was struck out with its measurements spent, while the parts the executor could have closed
  instead stayed uncovered.

- **When the launch comes after a WAIT — on the environment, or on the round's own planning — the task's comment thread is re-read in
  the same breath as the launch** — the «Requirements read as of» slot carries the time of that read, the timestamp that makes the gap
  visible. The developer who deploys the build also posts the contract it implements, the defaults, the route the plan guessed wrong,
  while the manager, released by the environment's signal, goes straight to the brief on text read an hour earlier. The round's own
  planning is as long a wait: a plan, a brief and their catalogue reviews take an hour, and the thread moves meanwhile. One read of
  the comments posted since costs a call; missing it costs a brief built on superseded text and a correction competing with the scenarios
  it rewrites. Precedent: the developer posted the implementation contract a minute before the deploy job finished; the executor was
  launched on the old brief; the correction reached it before its first scenario only by luck of timing; on a retest a comment
  adding a dozen cases and announcing a rebuilt database landed while the plan was under review — the brief went out stamped with the
  first read.

  *And a brief inherited from a manager session that stopped mid-round (any harness) carries the writer's environment
  facts:* re-preflight in the launching harness (`preflight-run.md`, «The continuation»); rewrite the Entry state — who is logged in, tool session ids, proxy/env lines.
  Precedent: a brief said «nobody is logged in» and named the writer's tool session; the continuing harness found the account live.

## What goes into the brief

- **The «Fixture» column is a selection criterion, never a value, and the criterion is anchored on the object the scenario OBSERVES —
  not on its owner or container.** A fixed value copied from the docs may not exist on the instance the executor picks: a source value
  taken from a documentation example was an empty slice for every account on the environment. And «a live account», «a recent tenant»
  answers whether the carrier exists, not whether it holds anything to look at — on an environment reseeded by automation the freshest
  carrier is routinely the emptiest, and the executor opens a listing with zero rows. Invert the order: find an instance of the object
  first, take its owner from that record, then check the owner is alive; the same query names the DISCRIMINATING fixture — the owner
  whose records hold a value different from the majority — which keeps a comparison from being degenerate. Precedent: a brief told the
  executor to pick the carrier by recency; the freshest one had zero operations, and the executor's rebuilt selection turned up the one
  owner with a non-default value, without which the round's cross-consumer comparison would have proved nothing.

  *And a burst fixture whose claim is «every caller is served while supply lasts»* is sized by what one caller may legally take: where a
  caller reserves up to N units, a smaller supply is legally emptied by the earlier callers, and the last one's empty hand reads as the
  defect — the brief states supply ≥ N × (callers − 1) + 1. Precedent: a retest brief sized a two-caller burst at three units while
  each caller reserved up to three; the executor resized the pool before running it.

  *And an expectation that names a NEIGHBOUR — «the next row», «the row before the removed one» — holds only where the carrier and
  the rows beside it all differ in the list's sort key.* Rows tied on it have no fixed order: the server may return them differently after a change or for another page
  size, and a correct step then reads as a wrong one. Pick a carrier with distinct keys on both sides, or re-read the list after the
  change and compare with that. Precedent: a retest expected the former second row, got the former first; three rows shared one creation time and had swapped.

  *And a carrier the round reaches through a form's PICKER is a fixture only where that picker finds it.* A select that loads the first
  N records and searches them on the client hides every record past N, while the API that named the carrier sees them all; and a
  shared environment's population grows between rounds — automated runs create records — so a carrier inside the limit at one
  round falls out of it by the next. Before the sanction of any irreversible step, and again in every later round's brief, the carrier is typed
  into the picker of each form it must pass through, found, and the form closed unsent; the picker's limit is written beside the
  current population of that kind. Precedent: a round's plan and its sanction for irreversible steps rested on a carrier one form's
  picker could not find, and none of the steps happened; the retest two and a half hours later found the same carrier gone from
  another form's picker, which had found it in the first round.

  *And where the FIX is a raised limit, the verdict is dated by the population, which grows within the round too.* A picker whose new
  limit sits near the current count of its kind turns from «found» to «not found» while the round runs, so the brief makes the
  executor type the carrier into the picker again at the round's end, and the report states the limit, the count at both moments and
  the growth between them; what lies past the new limit stays the finding's own remainder (below, «A retest verdict is passed on the
  scope of the FIX»). Precedent: a retest found a carrier in a picker raised to a thousand records at 993 of its kind, and the
  same picker lost it thirty minutes later at 1019 — only the end-of-round re-check kept «fixed» out of the report.

- **A fixture that changes SHARED behaviour (an active rule, a price, a flag other runs read) is disarmed the moment its
  scenario is done — the «Disarm after» column, not the final cleanup step.** The cleanup block is written for the round that finishes;
  rounds also stop in the middle — a lost connection, a user's pause, a killed executor — and a disarm scheduled last does not run then.
  «Done» means the decision the fixture steers has been taken, not that the triggering call has returned: under a propagation lag a
  disarm timed by the trigger reaches that decision first (`planning.md`, the restore rider under «FLIPS A SETTING»). Precedent: an
  executor disarmed its rule fixture as soon as it proved unusable rather than at the scheduled end; minutes later the user paused
  the round for a network outage, and the shared environment's nightly preparation passed untouched.

  *And the disarming call is itself an irreversible write on an object the round never probed, so its body is held to the rule for a
  probe's body*: each value checked against the knowledge base's latest measurement on that kind of object, not taken from a test
  helper's signature, which records what some older build accepted; and the brief names a second route for a refusal, because the
  executor may not improvise a new body and a disarm that stops at its first refusal leaves the shared behaviour armed. Precedent: a
  brief closed a fixture that kept intercepting other runs' operations with the status value a test helper used; the build rejected
  that value, the knowledge base already recorded the one that worked, and the fixture stayed armed until the manager closed it.

- **A carrier edited substep by substep keeps each edit until something writes over it.** A helper that fills the fields it was not given
  from the CURRENT record carries the previous substep's change into the next one, and a write the server refused leaves the old state
  to be read as the new one; either way the verdict belongs to a combination nobody planned. Precedent: a brief's helper would have
  tested a changed second field on top of a changed first one, and a letter-case probe on top of a swap — both false mismatches; the
  brief's reviewer caught it before the launch.

- **A write the product counts as harmless — a report request, an export, a log entry — is still a mutation when an automated run on
  the same environment reads «the newest record of that kind».** A suite that waits for «its» report by taking the top row of the list
  filtered by type and time cannot tell the round's record from its own: the round silently feeds it a foreign file, or takes the single
  worker the suite is waiting on. Before planning such writes, ask what the concurrent runs read, not only what they change; where one
  reads the newest of the kind, the writes go behind the same gate as the round's other mutations — the run finished — or carry a
  discriminator the run filters out. Precedent: a brief left report requests outside the «no writes while the run is live» gate as
  read-only; a reviewer found the suite's helper reading the newest report of the type, and the whole write phase moved behind the gate.

  *And a leftover is checked against the runs' PRECONDITIONS too*: a test that first waits until no live record of the kind remains
  times out on it. Precedent: seeds cleared as harmless by their readers alone blocked the domain's main test.

- **The «Closable alone» column says whether the scenario depends on the executor's own limits, and the closable ones go first.** An
  executor's boundaries are not visible from the plan — some calls they refuse by their own rules (financial identifiers, an operation
  that could succeed in transferring value) — and the refusal arrives only when they try; the executor corrects the column from the
  environment, and the correction is itself useful. Precedent: a brief put the decisive measurement first, it turned out to be exactly
  the call the executor cannot make, and three calls went into a doomed attempt — while the scenario labelled «the main open risk» and
  placed second was the one that carried the whole round.

- **A gate step's failure is planned for, not left to the executor.** Where later scenarios need an earlier one to succeed — an object
  submitted, a process started — the table's order hides the dependency, and an executor whose gate step fails works out
  alone which of the rest still stand. The «If a gate step fails» line names the gate, the scenarios that fall with it (recorded «blocked
  by <step>», with what the failure left behind) and the ones that do not depend on it and run anyway. Precedent: a submission to an
  external party failed, the brief described the next step only as «wait for the reviewer», and the executor spent part of the round
  working out that two later scenarios did not depend on it; a third went unrun.

  *And a condition a later step waits on says what it protects from, and the move when the earlier step returned nothing.* «Only if B
  returned the same id» covers same and different, not «B sent nothing»; the reason beside it (a new record would spend the budget) also
  settles an outcome nobody listed. Precedent: «B sent nothing» came up while a shared setting stood changed, and the executor had to stop and ask the manager.

- **with `test-cases: upfront`, the brief carries the analyst's case ids and the verdict on the requirements**. The right to edit is decided
  by the case's own line, not by the session as a whole: an expected result whose source is `spec` is untouchable — a mismatch with it is a
  defect, and rewriting the case to match the facts would legitimize work done against the requirements; an expectation sourced from an
  `assumption` or the `KB` the manual tester refines against the facts, noting the edit. **Steps and preconditions they always refine, in
  both modes** — those are technique (the UI path, the endpoint name, the way to create an entity), not requirement, and forbidding it would
  simply stall the run on «the case says press a button that isn't here»;

- **A check able to REFUTE the round's central hypothesis is scenario 0 of the table, never the tail of the reading list.** The tell
  is what it reads: the rest of the round reads *behaviour*, this one reads the *source of truth* — the contract, the schema, the
  declared route table. It is cheap and asymmetric: confirming it changes nothing, refuting it invalidates every scenario built on the
  hypothesis, so its position decides whether the round is rebuilt at the start or discovered wrong at the end — written into the reading
  list as an aside («grep it, do not read it»), it is done late or not at all, and an executor who does refute it mid-run redesigns on
  their own budget. Precedent: a round's whole hypothesis table rested on «this operation does not exist on the environment»; the
  contract file sat as the last line of the «not needed this round» block, the executor grepped it anyway, and it named the operation's
  real prefix in five seconds.

  *And where the hypothesis is behaviour — «the task's new branch fires under condition C» —* the source of truth is the branch itself,
  and the refuting check is one trigger of it: the smallest object that meets C, one operation, one read of the outcome, before the
  fixture, the budget table and the battery that every later scenario consumes. A proof of deployment (a route answering, a marker in
  the bundle, a log line the new code prints) is not this check: the code can be there and return nothing. The trigger sits in the
  requirement's CENTRAL case, never at a boundary of its input range — a fix that covers the core and not the edge reads «not fixed» from an
  edge probe and stops the round falsely; the edges are the controls that follow a miss. The verdict is read off the product's own
  output for the user, the log line second. Precedent: a round built a shared fixture of six records and a scripted battery of sixteen
  scenarios on «the new branch offers alternatives»; the branch's own log line came back empty on the first trigger, and two cheap calls
  before the fixture would have reshaped the round at its start — and its retest first placed that probe outside the range of free values,
  caught only by the brief's reviewer.

  *And where every UI scenario passes one shared client action* (an upload, a submit), that action is the round's hidden hypothesis: a
  sibling change merged into the branch can break it, and every screen behind it goes dark. Precedent: a form round learned at its first
  click — fixture built, switches on — that the client put the chosen file into the request twice and the server refused every upload.

- **A profile rule that the executor breaks before they get around to finishing the profile must be duplicated straight into the brief — as
  the first line of the reading list.** This concerns rules about reading itself and about the order of work (what to open files with, what
  to read before the first request to the environment, where not to go): the executor takes their first action before reaching the relevant
  paragraph of the profile, and the rule fires into the void. Precedent: «open profile subfiles only with Read, not `cat`» sat in the
  profile's header for three runs and was broken all three times — the executor's first action is a `cat`, and the paragraph forbidding it
  is read after;

- **The «Expected effect» column is never a response code alone — «and establish what actually happened», with the channel that
  shows it.** The code says the call was accepted, never that the operation did anything: an endpoint whose whole job is a side effect
  answers perfectly while doing nothing, and a status-only expectation licenses the executor to stop before the interesting part — even
  where the requirement itself is genuinely only about the code. A wide
  executor closes the gap on their own initiative (and you were lucky), a narrow one does not (and nobody notices). Precedent: «the
  resend endpoint must not answer 5xx» came back `200 OK`; the executor went to the logs and the receiver unprompted and found a silent
  no-op an administrator cannot distinguish from a real resend — the round's most interesting observation, with no place in the brief
  that produced it.

- **After the negative permission probes, the table's last row reads the journal for the run's window — what the refusals were
  recorded as, each refusal's text whole.** A rejected call is supposed to leave nothing or a refusal event; systems routinely record it
  as a performed action, invisible from the call's own clean `access denied`. It is the one moment in the round when you know exactly
  which calls were refused, and it doubles as the check that the negatives changed nothing. Precedent: two Major findings — rejected
  calls journaled as completed operations by roles forbidden to perform them, and an actor's role field carrying the SSO group instead
  of the system role — surfaced only because the brief happened to ask for every action in the window to be listed. The text matters
  because servers enumerate the roles they would have accepted: one refusal proved that the holder of an unrecognised role had fewer
  rights than a guest, which the schema could not have shown.

- **If a scenario may run into a neighbouring contour with a different entry** (another environment, another account, entry by the user's
  own hand, a closed network) — the «Neighbouring contour» slot says in advance what to do: ask through the manager, and what exactly, in
  one phrase, or record an open question and move on. Without it the executor decides alone and usually leaves the finding unproven in
  silence, so as not to spend the user's round. Precedent: a key finding (the admin panel shows a third of the organisation's funds) ran
  into one request to a neighbouring environment behind basic auth and stayed hedged — one entry agreed in advance would have closed it
  in the same round;

- **if a scenario needs reference values (cryptographic constants, test vectors, test addresses)** — the «Reference values» slot allows
  taking them from public sources with the source cited; otherwise the executor spends time on the doubt «doesn't this count as inventing
  evidence» and may give no values at all, devaluing the retest protocol. «Take them from public sources per <standard> and cite the
  source» is unambiguous; «if you can write them out» is not;

- **A negative that needs an entity belonging to someone else carries a concrete identifier in the «Fixture» column — found and
  verified by you, not «take one from the knowledge base».** Refusals of the kind «this email / account / document already belongs to
  another party» cannot be provoked with an invented value, and the real one usually lives in a contour the executor is not logged into
  at that moment; a pointer costs a wasted search or a role switch, and mid-run a switch can cost a whole login cycle. Where you cannot
  get one, say where to look AND say to collect it during the snapshot pass in the other contour, before the run leaves it. And
  the refusal may not come: the value is chosen so that its acceptance would be harmless and undoable without its owner (`planning.md`,
  «Borrowing an object that already HAS the precondition», its rider). Precedent:
  «take another tenant's account from the knowledge base» — it was not there, and the executor was saved only by having taken the
  snapshot under the other role first.

- **A counterparty the round sends to — a recipient mailbox, a target account, a webhook URL — is checked against the system's
  own registry of receivers before the brief names it as neutral.** A system that books whatever arrives at a receiver it knows does
  not ask where it came from: a «neutral» receiver it recognises turns each outgoing operation of the round into an inbound event
  of that system, with every side effect of one — a credit to an owner, a notification to a neighbouring system — the very side effects
  the plan was written to avoid. The receiver that holds is one the round created itself and the system has never seen. Precedent: a
  brief routed every outgoing operation of the round to the account the team funded its test accounts from; that account was the
  intake of a seed account wired to a neighbouring system, so each operation would have been booked there and notified
  onward — the executor spotted it in the operation listing and switched to a receiver of its own.

- **A full value the round WRITES to is copied, never retyped.** A retyped value differs unseen: a long hex literal recalled by its
  head and tail passes every glance. Precedent: a brief's address differed from the recorded one in the middle; sent as
  written, it would have overwritten another tenant's binding — the executor compared it with the source record first.

- **The «Acting identity» column is a ROLE plus the exact account handle, and a step under another role begins with «who am I» to
  the API under test, not with the action.** Switching identity is a side effect of tooling (a cookie jar, a header, a client instance), and
  tooling substitutes a default silently: the call goes out under the previous, more privileged identity, with nothing in the response
  saying whose it was — so the account and its permissions are printed into the result before the target call; on a mutating scenario the misfire is spent from the expendables and cannot be taken back. Precedent: the decisive permissions probe went out under the superadmin through one helper argument too many — caught from the author
  id in the journal, at the price of an unbudgeted irreversible mutation and a re-run. «Who am I» is asked of the API under test: a neighbouring contour's session lives on in the same
  tab — a request from the admin tab to the other contour's API came back under the operator. And «under the company's account» is ambiguous where one organisation holds
  accounts with different roles: «the client's account» pointed at the administrator, who is refused that operation; only the profile's
  repeated warning saved the round.

  *And the role in each mutating row — and in each row on a screen gated by a permission of its own, reads included — is read off that
  permission list, not off the role's name or the round's default identity.* A read is not exempt: a screen whose route checks its own
  permission shows the wrong role «access denied», and the scenario returns uncovered. «The operator
  handles the day-to-day settings» reads true and is not a fact: the server's guard decides, per operation or screen, and the knowledge base or the
  refusal text of the target operation aimed at a non-existent id at preflight names its list (`allowed: [...]`; the probe's conditions
  are `planning.md`'s «Is the permissions fix on the environment at all»). A row whose role the guard refuses yields a refusal by role, not the
  target check. Precedent: twice the knowledge base held the list and the brief went by the name — three mutating rows named a role the
  guard refuses, and the round's key probe moved to a later phase; then a read-only round put a reporting screen under the most
  privileged role, which the list refused, and paid two addenda to cover it.

  *And the identity itself is proven alive at preflight, one sign-in per role the plan's steps use — not only the round's main one.* A
  handle copied from the environment snapshot is a hypothesis: after a data wipe, or with a credential the fixture's owner set
  differently, it answers a refusal, and the executor — who registers nobody and asks nobody — can only record the requirement as not
  covered. Found at preflight, the same fact is a one-line request to the user before the launch — the start-question step `planning.md`
  gives an identity that does not exist yet («The same wall stands in front of a new LOGIN»). Precedent: a role-refusal requirement
  was briefed as «take a live account of each role, check it is alive»; mid-run neither role had a single account that would sign in,
  and the requirement left the round uncovered for want of one call the manager could have made before writing the brief.

- **a compound requirement gets a compound verdict.** Half the requirements of a typical spec are «and»: «the status changes **and** the
  admin sees it», «up to five attempts **and** then it is recorded as FAILED». A binary pass/fail on such an item lies in both directions:
  a «pass» hides the half that was not met, a «fail» buries the half that works. Require a third verdict in the brief — **partial, with an
  explicit breakdown of which half passed and which did not** (in one session there turned out to be 14 such items out of 89 — more than the
  clean fails);

- **if a scenario requires actions from the user mid-run** (the profile limits the executor — clicks that move funds, say), **or the round
  logs in through the browser** (its «Identity fallback» line — «Your own harness refuses a call»), the brief carries the template's «Pause
  protocol» section, filled in. An executor adds none of its lines on its own initiative, and each was once dictated mid-run, after the
  damage: the environment id — the user asked for it in as many words; the exact account to type — a form pre-filled with a neighbouring
  account turned one confirming click into a session under the wrong identity; where confirming is allowed — a request licensed
  confirming a production window «since a failure is also a result», and the manager rewrote it to «reject»; the boundary instead
  of a value — an unpredictable on-screen sum became a ceiling inside which confirming is safe at any outcome; the recorder armed BEFORE
  the request — armed after, it sees only the end state, armed before, it split the signer's events from the page's to the millisecond,
  and that split carried two findings; «do not reload» — a reflexive refresh a minute before a confirm click left the result but neither
  the click nor the signer's answer; the one-word answer — a request to narrate what was seen came back «all done», and calls went into
  telling which half of a two-step pause had happened; the numbered expectation for a human-only result — a verdict on alert merging
  rested on numbers stated in advance, and three of five points put to the user closed from the workflow's own payload. **The manager's half:** read the request before relaying it — the sentence that
  licenses a click on the wrong environment is yours to catch — and return the user's answer **by continuing the same agent** (the harness adapter's «Continue a running executor»), not
  a fork, not a new agent. Group the pauses into series, and fill forms in only while the user is available: a pause of a day or more
  nullifies the page's prepared state. Precedent for the re-entry rule: a signature pause of about fifty minutes outlived a non-renewing
  session; the executor re-entered from a second tab, the signed approval still in the form when the next approver's step came.

  *And a click that needs nothing the executor prepares* (confirming an emailed invitation) is not saved for a series: the manager asks
  for it as the event goes out, while the executor works on — an executor cannot signal mid-turn, so a click left to its turn's end adds
  the user's whole reaction to the round. Precedent: confirmations ready minutes after launch, asked for at the turn's end, cost an hour
  and every saved session.

  *And a deadline the executor holds during a pause* — a shared setting it switched off and must restore in time — runs on the other
  side's clock, not its own: the step it waits for has a duration of its own before anyone reacts, and a window counted from the moment
  the executor finished preparing is partly spent before the request is even read. Precedent: a window counted from the switch-off
  expired while the manager's own ninety-second seed was still running.

  *And the clock is the executor's, never the manager's alone*: a background alarm, armed just before its turn ends on the request and
  set to the deadline minus the time its own restore takes; on firing, the executor restores the setting whether or not the answer came.
  A brief that hands the clock to the manager alone fails silently: the manager wakes only on a message, and a user who does not answer
  sends none. Precedent: the brief made the manager close a shared window after thirty silent minutes; the user never answered, nothing woke the manager,
  and the window stood thirteen minutes past its sanction until the executor's own unrelated watcher ran out — the next window, with
  the alarm armed at the request, closed on time.

  *And a step that resumes on a user action the system itself records* (a signature, a confirmation, a code typed into the page) is
  continued by a watcher on that record — the step's own RESPONSE, its path read off the bundle, not guessed — never by the relayed
  answer («Done»): the answer can arrive hours late, after the session and the page handles have died. Precedent: a wait on «Done»
  expired, the form unsent.

- **A UI round on a task that links a design carries the comparison with that design in the brief.** The design is one of the three sources
  a screen is judged by (`report.md`, «The design has no such screen»), and the only one that can turn a visual «defect» into a choice
  somebody already made. The manager opens the linked node at planning — its metadata says which screens it actually holds, and the link
  often leads to another screen than the one the round needs — names the frames per screen in the brief (the node ids the executor's
  `browser-techniques.md`, «A design-tool MCP on a viewer seat has a hard call limit», expects there), and the executor's screen
  verdicts carry a «design» column. A brief that says «do not pull the design, compare with the text» hands the executor a narrower oracle
  than the report will be judged by. Precedent: a round briefed that way filed «the label is an icon with no text»; one design frame showed the
  same icon, and the finding became an analyst's question after the report.

- **A brief step that differs from the plan's is corrected in the plan in the same pass, or marked «departs from the plan because …».**
  A silent difference hands the executor the choice. Precedent: the plan closed a request with a file at the size limit, the brief
  with a small one; the limit was measured only because the executor chose the plan.

- **if after the recon not a single step remains that can be performed by hand** (everything verifiable reads out of the logs/execution
  history, and the rest needs access that does not exist) — do not launch the executor: a brief with no content burns a round and returns a
  retelling of your own recon. Then put the recon's evidence into the session folder as a separate file (`<N>-recon-<source>.md`) and **name
  in the report, explicitly, the reason there was no manual run** — otherwise the reader will assume the step was forgotten;

### What you have not checked yourself is handed over as a question

**Anything in the brief you did not verify goes into the template's «Open hypotheses» table — a question with the reason it matters, never
a fact, a verdict, or a menu of answers.** The executor cannot tell your certainty from your phrasing, and each wrong wording closes the
search its own way: a stated fact is not re-checked, a pre-authorised «not covered» is adopted, a listed outcome is chosen from. The cost
is invisible in the result file — it comes back as a legitimate-looking row nobody can tell from a real one. The table's legend carries the
wording per shape; this section keeps what each shape cost.

- **A claim about the state of the ENVIRONMENT, least of all one with the verdict attached.** Confirming a negative is indistinguishable from
  never having looked, and shared environments accumulate objects nobody in this session created. Precedent: a brief asserted the
  environment could not hold an object in an intermediate state; one aggregate query found a third of all such objects in it.

- **A doubt about what an INSTRUMENT can do** hands the executor your uncertainty as a verdict they may adopt without looking. Precedent: a
  brief hedged about whether a request sink could delay its response; the setting sat in the dialog the executor was already using, and
  half an acceptance criterion two rounds had left uncovered closed in five minutes.

- **A seeding route you have not run yourself** reads as verified, so the executor spends their attempts making it work instead of asking
  whether it is the right one. Two failures in one round: the claimed producer created nothing (the provisioning lived in a neighbouring
  step of the same suite), and the claimed path was forbidden outright by server-side validation.

  *And where the route is a run of the project's own test framework*, read the test before handing it over. Its preconditions: the
  framework checks them before it provisions anything (a ping of every host it knows, a delivery channel its asserts wait on), and those
  are not the hosts and channels your recon touched — run them by hand at preflight, one call each. What it switches on the shared
  environment for its run: everything created meanwhile inherits it, and a run killed from outside leaves it switched. And whether it is
  disabled at all. Precedent: recon read the admin host only, the framework's setup pinged two front-end hosts that had answered `503` for
  days, and the executor stopped before creating a single fixture; the next executor lost minutes to a delivery service that had died
  between the rounds. Precedent: a brief planned five-minute windows on a test that set the shared timer to thirty seconds for its run,
  and named a disabled test as its fallback.

- **A LINK between two records that recon made by their TIME.** A batch process stamps dozens of objects within one second, and a
  background worker acts at the hours a person would. Join through the identifiers the records carry; where neither is in hand, hand the
  link over as unjoined. Precedent: a date on one object was read as the START of a nightly process because a process instance started at
  that very second — it belonged to another object; in the same brief, late-night edits were labelled an operator's by their hour, and
  the orchestrator named an automated workflow instead.

- **A hypothesis about the SHAPE of the fix** saves a round when you guessed right and misleads when you did not — the fix may validate the
  value instead of removing the field. Precedent, round 3: the argument stayed in the schema and is still required, while the fix was a
  server-side comparison of the value — a behavioural experiment gave `pass`.

- **The fixer's correction to YOUR previous round's description** arrives with the authority of whoever owns the code and quietly reshapes
  the block built on it. Precedent: a fix comment said a global pause «never engaged once, the flag has been false since the migration» —
  the retest found the flag engaging and clearing normally. *The same holds for the team's claim about the ENVIRONMENT* — «the fix is
  deployed», «our requests went through end to end»: check the state flag and the author and creation time of the records it cites before
  the plan rests on it. Precedent: every request the team cited as proof of a working path had been created by the QA account, before the
  fix — nobody had exercised the fixed path, and a control run had to be added.

- **A hypothesis that nothing OUTSIDE the product can settle is marked unresolvable, not handed over as a question.** The product exposes
  the outer operation and never the call inside it; an executor who takes the question at face value spends calls looking for an angle
  and writes «remained a hypothesis». Replace it with the observable consequence you actually care about — a control that discriminates
  the mechanism's *effect*. Precedent: «the block in this response comes from the method the task reworked» cost two calls before the
  executor concluded it was undecidable by construction, and their retro asked for exactly this marking.

- **A list of a probe's expected outcomes BIASES the executor** — it reads as a menu, and the result gets filed under the nearest listed
  heading instead of described. Precedent: a probe brief anticipated a refusal or a success; the server rejected the value by its own
  domain check before the external system was consulted, and the executor flagged that the wording had nudged them the other way.

### A sanctioned mutating probe: what the permission must also say

**A probe is authorised as one call, and the template's «Sanctioned probe» block answers in advance everything the executor would
otherwise decide alone, mid-probe, with the mutation already half-performed.** Twelve questions recur; each costs a line to fill in and an
unbudgeted artifact — or the round's sharpest measurement — to omit. The block states the rule per question; this section keeps what
each one cost.

- **Is the READ channel for the effect alive — before the sanction is asked for?** The rule itself lives under «The observation
  channel» (a dead READ channel plus an irreversible action — preserve the carrier); the block's slot is where it is decided, because a
  sanction is requested at planning, and an irreversible expendable asked for under a scenario whose oracle recon has already shown dead
  is spent on nothing. Precedent: a round asked the user for two irreversible records, one of them for a positive «added → visible in the
  card» whose read channel the recon and a developer's comment had already shown to be missing; the probe was cancelled mid-pause, after
  the user had been asked.

- **WHO PRESSES an irreversible step?** A step the user sanctioned in chat that cannot be undone — a permanent record, a non-deletable
  artifact — is decided at slicing as the user's click or the manager's own call, never left to the executor. Seeing the sanction
  only as the manager's words, the executor stops at the button on its own judgment — a relay round trip the plan never priced. Where «Permissions» says `irreversible: do`, there is no question: the manager presses, or whoever the row names. Otherwise say who presses in the sanction question itself («you will press it, N times» — or «I will make the
  call») and prepare the pause from the start. Precedent: an executor with a chat sanction for two permanent records stopped at the
  button for the user's click.

  *And where the manager presses several,* the executor hands them over as ONE ordered package — each a complete command with its own
  gate (identity, object state) and a latch that aborts a second run — rehearsed first (below), read once, run in order: relays eat a short session, the latch
  makes a re-run harmless (a press: `browser/playwriter.md`, «Another actor's tab»); over an API the gates ship as one read-only script
  the manager runs as is, printing GATE OPEN or GATE CLOSED. Precedent: irreversible steps packaged this way ran in a minute a package
  through the browser, and in seconds over an API with the gate script — three packages inside a ten-minute window.

  *And the gate carries the PERMISSION, not only the object's state*: each condition in the user's words (which objects, on which outcome,
  how many) is a line that stops the script, the outcome the permission left out included; a printed warning is no stop. Precedent: a
  script allowed to press «unless the check returned X» stopped on a different outcome and would have pressed on X, and past the paid cap
  it printed a warning and went on; the brief's reviewer caught both before the run.

  *And where the step uses up the CARRIER of a later measurement,* the gate also reads whether that measurement can still happen
  (the rule: «When the channel that would READ the result is dead», below, checked at the press): the control passed a moment ago,
  the previous half has its result, the budget is not spent. The latch is per press: an interrupted
  series goes on from its first unsent press, never repeating one sent, so its gate accepts the half-done state too. Precedent: a script
  checked only the object's state and would have spent the only carrier with the control dead; the brief's reviewer caught it before the run.

  *And where a packaged step CREATES a record,* its outcome is classed by the id the RESPONSE returns — new, ours already, another's,
  none — and an undeclared class stops the package; the latch is a delta from the baseline, never «no record with this address»,
  which a taken-address probe trips before running. Precedent: an invite to an inactive employee returned «success» with that
  record's own id and stopped a package classing by a registry count; two later «successes» named no record: phantoms only the backend
  log showed.

  *And the latch closes BEFORE the request leaves*: a marker written on success stays open after a timeout, though the request may have
  run, and the re-run creates a second record. A closed marker with no answer → the delta from the baseline is read before anything is
  sent again. Precedent: a submit script set its marker only on success; the brief's reviewer caught that a timeout would have allowed a
  second paid record.

  *And where the step the manager presses is one the PAGE under test takes itself* (a signed request its button sends, a callback its flow
  awaits), the press still goes through the page: the executor holds the page's own request, the manager sends it, the page gets the
  result. A press beside the page measures only «somebody else did it»; a client fix reacting to its OWN action stays unmeasured, the
  irreversible steps spent. Precedent: the manager sent two such requests by script; the client fix polled
  only after the page itself had sent one, and the section stayed stale both times.

- **May the hostile values be COMBINED?** Escaping, encoding and injection checks come as a matrix, and one artifact usually carries all of
  them — four mutations become one and the restore shrinks to a single call. Precedent: four hostile characters were folded into a single
  rename by the executor's own initiative, closing the escaping requirement in one mutation and one restore.

- **What if it fails in an UNANTICIPATED way — is a control call in the budget?** Precedent: the probe was refused with a self-explanatory
  message and the executor judged a control unnecessary, recording why — the right call made without cover, and on a vaguer message the
  round would have stalled on an approval round trip.

- **When the probe is «overshoot the available amount», cap the OVERSHOOT, not only the probe.** The reverse routes the whole excess back
  through the fixture and leaves a journal entry of that size forever. Precedent: an executor kept the excess minimal on their own and noted
  that the brief had not said to — the restore had to pass a sum two orders of magnitude larger than anything else in the round.

- **What does the REVERSE leave behind? Where it is already known not to work, say so and declare the residue expected.** A reversibility protocol reads as a promise,
  so a known defect that makes the restore impossible costs attempts hunting for a way back, or the probe skipped. You usually know before
  the round — it sits in a review remark or a comment on a neighbouring task, read at step 1. Precedent: a probe aimed at the one field
  whose clearing was already filed as a deferred remark came back with the value stuck — the right outcome, obtained without cover.

  *And where the reverse is a lever that switches a process OFF*, it does not drain what the process holds: a queue, a pending retry or
  a scheduled job started under the lever fires at the next switch-on, on whoever flips it, against whatever the carrier has become.
  Before the lever is pulled the brief names that residue and its drain (a window where it fails harmlessly, a cancel, the carrier
  moved out of reach), with its own gate. Precedent: an integration switched off to end a retry observation still queued one
  transmission; the executor improvised a gated drain, and it went out for a carrier that had left the eligible status — filed as a defect.

  *And where it is not yet KNOWN whether the reverse works*, a probe parked only for that reason is written conditional on the scenario
  that settles it («once N removed its object cleanly, run X within the budget left»), never «not covered». Precedent: two probes
  parked as «would create a record» were sent back once clean deletion was proven.

- **The budget's unit is the PROPERTY being demonstrated, not the round.** A scenario about rendering, formatting or derivation has two or
  three independent properties, each needing its own crafted value; a per-round cap silently picks one and the verdict borrows the rest
  from an adjacent component. Precedent: a round proved the rounding on a value it crafted and had to leave the grouping unproven, purely
  because the brief capped mutations per round rather than per property.

  *And a paid unit that can move no verdict is not asked for.* Before the price is put to the user, each unit is written beside the verdict
  only it can move: a carrier that differs from an already planned free one in TWO conditions at once proves neither
  (the pair rule: `planning.md`, «The main run and its control»). Precedent: a permission was obtained for a paid check whose carrier
  differed from the free one in two fields at once, so no verdict hung on it; the plan's reviewer dropped the unit after the user had
  already answered.

- **What if the probe is ACCEPTED and starts something that runs on?** A negative that unexpectedly succeeds often leaves something alive
  instead of a record to cancel, and the executor then decides alone whether to stop shared infrastructure. The process is also the
  finding's best evidence. Precedent: a replayed registration was accepted with no request behind it and started a process retrying its
  status check forever; the executor left it running and recorded the id.

- **A paid probe run by code — a timed BURST, a PACKAGE of steps — does its machinery work before the money goes?** A race probe sends several calls at chosen
  offsets in one page call and parses each answer, and each part — offsets, waits, parser — fails silently,
  spending the one paid attempt on an unreadable result. The executor rehearses the same code with the paid mutation swapped for a
  harmless read under the mutation's alias, no budget flag set and no result stored, and reports the offsets on the
  server's clock before the pause (the clock: `planning.md`'s overlapping-operations entry; the permission: its «The gate before an
  irreversible step») — this asks whether the machinery reads. A PACKAGE is rehearsed the same way, transport included: each step's
  request built and sent on an inert target (a non-existent id), since a later step's body — a file, a multipart — is otherwise first
  built on the paid press; the function returns its partial result on an exception. Precedent: a three-step package rehearsed up to
  its last gate threw on that step's request builder after two steps had reached the server; which had landed was recovered from the
  access log.

  *And where a step fills a FORM*, its required fields are read with every switch in the position the press will have: a switch turned
  on can make new fields required. Precedent: a package that set a flag on a record did not save — the flag made three more fields
  required, and the rehearsal, ended with «Cancel», had not shown it.

  *And where a gate re-checks state BETWEEN steps*, a rehearsal of each step alone never runs the gate in the state it will meet: after
  a successful step one, its own record is already there. The rehearsal runs the gate once against a registry with step one's result
  substituted in, or on two inert targets in sequence; a gate written as a per-step delta from the baseline (the packaged-CREATE rider
  above) does not trip on it. Precedent: a package of creates whose gate demanded that none of the stage's
  records exist stopped itself after the first create — on the record it had just made; the rest went as a second stage.

  *And where the burst's branch rests on a value a THIRD PARTY assigns at run time* — a grade, a score, a review outcome that can
  forbid the very action the branch needs — the gate reads that value after it is assigned and before the first paid press, and a
  forbidding value aborts the attempt: the carrier is withdrawn by its free reverse and a fresh one taken, and the budget holds one unit
  in reserve for exactly that draw (how often the value forbids here is counted before the price: `planning.md`, «A scenario already
  blocked by a SANCTION», its third-party rider). Precedent: a race «our side first» drew the one grade at which only the other
  side may act; our side's call was swallowed, no race took place, and the reserve had been spent on another scenario, so
  the branch went uncovered.

- **WHAT exactly goes out — the body, field by field.** «A non-existent id» reads as harmless, but the product decides which check sees
  it first: one field may reach a validation that refuses at once, another a lookup that fails with a server error and pages the people
  on call, on every call — a made-up id is silent for the DATA (`planning.md`, «The order of the server-side checks»), not for the alerts.
  The manager writes the body out whole and checks each field against the knowledge base for such a value; the other fields are chosen
  by that order, as for any negative. Precedent: a permission probe on a reversing operation was briefed as «a non-existent record»; the
  knowledge base already recorded that a non-existent child id there answers a server error with two alerts per call, and the executor
  had to drop the field mid-round to keep the probe silent.

  *And the body's shape follows the operation's served contract, required set first: a knowledge-base example is its day's
  contract.* Precedent: a paid create had two renamed fields and lacked a newly required one; the executor's contract gate stopped it.

- **WHICH object takes the mutation — is it free, and can it serve?** The sanction question names the objects by name, and the user
  answers for those names: an object that turns out to be an autotest's anchor, another task's live fixture, empty of what the
  probe consumes or in a state the client does not offer the action for forces a swap after the answer, so the user sanctioned
  something never done. Both are settled before the question: «not used by anything» by three cheap reads — the test code searched
  by the object's id and name, its own description field, the environment snapshot — and «can serve» by one read of what it holds
  and, for an action the UI offers, by the client's condition for offering it (a menu item hidden by status) read in the served
  bundle against the object's state; a mismatch puts a spare object into the same question. A swap after the answer is a new
  question: the sanction covered the old name. Precedent: sanctions went to an autotest's balance anchor, a developer's fixture and,
  in later rounds, a supplier with nothing in stock and an invited account the client offers blocking for only once it is
  verified and active — each found out after the answer, the first two swapped onto objects the user never saw, the last row left uncovered.

- **WHEN it runs — inside the scenario it serves.** The executor walks the run order; the sanctions block reads as permissions.
  Precedent: a price change left in the block ran after the resubmit it had to precede; its snapshot came out `partial`.

### What a recon fact may claim

**Everything recon measured goes into the brief as a row of the template's «Recon facts» table — the value, its kind, its source, its
date and the boundary it was taken within.** Each column exists because a fact without it has misled an executor: a retelling made them
re-measure what the manager already held, an undated state was taken on faith after it expired, a kind-less row inherited the authority
of the contract values beside it. The shapes below are the kinds; the table's legend states each rule, this section keeps what it cost.

- **A value, not a retelling.** Recon retold in words («there is a retry limit», «there is no extension») forces the executor to obtain the
  numbers again — in one session they grepped the bundle themselves although the manager had already seen every one of them. For FE
  tasks, «is the fix deployed?» is answered most cheaply by grepping the served bundle for the names from the task description — an
  observable distribution, not the repository — and in one session two curls and a grep took two minutes and produced the round's main
  finding, confirmed afterwards by black box.

- **An endpoint's path and method, verified together by one probe — or marked unverified.** The product's documentation is a summary,
  not a source: an operation that exists only in the docs answered 404 on the environment while a neighbouring endpoint carried the
  scenario on an undocumented parameter; in another round a documented POST turned out to be a GET with query parameters, and the
  executor paid for both with a tour of 4xx.

- **Dated, and with the boundary of the sample.** Contract constants are stable, state is not: a proof rested on «the free remainder is 0»
  while the held share had been released a day earlier, and only a re-check of the precondition saved it. Counts carry their window: three
  days of recon, against a brief asking for the retention window, missed a run and cost a pass. A *mechanism* claim is dated by the build, because it arrives with a consequence for the method («therefore assert on
  the synchronous response»): a brief's «this path skips the event outbox» met a build where the record came through it
  seconds later; an assertion written from the brief would have flaked. A *negative* names the places looked,
  in the executor's terms: «no money field carries a long fractional tail», checked on three keys of one array, missed a fourth column
  on that screen, from another formatter. A negative off a store with retention names the window — «none in it» is not «not used», a fresh
  action decides: «no run of this process in its history» (kept days) read as «this build does not use it» cut from the brief
  the channel that would have shown the probe's failures in one read.

  *And where the negative is «this step costs nothing»* — no paid check, no irreversible trace — it is read off every past record of
  that step's kind, the list filtered by kind and its length equal to the total; a page of the newest records answers for the kinds that
  happened to be on it, and no records of that kind at all leaves the price unknown, not zero. Precedent: twelve of fourteen records, all of another kind, were read as «this kind is never charged»; one of
  the two unread was the charge, and the first submit broke the user's cap.

  *And where the mechanism was read off a process's history, it names the BRANCH that execution took, besides the build.* A history shows
  only the path that ran, so a fingerprint read off a success says nothing about the failure path a fix may live in. Precedent: a retest
  brief carried «on the current build the long timer is still started after the call», read off a request whose reconciliation
  succeeded; the fix cancelled that timer only after a failed reconciliation, and the true fact read as evidence against the fix.

- **Contract values are fact; the composition of the interface is a hypothesis to confirm by looking.** Mixed into one table, the second
  kind inherits the authority of the first, and the executor meets a screen that does not match it. Precedent: a brief listed a row menu's
  three items from the localisation map; the live menu had two, and the third operation lived in a different control — perimetered
  correctly only because the brief demanded behaviour over artifacts elsewhere.

- **An oracle built on what a FIELD IS CALLED is a hypothesis, never the primary.** It comes from the same schema as the real constants and
  live data will not refute it in advance — on the records seen at planning time the two fields are equal, which is exactly why the pair
  looks usable. Precedent: a brief offered a field pair as the way to tell two amounts apart; the field named for the original value held
  the current one on the target records too, and the round survived on the arithmetic oracle written in as the fallback.

- **A reading of MINIFIED code is handed over as the excerpt, and as a LOWER bound.** The strings are quotable, the control flow around
  them is reconstructed by eye, and a reconstructed model is worse than no hypothesis: a brief said a status label came from a lookup with
  a fallback, the code held a plain conditional, and the executor burned probes proving the fallback theory wrong. The excerpts name
  carriers that exist, not all that do: recon read a value's display as one hover-only carrier, the product had three, and the primary
  one — a labelled row on the card — appeared nowhere in the excerpts. A code hypothesis is settled by behaviour and by the COMPOSITION of
  the output, not its count: a slice to the first element read as «two values selected, one applied» and was a single-select dropdown;
  two filter states returning 486 and 6+486 rows gave the same page count, and only the rows told them apart. «Not in the build» holds
  only across every chunk (`browser-techniques.md`, «Bundle and route discovery»).

  *And where a literal's COUNT is compared across two builds,* the brief carries each match with its surrounding text, never the delta's
  meaning: a count mixes the product's strings with its libraries' internals, and a fix may move a string to another syntax rather than
  remove it (the per-finding marker grep it feeds: `planning.md`, «A retest whose trigger the tracker does not date»). Precedent: a
  retest brief read an unchanged count of a placeholder marker as «the raw placeholder probably remains»; the matches were the localisation library's own code, the fixed strings used another placeholder form, and probes went to
  disproving the brief before the screen was measured.

  *And where a VALUE is read off the bundle* — a page size, a limit, a timeout — it belongs to the product only when it sits in the
  product's own code (its options object, its query variables, its locale); the same number inside a bundled library is that library's
  default, which the product usually overrides at the call site. The brief writes it as a hypothesis with the excerpt, and the executor
  reads the value the screen actually sends or shows. Precedent: a brief expected ten rows per page, taken from a table library's built-in
  default found by grepping «pageSize»; the product passed fifteen, and the plan's expectation came back as a question to the analyst.

- **An identifier SCHEME is a convention, and a rebuild is free to change it.** Read off every existing record it reads as a constant;
  the objects sampled are old, the object the executor creates is new, and «not found» then reads as the thing being absent. Precedent:
  the build deployed that morning had switched the scheme, the executor's lookup answered «not found», and for half a minute that looked
  like confirmation of the round's central hypothesis — while the object's own field held the real address all along.

- **A contract read out of the CLIENT's own query documents carries names without types.** The composition is exact — the artifact embeds
  the query text verbatim — and every type the manager fills in from the shape of a name is plausible and several are wrong the same way:
  a plural-sounding scalar, a singular list, a nullable non-null. Precedent: a liveness contract taken from a bundle's embedded query went
  into a brief under «facts of the contract (introspection)»; the executor's own introspection disagreed in four places, and their retro
  noted that a test written from the manager's table would have been red on the first run.

## A retest round

**A retest brief carries the template's «Retest» section, filled in — the fingerprint, the fix's scope, the previous round's verdicts
line by line, what remains, what is already filed, what is forbidden for the duration of a check.** Each line is a way a retest has
been wrong about the one question it exists to answer, «what is different now»: the entries below keep what each one cost, the
section states the rule.

- **The build's fingerprint is an item of the brief — taken FIRST, repeated as the last action, and again after any anomaly.** Taken
  only at the end it is taken after the fact; at both ends the pair answers «did the environment change under us», and the third
  reading is triggered by the event that makes the answer matter. In the gate of an irreversible press it is compared, not only
  printed: a build other than the one the rehearsal ran on stops the press until the two are diffed. A negative is a full result — build versions are opaque hashes, and
  «development must confirm the fix is in the build» beats silence, which lets the reader take as verified something never checked.
  Acceptance then requires the version the run actually exercised, or the verdict cannot be tied to a build and the next retest starts
  with archaeology. Precedent: a round took the fingerprint at both ends as instructed, and the redeploy that had wiped the environment mid-round surfaced
  only because the executor happened to re-read the deploy jobs after re-seeding; another retest had to reconstruct that the round
  before it had run on the previous bundle. How the same reading dates a retest's trigger is in `planning.md`, «Dating the build».

  *And where the fingerprint CHANGES mid-round*, the scenarios already passed are neither silently inherited nor all re-run: the old and
  the new artifact are diffed for exactly what the round measures (the components, classes and texts its scenarios read; the diff itself:
  `planning.md`, «A shared environment gets deployed to mid-round»), and that diff decides — unchanged, the verdicts stand with their
  build named in the report; changed, the scenarios that read it run again. A server's build, named only in its answers, leaves no
  artifact to diff: the paragraph below holds there. The brief says so, or the executor has to choose alone. Precedent: a front-end was
  rebuilt halfway through a read-only round; the executor diffed the bundles on its own initiative and asked in its retro whether that
  was enough.

  *And where an answer, or the process it starts, names the build that served it*, the request helper prints that build beside every
  answer: a quiet redeploy shows no anomaly to trigger the third reading, while the print dates the switch to the call, and only the
  calls before it are repeated. Precedent: a retest whose helper printed the worker's build after each call saw the switch at the third one and
  repeated two.

- **«Nothing has changed since the last round» is a claim about a fact, and the fingerprint does not establish it — one behavioural
  probe does.** The fingerprint answers «was the client rebuilt», never «did the server change»: a service is redeployed without
  touching the version it reports, and behaviour a whole round rested on moves with it. Before proposing that a round is pointless,
  and before writing «the environment is unchanged» anywhere, spend the one call that probes the previous round's sharpest finding;
  the brief says the general form, because it governs every verdict the executor writes: **matching versions are not grounds for
  inheriting a single measurement.** Precedent: a round whose every external signal said «nothing moved» was running on a server
  redeployed in between, and the previous round's Blocker had been fixed — «do not run the round at all» had already been put to the
  customer as a legitimate option, and the probe that refuted it was one call.

- **A round that resumes after a CALENDAR WAIT starts by reading the OBJECT and when it was last touched — never the process that was
  supposed to act on it.** The brief writes itself around the mechanism under test, so the executor opens its execution history, finds
  exactly the event the previous round predicted, and starts writing verdicts — while the object may have been destroyed days earlier
  by another actor, a restarted worker, a neighbouring run. Both facts coexist: the mechanism fired correctly AND the row it acted on
  was already overwritten. A last-modified that predates the expected event is the whole detector, and the sweep of the entire waiting
  interval is what explains the discrepancy. Precedent: a three-day expiry experiment came back with a textbook timer event and a clean
  terminal result, while the request itself had been failed two days earlier by a restarted worker replaying old jobs — found half an
  hour of verdicts later, and the executor's retro asked for exactly this inversion.

  *And what the resuming round reuses — the previous round's helpers, its series logs — is named by a path inside the session folder.*
  The harness's scratch directory does not outlive the wait: a restarted conversation or a routine cleanup empties it, and a brief that
  says «reuse the helpers of round N» then points at nothing. So the round that seeds a long wait saves what a later round will need into
  the session folder before it ends, and the resuming brief names those paths. Precedent: a collection round three days after the
  seeding found the scratch directory cleared by a restarted conversation; the brief still said «reuse», the executor rewrote the
  helpers from the result files, and the raw series logs of three earlier rounds survived only as the excerpts quoted in their results.

  *And a resumption whose moment is known in advance is started AT that moment by the harness's scheduler, not by whoever remembers.* A
  deadline, a timer, an expiry fixed when the fixture was created gives the collection its window to the second; the round is launched
  minutes before it (the adapter's «A round at a set time»; a harness without a scheduler — the user is given that minute to start it),
  and its series is keyed to absolute times around the moment. Precedent:
  three collection rounds spread over three days were each launched by a one-shot schedule minutes before their deadlines, and every
  resolution point landed inside its window.

- **A mutating script that worked last round is not thereby ready for this one.** It carries that round's one-time request ids, a
  relative path to its snapshot, functions another script had defined, a target that round deleted — so it creates nothing, or dies after
  its mutations and before printing their evidence, and its restore step dies with it. Precedent: a brief called such scripts ready after
  fixing only the folder's name in them; the brief's reviewer found spent ids, a delete of a row no longer there and a restore that would
  have left a shared object switched on.

- **On a retest, first check that the observation path itself is still alive, and rest the verdict on the final artifact rather than on
  an intermediate UI state.** A «symptom of the defect» goes stale together with the build: the symptom was «zero checkboxes ticked
  while storage is non-empty», and on the fixed build the dialog started closing by itself — a DOM snapshot taken during the closing
  animation looked exactly the same. The executor nearly recorded a false reproduction and was saved by a control file.

- **Set the retest of a finding on substituted responses rather than on an expendable instance when what is being checked is the
  client's reaction.** A reaction to a refusal (logout, retry, rollback) is reproduced by intercepting on the client side: no expendable
  is spent, no one else's state is spoiled, the run is repeatable; the real refusal is left for a single control run (substituting under
  a client cache has its own order — `browser-techniques.md`, «Intercepting, replaying and substituting network»). Precedent: the
  expendables ran out and a stray live session turned up in the environment — emulation delivered a full verdict on two requirements
  where the real path was already unavailable.

  *And a substituted SUCCESS carries the real response's shape — its ids included — not an empty body.* A client often
  branches on a field of the success response (an id it then tracks), and `{}` is a different input that takes a different branch.
  The body is built by the rule of `browser-techniques.md`, «An irreversible mutation whose CLIENT reaction must be seen» — from the
  response's own shape: a real one from the previous round's log or, with none, the client's own intercepted operation, never the
  contract alone (the rider below); its ids are replaced by inert ones. Precedent:
  a dry run substituted an empty success for a submit and saw the list re-read once; the real submit, whose response carried the new
  record's id, started a ten-second poll — the dry run had measured a branch the product never takes.

  *And where the brief writes the substituted body itself, it gives the VALUES, never the shape.* A body assembled from introspection or
  the contract lacks what only the client's own operation asks for — a cache's type markers, the fields of a fragment — and a client
  with a normalised cache drops the object's fields without them: the screen renders raw dictionary keys and unrelated errors that read
  as a defect. The executor builds the shape from the client's intercepted operation (`browser-techniques.md`, «Patch the response by
  the SET OF FIELDS», its absent object) and the brief names only which values to set.
  Precedent: a brief handed over a «nothing configured yet» body built from the type's introspection; the client's fragment needed the type
  marker, the screen showed a raw translation key and an unrelated warning, and the attempt had to be voided and redone.

  *And where the substitution has to outlast the client's own retries — «what does the screen show once it gives up» — it ends by time or
  by a switch, not by a count.* The delays read off the bundle are what the code declares, not how often the page asks: several observers
  retry at once. The executor logs the reads with their times first and lifts the substitution only after the final state is on the screen
  (a refused mutation behind a click: `browser-techniques.md`, «An irreversible mutation whose CLIENT reaction must be seen»).
  Precedent: a brief took four growing pauses from the bundle and substituted six reads; the page asked about three times a second for a
  minute, the six were gone in two seconds, and the boundary had to be measured again another way.

- **A retest verdict is passed on the scope of the FIX, not on the original wording of the finding — and a defect found beyond that
  scope is a new finding, not a live one.** Findings are written broadly («this role can be granted at all»), what the team accepted is
  narrow («remove it from the form»); merging the two reads as «the fix did not work», which is false and costs the developer a
  pointless round, while splitting them lets the customer set the priority of the new one. Precedent: a round reported «the fix is
  cosmetic, the defect is alive on the server», and the customer's answer was that the task had been to change the form — done — while
  the server-side route was a separate defect for the side registry.

  *And where the fix carries a CONDITION of its own — the rule now holds for some types, roles or states and not others — the inputs it
  leaves out are inside the fix's scope, not beyond it:* the finding named the field, the fix narrowed the guard, and what the narrowing
  excludes is the same defect on the same route. That is a partial fix — the finding stays open under its id, its cell narrowed to what
  still fails, and its verdict row `partial`; a new id is only for what the old finding never covered. «The same outcome by another
  route» means another channel or layer, never another input class of the same control. A fix that RAISES a bound — a list's limit, a
  polling window — is the same shape: what lies past the new bound is the finding's own remainder, and «real runs never go that long» is
  an argument about the priority, not a verdict, so the plan's expected effect does not pre-label it «a boundary, not a defect».
  Precedent: a «required field» fix applied only to one type of record; the remainder for the other type went out under a new id, and
  the report reviewer pulled it back — the original finding had been closed as fixed while its own field still saved empty; a later
  retest repeated the slip on a status poll whose window was raised from about a minute to three, which the plan had pre-labelled a
  boundary and the draft report then listed as fixed.

  *And where the finding itself offered the team a choice — «make A mandatory, or show the refusal» — the choice is the team's.* Any
  offered way that is done, and removes the harm the finding names, closes it; a retest that also asks for the other way moves the goal
  after the shot. A fix that is none of the offered ways is measured against the harm. The requirement's own row is judged separately and
  may stay `partial`. Precedent: a brief split such a row into two halves, the executor returned «partial» by its letter although the
  second offered way was done in full, and the manager had to re-rate it at acceptance.

- **A previous finding quoted into the brief says whether each value is a RAW ENUM or a caption the user sees.** Findings mix the two
  freely, and the compression into a brief keeps whichever was shorter; the executor then meets a screen whose captions do not match the
  quoted list and must decide, mid-run, whether the product changed or the brief is loose — on a retest, the one doubt that is least
  affordable. Precedent: an executor lost half a minute deciding whether a dictionary had changed under them, rescued only by remembering
  that the bundle hash was unchanged and the captions had nowhere to change from.

  *And where the fix renames or merges the options of a control*, the retest table carries the raw value each option SENT in the previous
  round, not only its caption: a merge keeps one caption and picks one value, and the value it drops is a regression the new caption hides.
  The executor who holds only captions sees «one option, as asked» and passes it. Precedent: two intermediate statuses were merged under
  one caption, the surviving filter option switched to the other status's value, and the record in the dropped status vanished from the
  filter; it was caught only by the report's reviewer reading the first round's request log.

  *And the finding's text in a retest row comes from the finding's own record* — the registry row, the report or addendum it was filed
  in — never from the plan's one-line gloss of it: a gloss keeps one half of a finding that names two defects, or borrows its
  neighbour's wording, and the executor measures the half the brief named. Precedent: a retest row described a finding as «amounts in
  base units» from the previous plan's summary; the filed finding was the deadline format in another set of letters, and the executor
  split the verdict mid-run after reading the registry itself.

- **A discrepancy found PASSIVELY on a retest proves that it exists, not that the defect reproduces on the current build.** Before the
  verdict «still broken», either date it — did it arise after the fix (for external data, its holder's own timestamps) — or reproduce
  it by a controlled fresh action with a baseline before and the value after: «the discrepancy exists» → «when it arose» → «reproduces /
  fixed». Precedent: a mismatch inherited from before the fix was nearly reported as the defect living on. The fresh action is the TARGET
  operation alone; operations that re-synchronise the same state through another path mask the trigger under test, and the brief names
  them as forbidden for the duration of the check.

  *And where the defect lives in a value WRITTEN AT THE MOMENT OF AN EVENT — a failure message, a snapshot, a rendered text stored
  with the record — the old record can neither confirm the fix nor show the defect alive, so the retest starts by securing a fresh
  carrier.* A fix changes only the records produced after it; re-reading the old one after the deploy yields the same evidence as
  before, which reads as «not fixed» and is only «not re-written». One read of the old record at planning shows which case you are in,
  and the plan budgets the event itself — by whatever route the environment still allows, since the previous round's lever may be gone.
  The old record goes into the report as a gap of its own, not as a regression (`report.md`, «A task that fixes a known defect's
  mechanism going forward»). Precedent: a retest of a
  leaked internal error in a stored failure text found the original row unchanged after the deploy; the fix held on the first failure
  produced after it, and the row stayed visible, raw, in the one console that prints the stored text as it is.

- **The brief writes out not only «what recon says is fixed» but also «what remains».** A remainder named in advance gets checked in
  the same motion and comes back as a separate finding rather than as a doubt. Precedent: «the refusal branch is inverted, but the retry
  limit is still there» — both halves were confirmed, and the remainder became a Minor finding with no extra pass.

- **The findings ALREADY FILED against the surfaces the round will look at — this task's and the neighbours' — are named with their
  ids.** The screen under test is shared: a header, a common formatter, a text passed through from another contour all carry defects
  filed by other sessions, and an executor who meets them either spends calls establishing novelty or files a duplicate that acceptance
  has to unpick. The list is the step-1 grep of the session reports and the side-findings registry by the screen's name (`planning.md`,
  «The tracker is searched at step 1»), not a second search. Precedent: an executor reached the end of a round before discovering that
  two of its observations (an untranslated back button and a raw driver error in a failure message) had been filed by neighbouring
  sessions — its retro asked for exactly this line.

  *And a filed finding that decides a scenario's outcome goes into that scenario's «Expected effect» cell, not only into this list.*
  Written apart, the two read as a contradiction — the cell expects what the requirement says, the list says the build does otherwise —
  and the executor has to work out which one the verdict is measured against. The cell carries both: «by the requirement — X; by finding
  <id>, last measured <date> — Y». Precedent: a brief expected a request to show the «expired» status while listing, two items away,
  the open finding that the status never changes; the executor reconciled them itself and its retro asked for the single cell.

- **A retested property that appears LATE in the flow gets a line for an unforeseen failure EARLIER in it.** A file name, a message, a
  column all sit after the reads that build the result, and an obstacle nobody anticipated can stop the flow before them: the gateway
  throttles the burst of reads the feature makes, a dependency refuses once. Both outcomes are needed and neither cancels the other, so
  the brief says in advance: the bare failure is reproduced twice, the second after a quiet interval that rules out the executor's own
  traffic (the two readings of `planning.md`, «The channel is closed»), and kept as a candidate; the fixes are then checked on a
  client-side scaffold that removes only that obstacle (a retry that honours the throttling answer's delay) and touches nothing the
  verdict reads — the legitimate workaround of `planning.md`, «A gate that stops the run is not a ban on initiative» — every result
  under it marked, and the report leads with the failing flow. Precedent: a retest of two fixes found the export dying on the gateway's
  rate limit after sixteen requests; the executor had to decide on the scaffold alone, and its retro asked for this line.

## While the executor is running

- **any message to a working executor — a scope correction, an answer to a pause, a resume — does not assert the state of the environment
  but dates it: «as far as I know, as of HH:MM …; verify the actual state and work from that».** You see the world through the result
  recorded up to the last file save, while the executor has moved on: the claim «you have not mutated the environment yet» turns into a
  false premise on which they will either start from a clean state that does not exist or spend a pass on diagnostics. And **when you take a
  scenario out of scope, add «if it has already been performed — keep the result and the evidence, and mark its status as completed before
  removal»**: otherwise the executor has to choose between your instruction and proof already obtained. Precedent: by the time a scope
  correction arrived, the scenario it removed had already been run along with three other expendable steps — the executor kept the evidence
  and wrote the amendment themselves, but the loss was one message away.

  *And where the message relays the user's answer to a pause,* the time in it is taken from a clock (`date -u`, «A state created by preflight») at the moment of writing — the
  conversation does not show how long the user took, and a time inferred from it is a guess that reads as a measurement. If the pause
  rested on a deadline (a session's expiry, a window in a running operation), compare the two and say «the answer came after <deadline>»
  in the same message, so the executor re-reads the access before anything else. Precedent: a manager relayed «clicked, at about HH:MM»
  from memory; the executor's recorder showed the click 75 minutes later, after the session the pause was sized against had expired —
  only the client's own retry after a silent renewal kept the expendable from being spent on a `401`.

  *And where the user asks for a PAUSE,* the message has the executor close the round's live operations before it stops — or list each
  with the moment its timer runs out — because a pause of unknown length turns every open operation into a record the round leaves
  behind, judged against the automated runs' preconditions («What goes into the brief», the «harmless write» line) — the in-flight
  counterpart of disarming a shared fixture at its scenario's end («A fixture that changes SHARED behaviour»). Precedent: a pause
  asked for mid-round lasted three days; the message only asked for the live objects to be recorded, and two of them held a shared
  reserve the whole time, breaking an automated run's «no live record of that kind» precondition until the resumed round cleaned up.

  *And where the USER acts in the environment mid-round*, the message is a dated addendum quoting the user; the executor stops
  and is relaunched from its result: steps written for the old state never run against the new one.

- **Another person may be working on the round's carriers — the brief gives the executor a quiet window, not a stop.** A developer checks a build just deployed, and «occupied → return a
  summary» in the brief costs a whole relaunch for an interruption of minutes. The window is a wait with a ceiling: before each
  block the executor reads the log for foreign writes; one found → it waits for N minutes of silence and takes a fresh snapshot, and only
  past the ceiling restores its own changes and stops. The log is read once more after the block: a foreign write inside it leaves the
  result with two possible authors, so the block is repeated. Precedent: a developer's four-minute check ended a round before its first
  scenario; relaunched with a five-minute window, the round ran all of them.

- **The manager's own login during the round uses an account the executor is not working under.** A server that keeps one session per
  account, or rotates the refresh token on every login, ends the executor's session the moment the manager signs in as the same account:
  the executor meets a bare `401` and spends a rate-limited login link re-entering. Where only that account serves
  the check, the executor is told first and the re-entry is counted in its link budget. Precedent: a manager signed in to view one
  screen as the account the executor's scripted session used; the executor's refresh came back `401` mid-scenario.

  *And the same holds for a SIGNING key when the manager writes to the environment in parallel* — a step only the manager can run (one
  with the user's hands) sending transactions while an executor sends its own. Two senders on one key take the same per-key sequence number
  (a nonce): one transaction replaces or stalls the other, and an executor's latch keyed on «nonce = expected» refuses its own send. The
  brief names the keys that are the executor's alone and the manager signs with another; where only one key holds the role, the brief says
  the key is shared and both sides check «pending nonce = latest» right before each send. Precedent: a manager sent two transactions from
  the role's only key while the executor's round was sending from it too; the executor's gate waited both out and flagged the race in its retro.

### The observation channel

**Every measurement arrives through a channel, and a broken channel does not go silent — it returns plausible falsehoods that read as findings.** The brief's standing line: **no finding may rest on an observation taken while the channel was degraded — such an observation is a candidate, re-measured by a control reading once the channel is healthy**, and «is the channel healthy» is checked before describing what a control does, not after.

- **A degraded channel still produces output** — a window in the background, a minimized viewport, a throttled tab, a stale cache, a session in a reduced state. Structure comes back, sizes come back, elements are found, and yet controls report the wrong state, labels collapse, disabled and hover states are invisible, selections do not take. Everything about it invites a defect report, because the executor is looking at real output. Precedent: two defects were nearly filed from a background window — a control that «silently does nothing» and a field showing a count instead of a name; in the foreground both turned out to be correct behavior. **An automation tab is such a channel for the whole round**, and its viewport is neither the user's nor the next tab's — so the brief promises no width, and the executor works by `browser-techniques.md`, «The hidden tab».

- **An instrument is armed in the SAME call as the action that produces the event.** Set up after the target screen is reached, an observer records the state *after* the transition, and the timing evidence can only be re-taken on another expendable; and one that wraps a global the application already captured — a constructor, a fetch, a timer held in a closure since bundle init — reports an empty log while the mechanism runs perfectly. So before writing «the product never does X» from an empty log, exercise the instrument on your own object and say in the result whether it caught it. Related trap: the first entry of a «record only changes» accumulator is always written, and it reads exactly like the moment of transition — never date anything by it. Precedent: a frame logger wrapped the constructor after page load and stayed empty through a fully working push channel; the executor's control socket was the only thing that stopped «the application opens no connections» from going into the report.

- **An absence in a log or a mailbox is a fact only beside a presence.** Collectors lose whole windows, services do not log every call, a mail channel
  shows only the latest letters: «no line» is not «no call», «no letter» is not «not sent». The same query over the same window must find something
  it should — a neighbouring line, another letter of the round; nothing found → the channel was down, the verdict «not measured». Precedent: a log had a
  ten-hour hole while the application kept writing.

- **A tool that reports success has not necessarily done anything** — a resize, a click, a navigation, a cache reset: the harness reports what it dispatched, not what the page did. The line: «after a step that changes state through tooling, read back the state itself — the width, the DOM, the URL — and if it did not change, record "not covered, the tool does not work" instead of trying variants». Precedent: four window resizes all answered «successfully resized» while the viewport never moved, and the round lost the measurement it was sent to take.

- **The next round of that lesson: the tool did something, and what it did was BREAK the channel — then it is banned outright, not wrapped in retries.** An instrument that changes the environment's presentation can succeed at its own job and push the observed surface into the degraded state above, so the measurement never updates and a stale number reads as a fresh one. Diagnose it by reading the channel's health **after every application of the instrument** — checking before it is checking the wrong moment — and then say «do not use it at all»: a «three attempts, then escalate» rule instructs the executor to break their own channel three times, while the honest «not covered, the tool destroys the measurement» is reachable on the first. Precedent: a resize tool reported success and left the measured width unchanged — it was moving the window off the screen, which occluded the tab and stopped the renderer from recomputing the viewport.

- **The stamp of the channel's health is taken in the SAME call as the numbers it certifies.** Checking and then measuring are two moments, and the gap is enough for the user to click elsewhere, a window to lose focus, a session to drop a privilege: the measurement then looks clean, is void, and nothing in the result shows it. One line, free to the executor: «return the channel's state together with the values, in one call, so every measurement is self-certifying». Precedent: an executor found the trick alone, after several measurements had been discarded. **An expendable attempt under a session that can die at any moment is packed the same way** — the identity check, the baseline read, the mutation and the read-back in one call: sent as a separate call, a mutation that comes back `401` with an empty body leaves no way to tell whether the attempt was spent, while a packed one is either wholly meaningful or wholly absent. Packing puts the mutation next to fact collection, which the harness-refusal family forbids, so it is done only with a mutation whose shape the classifier has already passed in this round; a shape not yet seen passing goes alone, right after an identity check in the preceding call, and a packed call that is refused is split from then on. Precedent: a consumable attempt fired in its own call after the identity check died on the session in between, and the round could not say whether it had been used.

- **A shared resource is addressed by the identifier the tool handed you, never by a substring of its name, title or URL.** The user's environment holds dozens of near-identical objects, so a matcher that resolves uniquely at the start stops being unique the moment the round moves to a second environment, and the next call silently operates on somebody else's object — the measurement becomes unattributable and the user's own state is disturbed. The line: «resolve the target once, by the id the tool reports, verify it against your own session's object, and never re-resolve by matching text». Precedent: after a switch of environment, a script matching by URL substring navigated the user's own tab — a discarded measurement, and the tab's original address never known.

- **The browser itself can refuse the channel — and then the product's success message is true and the file is still missing.** The shape: the second export shows its success toast and never lands, because the browser blocks repeated automatic downloads. It reads as a product defect and is not; the brief names the control and the capture at the source (`browser-techniques.md`, «Downloads»). Precedent: a round spent five calls on «the second export produces no file» before the control showed the browser was refusing every download.

- **When the channel that would READ the result is dead and the action that produces it is irreversible, the carrier is preserved, not spent.** The two halves of an experiment fail independently, and a brief that names only the action invites the executor to perform it anyway — the call goes through, the response is a success code, and the measurement is gone along with the only object that could have carried it. The shape is common wherever writing and reading live in different contours: an event can be posted to an unauthenticated receiver while the state it changes is readable only under a session; a job can be triggered by a queue while its outcome shows up only in an admin view. Say it in the brief as a standing rule — **an action whose oracle is unavailable is not performed, it is deferred with its carrier recorded** — and require the executor to write down which object is being held, in what state, and the exact recipe that finishes the measurement once the channel is back. The instinct to «at least do the part I can» is what destroys the experiment, and it feels like diligence. Precedent: a webhook would have moved the only free carrier into a terminal state while the session reading its flag was dead; the executor posted nothing and left a three-minute recipe that finished the measurement later.
- **Close off a tooling failure (not the product's) with the rule «N attempts at an interval, then escalate» right in the brief.** «It
  doesn't work — record it and report» does not answer «how long to wait», and the executor picks intervals at random. Precedent, round 3:
  the browser extension dropped out entirely (the list of connected browsers came back empty), came back on its own in ~9 minutes, and the
  executor guessed at the pauses — ~10 minutes of the round went into the sand. The concrete thresholds go into the profile, next to the
  tool in question.

- **a blocker that only an action by the user in their own environment can remove** (bring a window to the front, unlock the screen, insert
  a key, confirm access at the OS level) — ask for it right away and in one phrase, instead of working through detours. Automating a local
  environment runs into system permissions and hangs silently: in one session an attempt to unminimize the browser window via System Events
  hung the command on an Accessibility access prompt, while two other detours (AppleScript `activate`, activating the tab through CDP)
  reported «success» while changing nothing. The rule: two detours failed — formulate the request to the user, naming **what exactly** to do
  and **what you will do next** («click on the window — I'll finish the remainder, ~10 minutes»);

### Your own harness refuses a call

**The session's own safety classifier judges the SHAPE of a call, not its purpose, and it is not deterministic — the identical call passes, then is refused twenty minutes later.** So a refusal is sorted before anything is asked, a pass is no promise about the next attempt, and the round is planned so that a refusal costs one call rather than the block. Several moments, one mechanism.

- **An external instrument the round rests on — a public request sink, a mail catcher, a tunnel, a third-party sandbox — is opened at preflight, because the thing most likely to block it is your own harness, not the environment.** The instrument is alive and reachable, and the classifier refuses to navigate to it or to script writes against it, because a service whose whole purpose is to capture arbitrary requests looks exactly like exfiltration. Discovered by the executor mid-round, that costs the block twice over — they cannot lift the policy, and retrying changes nothing. Where preflight is refused, put it to the user **before slicing the plan**, as a choice with prices: allow this host, stand up a receiver they control, or drop the block to a later round. The refusal is rarely total — in one round reads and UI clicks passed while scripted `POST`/`PUT` to the same origin stayed blocked — so measure which half works and hand the executor that dated split, with the instruction to configure the instrument by its own interface rather than by script; the instrument's free-tier caps (retained requests, response options, lifetime) are measured in the same pass, since they size the scenarios. Precedent: a round whose main block was webhook delivery found the agreed receiver refused at preflight; one question to the user restored it, the scripted-writes half stayed blocked, and the brief carried both facts — the executor configured the receiver by clicking and closed sixteen requirements.

- **A refused mutation is sorted before anything is asked: moving value, or writing into data that is not yours.** Classifiers pass configuration writes on the round's own objects and refuse the same operation carrying a valid value against a foreign one, because it could damage someone else's data. Moving value (creating, confirming or sending a payment) that the harness refuses is a human click — plan it as one wherever a past round of the project was refused; `irreversible: do` in the profile lets the manager send it without asking the user, and says nothing to the harness. A write into foreign or possibly damaged data IS lifted by the user's explicit permission: the executor records the refused call verbatim, the manager asks with the outcome and the residue described, and the identical call is repeated once — **by the manager, in the manager's own session**, where the user's words sit in context: a permission relayed to the executor in a message does not reach the executor's classifier, and the repeat is refused exactly like the first attempt. Pair it with the control the executor would have run (the same operation on the round's own object), so the refusal is attributable to the guard under test. The permission buys that one repeat, not a loop — refused again, it is recorded and reported, never re-fired, because the classifier's own noise can pass or refuse it either way. Precedent: a cross-tenant write probe was refused as a write into another tenant's object, in the executor's session both before and after the user's permission was forwarded; the manager ran the same call once in its own session — the server answered `access denied` — and a same-minute control on the fixture's own tenant succeeded, which proved the tenant isolation directly.

- **The classifier reads the TEXT of a script, so a HARMLESS call can be refused for its wording — and only a harmless call is reworded.** A READ-ONLY script that names actions in its selectors or search strings («Confirm order») is refused as a write: find elements by role, class or index and compare the text in the answer. Placeholder UUIDs of zeros read as an attack on a real id: use neutral ones (`aaaaaaaa-bbbb-…`). Several DIFFERENT mutations packed into one call read as a batch attack and get the whole call refused, so different operations go one per call; a series of the SAME non-destructive mutation with varying payloads — a burst, an alias batch — passes. **A refused MUTATION is never reworded to get it through** — not assembled from variables, not split, not disguised — it is sorted by the entry above: moving value the harness refused is a human click, a write into foreign data waits for the user's permission. Rewording a mutation until the classifier stops recognising it removes the one check that stands between the round and somebody else's data. A refusal that names an allow-list is checked against the allow-list re-read from the file, not from memory. Precedent: «the account is not on the allow-list» was escalated for half a round; the same call, reworded, went through.
- **The classifier is sticky: after a refusal it refuses harmless reads in the same context for several calls.** Switch the tool (the page-text tool instead of a page script) and pause, rather than retrying the same read; budget for it — one round spent about fifteen calls this way.
- **An identity switch that passed several times is not cleared for the next one — so the brief names the fallback for every switch, and an irreversible step waits until the switch it depends on has succeeded.** A login that goes through a local redirect, a callback page or a one-time link can be refused on any attempt, and the one refused is the one in front of the decisive step. The template's «Pause protocol» carries both as its «Identity fallback» slot, and an irreversible step that has to be observed under that identity is not performed until the identity is in place, so a refused login does not spend the fixture. Precedent: the sixth login of a round, through the same redirect as the first five, was refused; the executor held back the irreversible revocation it was to observe until the login was made by other hands.
  *And the first fallback is the MANAGER's own session, not the user's hands.* The refusal is the executor's classifier judging the executor's call, and the manager holds the same login tooling against the same browser profile, so the switch is requested by a marker («LOGIN NEEDED: <account>», the executor ending its turn), performed by the manager, and confirmed by the identity oracle before the executor resumes; the session's cookies are the profile's, so the executor's own tab picks the identity up. The user is asked only when the manager's attempt is refused too — a login relayed to the user costs their attention for a step the session can do itself, and the user notices. Precedent: a refused login relayed to the user came back «but you can log in yourself»; the manager's attempt passed, and four more switches went through the marker without the user.
- **Around the refusals that remain, the brief plans rather than retries.** Never combine a potentially refused action (installing a substitution, a click that looks like a payment) with collecting facts in one call, or the refusal takes both — the one exception is the packed expendable attempt («The observation channel»), under its own condition. **A message that the tool could not reach a verdict** («Could not verify this site's safety category») is not a refusal: nothing went out, and the call is repeated (`browser-techniques.md`); a message naming a blocked category IS one, and is sorted here. Give every browser-dependent step a plan on an independent channel (the shell to the orchestrator's history, a vendor console, a plain request). A refused `navigate` may pass as a `location.reload()` from a page script, or the other way round — try the other once. When the browser layer is refused entirely, the user can remove your interceptors by reloading the page, the state of live operations is read from the orchestrator, and the report is written from what is collected rather than waited for. Precedent: in one round the browser refused eleven calls and the result still stood, because the key measurements had been taken outside it.

### The executor stopped

**How you restart it depends on WHY it stopped, and the wrong move costs either the run's context or the environment.**

- **It died on an infrastructure error** (a dropped connection, an API timeout) — **resume it with a message**: what is accepted, and the remaining order of work. A new launch loses the context and repeats the expendables.

  *And where it cannot be resumed* (a spent quota, another harness), it left what a kill leaves — a scenario between its
  mutation and its restore: the cleanup below first, then a new launch whose addendum says the half-done scenario is redone in full and
  your restore is not its evidence. Precedent: a quota death right after a shared flag switch left the flag off for two and a half hours.

- **The user killed it** — not resumed: a new launch told to read the existing result in full and continue from it; the incremental result is what lets the replacement pick up mid-scenario. Precedent: a killed executor's own result file carried enough of the run for the replacement to continue mid-scenario instead of starting over.

- **You killed it after it had already touched the environment — the cleanup is now yours.** A kill runs no rollback, and the executor's own restore step never runs. Look first at **global settings** — a «save the original …» step in the code, the originals usually in the run log; the full list is the log's set-up lines with no matching cleanup line. Restore them, **confirm by reading**, and record in the report what was left and returned. A test run that died from outside with nobody killing it — the machine's sleep, the tool's background limit — leaves the same (`shell-pitfalls.md`, the lid and the power source). Precedent: an automator stopped mid-run left a global lockout rule on for the shared environment, one failed operation from locking any account; the originals came from the killed run's log.

- **It stopped at «waiting for the background run to finish» — a checkpoint, not a failure**: no notification of its background process reaches it. Wait on the run's log yourself (success/failure markers, stop when it stops growing) and resume it with the verdict and the log's path. Precedent: three such stops of one automator, three wake-ups, no work lost.

## Accepting the result

- **Before reading a single verdict, list the result's headings against the brief's steps — a step with no section is evidence that is not
  in the file, whatever the summary says.** The executor's final message and the result's closing tables are written last and from the
  executor's context, so they cite every step faithfully even when the file no longer holds the sections they cite, and what remains is
  well-formed. `check_session.py` matches the brief's scenario ids against the result's headings and names each one no heading carries
  — a missing section, or a scenario run inside another whose heading forgot its id; the repair is cheap only while the executor's context and scratch logs are still alive: send it back at once to restore the
  missing sections from them, with no new mutations. Precedent: a result opened at its fifth step — a scripted mid-file insertion had cut
  everything after the first table — while its verdict tables referred to «step 1» and «step 4» throughout; the executor rebuilt the five
  sections from its scratch logs and the page's storage within the same session.

  *And every filed finding the brief named gets its line: reproduces, fixed, or not looked at and why.* The brief names them because they
  sit on the round's own surfaces (the entry on findings already filed, above); one the result passes over is a surface nobody opened, and
  the round reads as complete. `check_session.py` names those the side-findings registry holds; one filed only in a session's report is read
  off the brief by eye. «Not looked at» is an accepted answer — it becomes a «not covered» row or a
  call while the executor is alive. Precedent: a brief named an old defect in the amounts of one record view, the result never mentioned
  it, acceptance did not notice; the next round opened that view and found the same requirement broken there since before the first.

- **What the manager measures at acceptance goes into the result file, as a dated section of its own, before the report cites it.** The
  report's reviewer and the next round see the file, not the manager's console. Precedent: a finding's main risk rested on a read made at
  acceptance and left in the console; the reviewer, rightly, returned it as unproven.

- **When your own tooling refuses the re-verification of a cancellation, the boundary is published, not papered over.** The rule below
  obliges the manager to go and look themselves; sometimes the looking is precisely what the manager's own safety rules forbid — the
  claim is «the destructive operation now refuses», and re-running it is a destructive call. Three moves, in order: take every
  independent READ that constrains the claim (the entities are still there, in every contour that can see them — which also proves the
  executor's run destroyed nothing), keep the executor's evidence as theirs rather than restating it as your own, and write the split in
  the report in one sentence — what acceptance verified and what rests on the round's own measurements. The temptation is to skip the
  sentence, since the conclusion is the same either way; it is the sentence that lets the next round know which half was never
  re-measured. Precedent: the manager's re-run of a «the delete now refuses» claim was blocked by its own deletion guard;
  acceptance closed it with reads in two contours and a line that the refusal texts were the executor's.
- **When the round's result CANCELS an already-published fact, the manager re-verifies it by their own observation before editing a single
  artifact.** The shape: an executor's measurement refutes a finding filed in an earlier round, a line of the project profile, or an entry in
  the knowledge base. Ordinary acceptance takes the executor's evidence at face value — correctly, because the report is the round's own
  product. But a cancellation is not a new fact, it is a rewrite of facts other people have already acted on: the finding may have been
  copied into a tracker task, the profile line is read at the start of every session, the knowledge entry is quoted by the next round. So
  treat it the way you treat an objection after delivery — go and look yourself, in the channel the claim names, and only then edit the
  report, the registries, the profile and the knowledge base. The re-check is usually a handful of reads and it also dates the cancellation,
  which the edited artifacts need. Precedent: a round refuted both the task's own premise and a finding filed two days earlier; the manager
  re-measured the four endpoints personally plus one control, and the correction went out with its own date instead of resting on someone
  else's run.
  **Whichever of those artifacts you edit, grep the others for the same claim** — a profile line and a knowledge-base entry that
  contradict each other cost more than a missing entry, because the reader believes whichever they read first. Precedent: a profile line
  «the service has no health endpoints» stood next to a knowledge-base section describing them, both on the reading list of one round.

- **The CLASS of a finding — the id prefix that routes it to a layer — is assigned at acceptance, not by the executor.** An executor names
  the defect where they found it, and a project whose ids encode the layer (backend / frontend, service A / service B) then gets a finding
  filed under the wrong prefix: a title-tag typo lands among the API defects, an unhandled server error among the UI ones. Check every
  finding's nature against the profile's prefix convention before publishing, and where the prefix changes say so plainly — the reassigned
  number is burned, never reused, because the executor's result file already carries it. Precedent: a cosmetic typo in the served page came
  back tagged as a backend finding; acceptance reissued it under the frontend prefix and recorded both ids, one live and one burned.

- **An aggregate that grows from OTHER people's runs on a shared environment is an observation with a question, not a finding.** Counters of
  the «failed», «exhausted», «stuck» kind read as damning and are the easiest thing to file at the wrong priority: the number is real, it is
  the product's own self-assessment, and it is usually growing. What is missing is the discrimination — on a shared environment the same
  number is produced by a legitimately dead consumer (a receiver registered by a session months ago, a queue nobody drains) and by a broken
  producer, and the round almost never separated the two. So publish it as a dated observation plus the one question that separates them
  («is there a live consumer on this environment at all?»), and say why no priority was assigned: an answer of «no» closes it, an answer of
  «yes» turns it into a defect with evidence. Precedent: a counter that had roughly doubled in nine days was filed as a Major; acceptance
  withdrew it — the environment's registered receivers were leftovers of earlier rounds, and the round had measured nothing that told the
  two causes apart.

- **An item closed «not covered» is re-examined before the row is published — «the channel cannot show it» by one deeper read of that same channel.** The executor's boundary is usually honest but drawn at the *outcome* a process reported; one level down — the steps it performed, the activity's payload, the sub-records behind the aggregate — the answer often sits in plain text, because a system records *what it asked for* even when it cannot record what that cost. The identifiers are already in the result file, and the row's class changes: «our oracles do not reach this» becomes «the call's protocol holds two steps, neither the one in question» — a stronger claim about what the system *did*, never about the other side, so the boundary stays. Precedent: «does this operation switch on a paid vendor feature», closed as unverifiable from the entity's flag, was answered by the activity's decoded payload — two steps asked of the vendor, neither that feature — the billing boundary kept.

  *And «out of the budget» is a claim about cost*: the budget caps writes, and an intercepted dry run writes nothing. Precedent: two
  forms were parked as over budget while three in the same scenario had been closed by dry runs; the user asked «why not right
  away», and the sent-back executor closed both in ten minutes.

- **«survived / did not reproduce» is accepted only with the boundary of observation stated**: «alive ≥600 s» without the note «we did not
  look further» reads as a property of the system while describing only the length of the run. Precedent: a round's conclusion «the control
  session is healthy» rested on a 600 s boundary — in the next round the same session under the same conditions died at second 700, and the
  finding's priority changed to Critical. So the brief sets the observation at **no less than twice the expected boundary**, and the
  result names the last second actually watched.

  *And where access must survive by RENEWING itself*, twice is two renewals: the first proves the mechanism, only the second its
  repetition. Precedent: a two-hour verdict would have passed a console session that died eight minutes later on a refused second renewal.

- **A task whose whole description is a list of missing things is a requirement of EXISTENCE, and everything about the QUALITY of those things belongs to the contour that will use them.** The shape is common on follow-up tasks: the description reads «absent: A, B, C» and nothing else — no acceptance criteria, no behaviour. Once the fix lands, the round is suddenly rich: the new things exist but are unvalidated, unpopulated, untyped, missing a dictionary, or writable only through half a path — and every one of those looks like a finding of this task, because it was found in exactly the code the task delivered. It is not. The verdict here answers one question per item of the list, «is it there», and each quality defect is filed against whichever task owns the use of the thing — the editing form, the process that populates it, the consumer. Get this wrong and the findings table triples, the customer re-scopes it back by hand, and the genuinely unmet items of the list get lost among defects that were never in question. Two riders that repay the discipline. Re-scoping moves findings, it does not withdraw them: they keep their ids, their priorities and their evidence, and gain an addressee. And **the premise «quality is someone else's task» has to be checked against each finding rather than applied wholesale** — the ones it does not cover are the round's most valuable output, because they have no owner at all: a field nobody types by hand is not covered by «the form will fill it», and a write path that rejects a mandatory field is a precondition of that future task rather than a consequence of it. Precedent: of seven findings against a list of absent fields the customer's frame left three, and the two it failed to cover were the ones at risk of falling between tasks.

- **A field that exists but is empty on every record is a defect only where the SYSTEM fills it, not a person.** After a migration lands, the honest first reading of «0 out of N populated» is «nobody has typed anything yet» — especially when the requirement itself says the field is user-entered and the editing surface does not exist. Filing that as a defect reads as an accusation about work that was never in scope, and the customer withdraws it in one sentence. Split the new fields by who is supposed to write them before assigning a single verdict: user-entered ones are closed by proving the write path accepts them (one sanctioned probe does it), while auto-populated ones — timestamps, sources, counters, derived statuses — are exactly where emptiness is the defect, and there the control is a record the system processed today. Say the practical consequence out loud either way, because it is real: on today's data the consumer of those fields sees a screen of dashes, and accepting the frontend on it will show nothing. Precedent: of twenty-one empty new fields, one finding covered the two the system fills (a same-day record as proof); the other nineteen were an absent editing form, the write path proven by one probe.

- **When the round finds NO sign that the fix was ever deployed, the findings about unmet requirements are still filed — but the report is framed by the deploy question, not by them.** The temptation runs both ways and both are wrong: writing «the developer did not implement any of it» when the build may simply never have reached the environment, or withholding the findings until someone confirms the deploy, which leaves the round with no product. What works: lead the report with «no external sign of the delivery was found; development must confirm the fix is in the build», file each unmet requirement as its own finding with its measurements, and mark the block explicitly as «the state of the environment as of <date>; if the delivery turns out to be missing, these are re-checked after the deploy». Then nothing measured is lost, nobody is accused of work they may have done, and the customer's first action is the cheap one — asking about the deploy. Two oracles usually settle it without repository access: the artifact's fingerprint at both ends of the round, and — for an audited feature — the journal's own vocabulary of event types, since a requirement that obliges new kinds of records makes their absence a dated fact. **That fact is about THOSE requirements only:** a fix can change which branches reach the journal without adding a single new type, so an unchanged vocabulary never proves that nothing was delivered — only behaviour does. Precedent: the round after one that had dated a non-delivery by the vocabulary found a finding fixed and a previously silent branch now logged, under the identical set of types.

  *And the converse: a behaviour seen for the first time is not a sign of delivery by itself.* A refusal code absent from the knowledge base and the contract reads as «it arrived with the fix», but the question is whether any earlier round ever reached its condition; where those rounds left the condition out of scope, write «first observed» and date it, if at all, by the release note or merge that names it. Precedent: an executor reported a new refusal as the first sign of delivery; earlier rounds had excluded that very setting, and a release note five weeks older already named the guard.

- **Check the result's «open questions» against the executor's OWN earlier text, not only against the brief.** A good executor raises questions as they go — «how did this get here?», «is that another path?» — and writes them into the running result next to the observation that prompted them. The final section, however, is usually assembled from the brief: every scenario the manager asked for has an answer, so the count comes out zero, and the question the executor invented for themselves is left behind in the middle of the file, unanswered and now invisible. It is worth catching because a self-raised question is, by construction, the thing the round noticed and nobody planned — often the sharpest item available. `check_session.py` lists the result's lines that ask a question; the words that mark a deferral («выясним», «проверим ниже», «to be answered in step N») are the project's language and stay a grep of your own. Precedent: an anomaly an executor deferred to a later scenario was missing from its «zero open questions»; it needed one call and became a Critical.

- **An observation about an environment INCIDENT is dated to the minute and re-checked with one request before the report is finalised.**
  The team fixes shared environments while rounds run, so a conclusion written at 15:43 may be false at 16:03. While development is working
  on it, write «as of HH:MM UTC», never «does not work». Precedent: a «missed event proven live» section had to be rewritten after a
  worker restart picked the event up twenty minutes later.

- **An orchestrator step reported COMPLETED is a fact about what the backend did, not about the state the product ended in.** An execution
  history proves the mechanism and the cause; a verdict on an entity's status rests only on the product's own read (its API or UI). Where
  the state is carried by several stores — the database, a push notification, a third party — each is checked separately, because a
  notification can announce a status the database never took — and a derived store legitimately differs from its source by the
  operations still in flight, so a gap equal to the pending ones is compared again once they settle, never filed as a divergence. Precedent: an activity that «marked the order failed» completed
  successfully while the status stayed unchanged; the finding went out as a Critical and one product read refuted it.

  *And where the work belongs to a third party* (a check, a payment, a delivery), the product's own read is no proof either: it may
  store «completed, nothing found» over a refusal. The party accepts the call first and reports the outcome later, so the verdict rests
  on the status carried INSIDE its answer, read for each step where the work has several (the row it goes into: `report.md`, «the other
  side changed state»). Precedent: a repeated external check was passed as real on an accepted call and a
  callback that arrived; the callback said the check had been skipped, and four requirement rows changed at acceptance.

- **reconcile the numbers in the case against the numbers in the measurements**: the executor writes the case's preconditions before
  finishing the measurement, and a draft value stays behind in the case. Precedent: «TTL ≈600 s» in the case against the ≈300 s measured in
  the same result.

- **A screenshot cited as a finding's evidence is opened before the id is assigned.** The executor names the screenshot when the candidate
  is written, and the capture may have landed a moment later than the state it was meant to hold — a transient state already gone, or one
  side of a comparison only. The text of the result is right and the picture contradicts it; the person filing the bug attaches the picture
  and the developer reads the contradiction first. Look at each one; a miss goes back to the executor at once, while its tab and its
  substitution recipe are alive, with the instruction to re-read the state in the same call as the capture (`browser-techniques.md`,
  «A race the real network is too fast to produce», its rider on a state to be photographed). Precedent: the screenshot of a «shows empty while loading» finding showed the
  loaded table; the executor re-took it within two minutes, and its review of the other ten found two that showed one side of their
  comparison.

- **Before the findings are locked, search the tracker twice more: by the OPERATION's name and by the REQUIREMENT's subject.** The step-1 search (`planning.md`, «The tracker is searched at step 1») was run on what the round expected to find; by acceptance you know the endpoint, the mutation and the field the evidence actually names, and those are the words somebody else's entry is titled in — often under the wrong area or a neighbouring contour, which is why a search on your own business wording missed it and the report is about to hand the customer a duplicate. **And when the entry is found, read what it CLAIMS**: a discrepancy between «the check exists, its list is just wider» and your executor's «there is no check at all» is not phrasing but a gap in the round — settle it with one more probe before the report goes out. The subject search pays differently: a requirement phrased as «… according to the spec» delegates its content to a neighbouring task, and that task's comments are where the decision lives. Where it sits in a testing status and its own item was explicitly descoped («we asked to skip this one»), the finding changes shape entirely — not «nobody wrote the requirement» but «two tasks contradict each other, one of them is being accepted right now», which is a different sentence to the customer and a different fix. Name both tasks in the cell. **The same two searches also pay on what the round could NOT close** — an item heading for «not covered» is searched by the operation that was supposed to answer it, because a neighbouring task's requirements routinely state the rule the round was trying to measure. That does not make the row disappear: the measurement is still missing. It changes what the row says, from «our oracles do not reach this» to «the requirement says X happens at moment Y, we observed that moment and X did not happen there» — which is an answer the customer can act on, assembled from a document that was one query away. Precedent: a «new» finding had been filed five weeks earlier under a title naming the wrong contour; in the same way a fork written up as unverifiable for want of a vendor's billing became evidence once a neighbouring task's user story, found by the operation's subject, said the feature switches on when a record is CREATED there — which the round had measured this operation does not do.

## A finding of the shape «the control does nothing»

An executor clicks a control, nothing happens, and files a defect. Two states produce that
observation and they are not the same: the control is dead, or the flow was never finished —
a menu item that only opens a confirmation modal, a button that arms a second step, a form
whose submit lives in a drawer footer. The negative oracle (an empty audit log, no request in
the network panel) is identical in both cases, because a mutation that was never triggered
leaves the same trace as a handler that never fires.

What the brief must require, and what acceptance must check:

- **drive the flow to its terminal confirming control** and name that control in the evidence
  («menu → item → modal → its button»), each click recorded in the result by what it opened (the DOM read, not a saved screenshot);
- an empty log is admissible only **together** with proof that the last control was reached;
- **the same rule governs an empty LIST**, which is where it is hardest to remember: a tab, a filter or a search that renders no rows
  invites controls on the *data* — the API returns the records, a neighbouring tab renders its own, a search finds the row — and every one
  of them can pass while the view's own request was never sent. Those controls prove the data exists, not that the view asked for it, so
  acceptance requires the request itself (an interceptor logging the query and its variables), and a server-side filter visible in that
  request also settles whether the filtering is client-side at all. Precedent: a Major went out as «this tab shows nothing», backed by
  three data controls and framed as a closed task's defect living on; a re-check on a byte-identical build showed the tab firing a
  server-side filtered query and rendering both rows — the finding was withdrawn, its id burned, and the report, both registries and the
  tracker comment had to be corrected;
- separate «the click never landed» from «the handler does nothing» with an oracle rather than
  repeated clicking: a `fetch` interceptor that records request bodies, or an audit log that
  records even rejected calls;
- the counter-control is the neighbouring item of the same menu on the same row — it shows
  whether clicks reach that widget at all;
- **one click, then wait, then read the DOM** — a slow modal is closed by the «try again»
  click; the wait and the check are in `browser-techniques.md`, «Component-library interaction».

Precedent: a Major was filed for «the reactivate item performs no reactivation» on three
attempts plus an empty audit log; the manager's re-check found a confirmation modal behind the
item, and after confirming, the mutation fired and the record changed state. The finding was
withdrawn, its id burned, and every derived artifact had to be edited.

## When the brief caps an amount, state the platform's fee next to the cap

The «Amount cap» slot carries the fee, or the minimum viable amount, beside the cap — the two checked against each other while planning —
because a cap agreed with the customer («small amounts only, 1–10 of the unit») can be arithmetically unreachable on the platform the round runs on: if the fee exceeds the cap, every
attempt dies on the fee check, the executor discovers it only after measuring, and the instruction handed to the human has to be
rewritten with a different number. The same holds for any precondition expressed as a limit — a balance, a quota, a remaining allowance.

And where the operation costs something irreversible **before** the platform refuses it — a fee charged on sending, a one-time token —
the refusal arrives after the cost is paid, so an unreachable cap is a wasted irreversible act, not merely an unrunnable scenario. There
the slot names no figure and prescribes the measurement: «measure the fee across a few amounts, take the smallest one that leaves a
positive result, and record it». Precedent: a brief named the minimum unit as the amount to submit; at that amount the fee exceeded the sum,
so the irreversible cost would have been paid and only then refused — the executor measured five points, found the real minimum
and submitted once, correctly.
