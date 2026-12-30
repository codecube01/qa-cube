# Running the check: the executor's catalogue

Read by the manual tester (`qa-manual`) before the first request to the environment, and by the automator (`qa-automator`) before the
first assertion — both from the brief's reading list. Each entry is a situation a run lands in and the move that keeps it from costing a
false finding, a burned expendable or a lost measurement; the precedent that closes an entry is what paid for the rule. **The «Contents»
below is read whole, and it is the rules** — one line per entry, the trigger and what you do; an entry's body is opened for its mechanism
and its precedent only when its line fired — that entry alone, by `grep -n` for its first words and a `Read` of ~25 lines from there,
never the file without a `limit`.

## Contents

**Every line below is the rule: a trigger, then what you do about it.**

**Probing and measuring**

- a VALID mutation refused unexpectedly → a per-field matrix in one pass (a paced probe per field, on the round's own entity, in the brief's budget, after the snapshot), not hypotheses one at a time
- an operation the server refused, and the theory is «maybe it was stale / cached» → before repeating it, find out where the validating side reads its data; a source that does not change between attempts cannot answer differently, and the retry only spends the expendable
- single-use artifacts (an invite link, a one-time token, the only application in the queue) → consumed by any touch, a trial one included: work out the semantics on an expendable instance, measure on a clean one, one touch per control point; a channel that returns «the latest per key» → compare its timestamp with the clock, save each artifact under its instance's name, prove a batch distinct (`sort -u`) before measuring
- an unknown time boundary (a TTL, a window, a deadline) → bisection from below (1 → 2 → 5 → 10 min), never long probes; many points of one TTL → a batch of untouched instances touched by a background scheduler keyed to absolute epoch times
- a reference value you compute yourself (a hash, a signature, an aggregate) → self-check the primitives on a known vector, print the field-by-field decomposition of the input, and only then compare · a client-built ARTIFACT you replicate → rebuild a reference instance byte for byte first
- text the user sees → quoted as RENDERED (the screenshot; `textContent` only where the screen clips nothing, `browser-techniques.md`), never with the template's markup; emphasis in your own notation; markup that reaches the screen is said in words, it is itself a defect · an error text carrying a library version → grep the served bundles for the constant: a version the build lacks dates the text to another build's client or the server

**When an outcome looks like a defect**

- an unexpected transition or refusal → not a finding until a control experiment on a deliberately clean object has been run; the same result means normal behaviour · it contradicts a rule an earlier round recorded → the control is that record's original inputs, before «stale» is written
- a conclusion from one passive observation → driven to the action that would refute it before it is written · a read both hypotheses predict (a counter 0 → 0 under «ignored» and «resets») → no evidence: repeat from a state where they part (counter ≥ 1) · a screen that ANNOUNCES an effect (a list of what will be overwritten) → its text is a promise: commit once on your own entity within the brief's permissions, then read the target and the journal; not permitted → «announced, not measured», flagged for the manager
- «the system rejects a valid input» → diff your input against a recent SUCCESSFUL call of the same type, element by element, before writing it: a refused home-made request is usually not the one the product sends

**The round's limits**

- the scenario's result is visible only to the user (a chat message, an email, a screen) → side experiments that produce the same kind of observable event are deferred to the end of the observation loop, not cancelled, not squeezed in; a dropped control is named in the result as what stays an observation
- your own precondition cannot be built (another defect blocks the path) and the requirement is a guard («the action is unavailable while …») → check it on someone else's entity in that state, only if the action going THROUGH is harmless and undoable without its owner; its field values read before and after show it untouched
- the brief's prescribed body does not fit the operation as the schema shows it (the operation is not what the brief took it for) → do not design a «safer» body yourself on a write your role is admitted to: leave that probe, record what the schema says, flag it for the manager, go on with the rest · a series widened beyond the brief → added rows checked against its bans; a foreign id as a value writes to it
- the brief sets a gate before each write (no live run, the same build) → the gate is a call of its own whose output you read before the write goes out, never a printed check beside an unconditional write in one call; in a series the gate is code inside the write helper that stops the series on any deviation · a scripted chain that FOLLOWS a create → the create's own verdict, read from its BODY (a refusal may come as a success code with a failure flag; a success classed by the id it returns), is the chain's first gate; else the create goes as its own call
- your run resumes after a gap (a limit, a crash) while your operation may still be running → no action before the object itself (its state, its last-modified) and then the system's own history say what finished, when and how, and whether anyone else acted in the gap; the gap's interval goes into the result and what ended inside it is marked «observed after the fact»; then the brief's retry rules apply unchanged; a background logger's ceiling is the expected end plus an hour · a state held through a window → that logger witnesses it, «the whole window» only for the span its log covers
- a blocked step whose unblock is an external transition the round cannot cause → poll live and act at the transition; hours away → close the round with the state and that moment named for the manager's scheduled resumption, an observer journal as witness

## Probing and measuring

**A VALID mutation refused unexpectedly → a per-field matrix in one pass, not hypotheses one at a time.** One paced probe per field sorts them into «written» / «silent no-op» / «always refused» in a single round; guessing burns a call per guess. Every probe is a write that may land: the matrix goes only on the round's own entity, within the brief's mutation budget, after the snapshot of every scalar field.

**Before REPEATING an operation the server refused on the theory «maybe it was stale / cached», find out where the validating side reads
its data.** If that source does not change between attempts, the retry cannot give a different answer and only spends the expendable it
consumes — often a user's approval or click. One read of the contract is cheaper than the second attempt. Precedent: a removal refused with «X is not a member» was retried and burned a second user approval;
the member list lived only on the backend.

**Single-use artifacts (an invite link, a one-time token, the only application in the queue) are consumed by any touch, including a trial one.** Semantics on an expendable instance, measurement on a clean one, one touch per control point; «is it still alive?» is already a consumption. A channel returning «the latest per key» can hand a stale or a neighbour's artifact silently: compare its timestamp with the clock, save each under its instance's name when fetched, prove a batch distinct (`sort -u`) before measuring — mixed instances void a series.

**Measure an unknown time boundary (TTL, window, deadline) by bisection from below, not with «long» probes**: 1 → 2 → 5 → 10 min onward; a brief's estimate can be off tenfold. Many points of one TTL: issue N untouched instances in a row and touch them from a background scheduler keyed to absolute epoch times, not offsets from its own start — one timer covers every point to the second.

**A reference value you compute yourself — a hash, a signature, an aggregate: self-check the primitives on a known vector, print the field-by-field decomposition of the input, and only then compare.** A «does not match» passed before the decomposition more often points at your parsing than at the product. Precedent: a hash «MISMATCH» was a wrongly posed question — the field held the full form, the hash a subset.

*And where you replicate a whole artifact a client builds*, rebuild the incident's own instance from its parts and require byte equality before a scenario rests on your copy: a copy off by one field verifies an artifact the client never sends. Precedent: a wrapped request matched the incident's bytes, so the fix was judged in the incident's exact form.

**Text the user sees is quoted as RENDERED, never with the template's markup.** A caption pasted back with its tags leaves «is the markup on screen?» unanswerable from your file. Quote `textContent` or the screenshot, mark emphasis in your own notation; raw markup reaching the screen is said in words — it is itself a defect. Precedent: a quoted dialog title carried tags the manager had to reopen the dialog to see rendered.

*And an error text carrying a library version is dated against the served bundles before it is assigned an origin.* Grep the chunks for the version constant: a version the served build lacks cannot have been thrown by its client — the text comes from another build's client or the server, and the server's language stack settles which; with the same version present, the mutation's presence in the network log decides instead. Precedent: a production toast carried an older library version than the served chunks; the text belonged to the older client, and the hypothesis inverted.

## When an outcome looks like a defect

**An unexpected transition or refusal is not a finding until a control experiment on a deliberately clean object has been run.** Repeat the odd action on an object that never went through the feature: the same result means normal behaviour, a different one a finding. Precedent: a self-moving terminal status looked like a regression yet reproduced on a clean object.

*And where it contradicts an earlier round's rule*, rerun that record's original inputs before writing «stale»: a probe changing both compared sides refutes neither. Precedent: a record called stale after two such probes held on its originals.

**A conclusion from one passive observation («not flagged», «locked») is driven to the action that would refute it** — one click, one read-only call — before it is written; a read every hypothesis predicts is none (`planning.md`, «The oracle is DEGENERATE on live data»). Precedent: two written conclusions fell to one click and one call; «a counter 0 → 0 means this event is ignored» fell to one sequence started at 1 — it reset.

*And a screen that announces an effect is such an observation too*: the preview and the write may be computed by different code, so the harm is known only after one commit. Precedent: a confirmation window announced a value shortened by one part, and the finding stood as a wording question; one commit showed the part kept, the journal recording a replacement that never happened, and the mismatch shown again.

**Before writing «the system rejects a valid input», diff your input against a recent SUCCESSFUL call of the same type** — decode what the product sent and compare element by element: a refused home-made request is usually not the one the product sends. Precedent: a hand-built approval set was refused as short by one — the last successful call carried an extra service approval first.

## The round's limits

**Side experiments that produce observable noise are deferred to the end of the observation loop — not cancelled, not squeezed in halfway.** Where the result is visible only to the user, any extra call spawning the same kind of event spoils their check: list such experiments, run them once the loop is closed; a dropped one is named in the result as what stays an observation. Precedent: a neighbouring-field re-check would have generated a seventh alert and blurred the merge observation.

**A guard requirement («the action is unavailable while …») may be checked on someone else's entity in that state — if the action going THROUGH is harmless and undoable without its owner: the refusal is only expected.** Read the fields themselves before and after: an unchanged `updated_at` does not prove the entity untouched — a bulk operation may write without moving it (precedent: one switched a flag on every record and left the timestamps). Only a refusal closes the requirement — a borrowed entity NOT refused proves nothing, differing from your fixture in more than one attribute (`planning.md`, «Borrowing an object that already HAS the precondition»). Precedent: a defect in onboarding put two guards' precondition out of the round's reach.

**When the operation turns out to be something other than the brief thought, the probe stops — it is not redesigned.** The brief's body was chosen against its idea of the operation; introspection showing a different one voids that guarantee, and any body you invent is a mutation nobody sanctioned. Where your role is ADMITTED, nothing stands between payload and handler — an empty value may be answered with created defaults (`planning.md`, «A junk payload changes nothing»); probes under a refusing role stay safe. Precedent: a «registry write» was the tenant's onboarding accounts; an empty list under the admitted role locked the tenant's interface for three days.

*And a series widened beyond the brief* is checked row by row against its bans: an added row is an unreviewed body, and a value naming a foreign object is a write against it once accepted. Precedent: a «full matrix» row pointed the round's placeholder at a live instance the brief forbade; only the server's refusal stopped it.

**A gate before each write is a call of its own, read before the write goes out; in a series it lives inside the write helper.** A gate printed in the same call as an unconditional write reports after the fact. The first write is preceded by the gate alone; in a series the helper runs the gate first and stops the whole series on any deviation, recording what was already written. Precedent: gate and first write in one call read the redeploy only afterwards; the helper-gated series stopped itself on the next redeploy before writing.

*And a chain whose later steps act on what a create returned carries the same gate on the create itself* — read from the body, because a refusal often arrives with a success status code and a failure flag inside: a status-only check lets every following step run against an object that does not exist, spending a capped budget of error responses on nothing; a «success» is then classed by the id it returns, as the manager's packages are (`manual-brief.md`, «WHO PRESSES an irreversible step?», its package riders). Precedent: a create refused as «success: false» under a success code; the six chained calls after it all failed.

**A run that resumes after a gap first reconstructs the gap, and only then acts.** Acting on memory may duplicate a write or skip a result. Read the object first (state, last-modified), then the system's own history for what finished, when, and for foreign actions inside the gap (manager's side: `manual-brief.md`, «A round that resumes after a CALENDAR WAIT»); record the interval, mark outcomes inside it «observed after the fact», then apply the brief's retry rules unchanged. A background logger watching a long operation is your only live witness in the gap: ceiling = expected end plus an hour. A state that must HOLD through a window has the same witness: «held the whole window» only for the span its log covers, earlier reads named as points. Precedent: twice a claim outran its logger — a sixteen-hour gap's reconstruction held only because nothing else had touched the environment, and a «whole window» lost the four minutes the log had not covered.

*And a blocked step whose unblock is an external transition the round cannot cause* is acted on AT the transition: poll live (`shell-pitfalls.md`, «A wait is a bounded poll in the FOREGROUND», ended by leaving the PENDING set) and act in the same turn it lands — an arbitrary checkpoint minutes later spends the window. When the earliest transition lies hours or a day out, close the round with the state and that moment named — the resumption at it is the manager's (`manual-brief.md`, «A round that resumes after a CALENDAR WAIT», its scheduler rider) — and leave a session-independent observer journal (public read channel, no credentials) as witness under the logger ceiling above; the resumed round reconstructs the gap as above, since the transition's outcome may differ from the predicted one. Precedent: a cleanup operation stuck below a rising external price could end only by a price fall or next-day expiry; the live poll caught that the deadline did not terminate the sent state, and the round closed with a next-day scheduled resumption instead of burning the session on a wait.
