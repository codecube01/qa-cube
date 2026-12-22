# Deciding what to automate

Read at step 5 of `../SKILL.md`, before the automation choice is put to the user and before `4-automator-task.md` is written. Each entry is
a way the automation decision has gone wrong and the line
that would have settled it before the automator touched the code.
**The «Contents» below is read whole, and it is the rules**; an entry's body is opened for its mechanism and its precedent only when its line fired —
that entry alone, by `grep -n` for its first words and a `Read` of ~25 lines from there, never the file without a `limit`.

## Contents

**Every line below is the rule: a trigger, then what the manager does about it.**

**The decision**

- the scenario needs dozens of operations or long waits to reach its conclusion → the price of a run is an input to the decision, computed from the manual result's own timings (operations × measured durations + every propagation lag), never from intuition; a noticeable price goes to the user BEFORE the automator is launched · the session's own input IS the automation question → the options wait for the plan, its review, the price and the lever window · an earlier round's insertion point and price → re-derived, never quoted · no manual round → one operation's duration from the host test's recent step timings on the priced channel, never the helpers' constants
- the test is NEW to its host class → the class's fixed cost (provisioning, per-test hooks, stabilising reads) is read off a recent run log of a neighbouring test and added — no manual timing contains it · the class's hooks change SHARED state and do not restore it → the brief's «Host class» slot, with the snapshot and the restore owed after each run, every runner seen first
- the automation recommendation → weighs four grounds, each from facts: the change's size; the regression risk (the area's churn in the tracker; would a break surface anywhere — an error, a red neighbour test — or only in a business metric; which direction existing tests already guard); the cost to build (new helpers, the host's fixtures, an environment where it can go green); the price of a run; a feature the size of one query parameter may deserve no test whatever the rest says
- the automation question is put to the user → it comes before the delivery at 6.5, so the round's status list (step 6.5's format, one line per requirement) goes to the chat FIRST, in a turn the question dialog cannot cover (where the harness's dialog hides the text printed with it — the adapter's «Ask the user» — the question is plain text at the end of the list's message, or a dialog in the next turn), and the question carries three lines above the options: what the change is and whether it is merged, the verdict with its counts, what the test would assert; the round's verdict rows, findings and analyst questions are written into the report file at ACCEPTANCE, before the list goes out — a round with no finding id included
- the option is a step in an EXISTING test → first read the host's skip reason, the unmerged changes its earlier steps need and the fixtures its class asserts; no build holds them with the task → «written, not run until both land», or no test; a standalone test only for a feature large on its own (step 5) · the host reaches the feature only through a temporary swap in the product (kind A served as B) → not a host; the test creates its carrier directly · the option REBUILDS an existing test → its old asserts are listed, and «a neighbour still covers it» is said only after reading that neighbour's asserts; what nobody asserts any more is named in the option as its price
- the user's answer is itself a question («isn't a test required by our rules?») → it is a question, not the choice: answer it on the merits, then put the choice again; acting on it starts work nobody ordered
- the manual run's acceptance criterion is statistical («each variant ≥ 20 %») → the test asserts the degenerate outcome («each variant occurred at least once»), translated by the manager, not the automator

**The brief**

- a rule of the project's own profile is about to go into the brief as an instruction («these helpers assert 200 internally, add a raw variant») → it is checked against the specific helpers this round touches first; true of the profile's general case, it may be false of these two; a call quoted into the brief → in the helper's own signature types, read off its declaration
- a lever the brief names for a new step («drive it by X») → its window is computed under the HOST test's own configuration (every party's own values, every filter ahead of the one under test) before the brief goes out, and an empty window → the brief says what in the setup must change; where the same arithmetic predicts how the existing test fares on the new build, it replaces the confirming run
- the scenarios being automated are steps of an existing TMS case → the brief cites the case's step numbers as the source of each expected result and quotes nothing it could paraphrase; the automator reads the case itself
- a negative control proving a new step can go red → the brief names the assert the red must land on and suspends the step's precondition asserts for that run, restored after · a red run leaving a live timed artifact → the green run waits out its lifetime · the aimed assert separates the conditions only by TIMING (a record present at the response, sync vs background) → checked against the manual round's measured background lag first; shorter than a round trip → the control aims at an outcome that differs by construction · the step sits deep in a long host test → a short form: the step copied to the method's head, then an early return
- a step asserting a role sees only its own records → its reference is read through another role's channel (an unfiltered admin read, own picked by owner id), never the role's own listing
- the user asks what the coverage costs → a step the run logs do not time is measured by a run on reverted code, repeated where the run-to-run spread rivals the delta
- the change removes or renames a contract element (a field, a route) → the brief lists EVERY existing test it breaks, each with the count of what changes in it, taken from a scheduled run on the build with the change plus a search of all test classes for the removed name — never from the one test the manual result happened to name; a run that fails at step K proves nothing about the steps after K → the brief lists them as unverified, and the old negatives among them are replayed by hand before the automator starts

## The decision

**The cost of a run is as much an input to the decision as the value of the coverage, and it is computed from the manual result's own
timings.** Count the operations the steps will wait on — each through its asynchronous pipeline, create to callback to final read —
multiply by the durations the round measured, and add every propagation lag a step must sit out: a figure from intuition under-prices
exactly the waits, and the choice is made at a price that does not exist. Precedent: a merge offered at «about 50 s» was chosen and cost
131 s — two operations of ~50 s plus a setting lag, all printed in the manual result.

*And where the session was opened with the automation question itself* («does this need a test?»), the answer still waits for the plan,
its review, the price and the lever window of «The brief»: they decide whether the option can work at all. Precedent: a merge chosen at a lever
read off a neighbouring session could not change the sign — the host's parties sat on different price lists.

*And an earlier round's insertion point and price are re-derived, never quoted.*
Precedent: a retest re-quoted «host X, both paths, +4 requests» — X never ran the second path.

*And with no manual round* the duration is the host's recent step timings on the priced channel (local ≠ CI;
untimed: «Asked what the coverage costs»). Precedent: steps priced from the helpers' pauses at 30–35 s took 74 s locally.

**A test NEW to its host class pays that class's fixed cost too** — its provisioning, its per-test hooks, its stabilising reads — which no
manual timing contains: read it off a neighbouring test's recent run log and add it. Precedent: priced at ~3 min, a new test ran
9–10 min, two thirds of it the class's provisioning.

*And where the class's hooks change SHARED state and do not restore it*, the «Host class» slot names them, the snapshot, the restore and
how to see every runner first: no manual round runs the class; CI shows no peer's local run. Precedent: an automator checking CI alone
broke a peer session's run.

**The recommendation weighs four grounds, each answered from facts.** The index line lists them. Size stays a ground of its own, asked before the automator edits code. Precedent: steps merged into three tests were reverted mid-run on «this is just a filter»; a test offered on its price alone drew «worth it? too small? real risk?» — the risk held, and the build cost decided: the only environment with the change lacked the host's fixtures.

**That question travels with the round's result.** It comes before the delivery at 6.5, so the user reads the status list first — the 🟢/🟡/🔴/⚪ lines of 6.5 — and only then the question, with three lines above its options (the change and whether it is merged, the verdict with its counts, what the test would assert): counts in a dialog summarise a list the user never saw. Where the harness draws the dialog over the turn's text, the question goes as plain text at the end of the list's message or as a dialog next turn — never «in my next message». Precedent: a dialog was dismissed with «first explain what you did and what that merge request is»; a list printed with the dialog drew «show me the status list first».

*And the report file holds the round's result before the list goes out*: verdict rows, findings and analyst questions are written at acceptance; only the automation section waits for the answer; an id seen in the chat is looked up in the report. Precedent: a round with no finding left five analyst questions in the chat alone.

**A merge reuses the host's setup, so every step above the new one must pass on the task's build.** Before the option is put, read why
the host is skipped, if it is, which unmerged changes its earlier steps rest on and which fixtures its class asserts. Where no build holds those changes together with the
task, the option says «written, not run until both land», beside «no test»; a blocked host does not justify a
standalone test (step 5). Precedent: a merge into a host parked for an unmerged sibling could not run anywhere.

*And a host that reaches the feature only through a temporary swap in the product* (a request for one kind served as another) stops
covering it the day the swap is removed. Precedent: such a host was offered, and the user asked «what has it to do with the task?».

*And an option that rebuilds a test gives up what the test asserted before.* Precedent: a rebuild was offered as free, a sibling
keeping «the ordinary path»; it asserted one record of two, and the user learnt that after the work.

**An answer to the automation question that is itself a question is a question, not the choice.** «Isn't a test required by our rules?» is answered on
the merits, and then the choice is put again; acting on it starts work nobody ordered. Precedent: a reply of that shape was read as «write
it», and the user stopped the first tool call of the automator's brief with «that was a question, not a request».

**A statistical criterion is translated into a stable assertion by the manager.** The manual run's acceptance threshold («each variant
≥ 20 %») flakes in a test; what should be asserted is the degenerate outcome («each variant occurred at least once»), and the brief says so.

## The brief

**A rule of the project's own profile is checked against the specific helper before it goes into the brief as an instruction.** «These
helpers assert 200 internally, so add a raw variant» is true of the profile's general case and may be false of the two helpers this round
touches; a brief that carries it unchecked orders work that is not needed. Helper names and quoted parameter values are grepped, not
recalled: an inexact one costs the automator an iteration. A quoted call is written in the types its declaration takes: an amount given as `-1` where the parameter
is a decimal object does not compile when copied literally.

**A lever named in the brief has a window in the host test, or it is not a lever.** The manual round proved the lever on a fixture
where the manager chose every input value; the host test carries its own, and an earlier filter in the same pipeline may decide the
outcome first, so the window «the stage under test fails, every stage before it passes» (`planning.md`, «The order of the server-side
checks») can be empty there. Compute it from
the host's setup and the manual round's formula before naming the lever, and say what must change for the window to exist. The same arithmetic often predicts how the existing test fares on the new build; then it is the evidence,
and a run that only confirms it is not ordered. Precedent: under the host's own prices no price made the earlier filter pass and the later one
fail; the automator re-based them, and a six-minute run «to check» reproduced a failure already computed.

**The expected results of a case's steps are cited by step number, not retold.** Where the scenarios to automate are steps of a case
that already exists, the brief names the case and its step numbers as the source of each expectation, and the automator reads them
there. A paraphrase keeps what the manager thought mattered, and
the automator asserts it. Precedent: a brief retold a case step as «the three counters reach zero»; the step also
expected the total at zero and the status unchanged, and the automator ran both tests a third time.

**A negative control of a new step names the assert it is aimed at, and suspends the guards that would fire before it.** «Run it once
with the condition flipped — it must go red» proves the step can fail only if the red lands on the step's own verdict assert; a step that
first asserts its precondition (the setting really produces the state under test) goes red on that precondition instead, and the control
proves the precondition, not the step. The brief says which assert the red must come from and that the precondition asserts are switched
off for the control run and restored after. Precedent: a step asserting «this setting makes the total negative» before «the checkout
fails» was briefed a control with an ordinary setting — it failed on the precondition, and the automator had to improvise a switch.

*And where the red run leaves a live timed artifact* (a lock, a hold), the green run starts after its lifetime, or it may be handed
the red run's leftover. Precedent: a red control left a stock reservation alive for five minutes, in the green run's value
band; the automator waited it out unbriefed.

*And the assert it is aimed at must differ between the two conditions by construction, not by timing.* «The record already exists
when the response arrives» separates a synchronous path from a background one only while the background write lands later than the
test's next read — and on a fast test double it lands first. Before naming such an assert, read the manual result's own timings (the
background write's lag against one request's round trip); where the lag is shorter, the control aims at an OUTCOME that differs by
construction (a refusal returned in the response versus a link and a later failure state), and the timing assert stays as the
requirement's illustration, labelled as non-discriminating. Precedent: a control aimed at «the record exists at the response» stayed
green with the mode left unchanged — the worker wrote the record ~0.15 s after the response, before the read reached the server.

*And where the step sits deep in a long host test*, the control is its flipped copy at the method's head plus an early return — the same
red at the step's own cost. Precedent: 54 s, not a 22-minute run holding shared state down.

**The reference a scope assert compares against comes from outside the scope under test.** The role's own listing passes the same
kind of filter the step guards: a widening regression inflates the reference too, and the step still passes.
Precedent: a data-leak step briefed on the role's own listing.

**Asked what the coverage costs, say what measures it.** Where run logs lack step timestamps, measure by a run on reverted code,
repeated where the spread rivals the delta.

**A change that removes or renames a contract element breaks tests the manual round never looked at.** The manual round sees one test; the same assertion sits in other roles' tests and in shared helpers. The cheapest complete list exists when the environment has run its scheduled suite on the build with the change: every red test with the removed name in its error is on it; a search of all test classes for the removed field and route closes what the schedule did not run. The brief names each test with the count of what changes in it. Precedent: a brief named one test with a removed field; two neighbouring role tests held it too, and the night's scheduled run had already failed all three.

*And where the list comes from a run of the existing test on the new build* — that run stops at its first failure, and every step after it is
untested, not «still fine». The steps most likely to hide a regression there are the old NEGATIVES: a guard of the previous contract is
exactly what a rework can drop silently. The brief names the step the run reached and lists the rest as unverified; the old negatives among
them are replayed by hand before the automator is launched. Precedent: the regression run of an existing test failed on its first amount
under the new limit; the brief read that as «the task breaks this test there», and a guard of the previous contract several steps later —
a refusal that had become a success — surfaced only in the automator's third run.
