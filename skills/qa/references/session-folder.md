# The session folder: sweeping, continuing, migrating

Read at step 2 of `../SKILL.md` — but **unlike the other catalogues, not once per session: only when its situation actually
occurs.** Step 2 names the three triggers, and each one owns a section here:

- the sweep (`session.py sweep`) printed an unresolved link or a folder it could not move → **Sweeping into the month archives**;
- a session for this task already exists → **Continuing a session: round 2+**;
- the folder holds files under the old naming scheme → **Folders from the old scheme**.

A first round in a swept month touches none of them and reads nothing. Read the section your trigger names whole: every entry is
a way the folder has already been broken once, and the precedent that closes it is what paid for the rule.

## Contents

**Sweeping into the month archives**

- what the script does, and what it leaves to you
- an unresolved link is fixed by where its target went, not by its prefix

**Continuing a session: round 2+**

- before the first write: is another manager running this folder right now — then stop, writing nothing
- a passport without the front block gets one in the round's first write to it
- a `waiting` round is parked, not abandoned: what it waits for in one parsable form, and continuing it is the same round; a wait
  with no date behind a measured part → closed now with its report, the rest is the next round
- date the round's trigger before anything else
- the previous findings' triage is read in every thread they were posted into, not only the task's own
- «posted» is checked in the thread itself: a previous comment that never reached the tracker carries its questions forward in full
- a round whose trigger is the requirements arriving, not a fix — and which therefore launches nobody; the backlog texts it writes
  are dated against the served build (`report.md`)
- renaming brings the whole name to the convention, not just the date — and the links to the old name are rewritten
- the previous round is checked for being finished — a retro, the automation decided, its report's promises kept — and its
  undone steps done in this round
- every file of the round is named by the script, one call per file
- what the executor's brief carries over is the line-by-line verdict, not the gist
- re-launch the analyst only when the input changed
- the previous session is a single file in the root
- stale evidence gets its warning inside the archived file
- a round whose whole scope is one «not covered» line → a residual round: that line's «needed» is the scenario, sized to the residue

**Folders from the old scheme**

- old names are read as they are and not renamed — except the report and the meta file
- several reports in one folder are several answers to one question

---

## Sweeping into the month archives

### What the script does, and what it leaves to you

`session.py sweep <sessions>` moves the folders, rewrites every link to them in the repository's markdown — each in its own style,
relative to its file or to the root — and then checks that every path naming a session folder resolves, the ones it did not touch
included. Navigation from the project map, the profile, the knowledge base, the cases and the registries all rests on those paths,
and `mv` breaks every one of them silently. Precedent: 8 folders moved in a second, 20+ links across six files took two passes to
fix by hand. What it prints is what is left: a folder whose archive place is already taken stays where it is, and a link that
resolves nowhere is listed as `file:line: path`.

### An unresolved link is fixed by where its target WENT, not by its prefix

Find the folder by its name across `<sessions>/` and the month archives, and point the link at that. A prefix fix keeps pointing at
folders that were renamed as well as moved, or never migrated at all, and the reader finds out only on opening the link. Then run
`session.py links <sessions>` until it prints nothing. Precedent: a sweep left ~30 dead paths across the cases, the registry, the
profile and the knowledge base — including the profile's own pointer to the sample report, whose folder had been renamed as well as
moved, and a pointer to a session never migrated at all; the prefix rewrite fixed neither, and the grep came back clean.

## Continuing a session: round 2+

### Before the first write: is another manager running this folder right now

A folder found at step 2 may be mid-round under another manager: one started by hand that a watcher missed, or two launches
for one task. The signs: files of the folder changed within the last half hour while its status is `in progress`, and, strongest, a
harness transcript (the adapter's «Transcripts») active minutes ago that wrote into this folder or launched an executor with its
path. Either one → stop before the first move: no rename, no new file, no line in `0-session.md`, the registries or `environment-state.md`, no sign-in —
a login «just to check» can sign the running round out through a shared cookie store or rate limit. Say which session runs the
folder and since when (a preflight run, in its card: `preflight-run.md`); new input for that round goes to its manager. Old files
and no live transcript mean an abandoned round, finished by this one (below, «checked for being FINISHED»); a `preflight-done`
folder whose transcript ended on the card is parked, and is continued (`preflight-run.md`, «The continuation»); so is a `waiting`
one (below). Precedent: a watcher
launched a preflight on a round another manager had briefed minutes before and was signing its identities into; the preflight
stopped with nothing written — its own access check would have overwritten the sessions the running round had just opened.

### A passport without the front block gets one in the round's first write to it

A session from before the block (`templates/0-session.md`: `qa-session`, `scope`, `related`) gets it in the round's first write to
`0-session.md`, filled from the Tasks line as it reads TODAY — ids the session tests to `scope`, ids it only names to `related`;
an id the earlier rounds took into scope and this one drops goes to `related`, and the round log says so. The Claude Code hook hands
every write of a passport whose block is absent or disagrees with its Tasks line back to the agent (the write has landed; the
next move fixes the block), so the block cannot be put off to the finale.
Precedent: the block replaced a dashboard's prose parser that had collected ten exclusion phrasings and still read «a neighbour,
not taken: a tool» as scope.

### A `waiting` round is parked, not abandoned — and continuing it is the same round

`waiting` is a round paused on an external event: an answer from development or the analyst, a deploy, a moment (a nightly job, a
timer, a date) — with a part already measured, only within the limit of this entry's last paragraph. Set it when the user says so («we
wait for development's answer») or the round needs a later moment; the parentheses say, in the session's language, what for — `waiting (development: whose side the API-1 error is)`. A moment goes in
ONE form, `YYYY-MM-DD HH:MM ±HH:MM` — `waiting (2026-12-07 21:00 +03:00 — the nightly job's report)`: watchers read it out of
the status, and `check_session.py --passport` refuses any other clock time there. With it: a round-log row «paused: <what for>», the registry's cell saying the same, and the stop (a pause:
`manual-brief.md`, «While the executor is running»). The report and the retro wait for the round's end. Not `blocked` (nothing to test with, no event to wait for), not
`preflight-done` (the user's decision on the card).

The next `/qa` continues the SAME round — no rename, no new round number. First it checks that the awaited thing happened (the
answer in the tracker, the moment passed); not yet → say what is still awaited and stop, status unchanged. A new build with the
awaited fix is a new round. Precedent: pauses lived as free words after the status («preflight-done — postponed by the user»),
a watcher guessed them from one word, and a round paused under `in progress` read as one whose agent had died.

*And a wait with no date behind a part already measured is not a pause but the round's end* (a deploy nobody has scheduled): report,
retro, the waiting requirements as «not covered» rows, and they become the next round. With a part measured, `waiting` is only for an
answer due within the day or a known moment. Precedent: half a round's verdicts sat in a result file with no report until the user went
looking for it.

### Date the round's trigger before anything else

From the tracker: what happened to the task since the previous round (status history / `updated_at` / new comments). «Returned
to Testing on Aug 17» answers whether we are testing a new deploy or the same one, and it sets up the «was → now» table in the
report; the cheap way to pull that history is in the project's tracker skill.

*And the threads to read are every task the previous round's findings were POSTED into, not only the task under test.* A triage
is answered where its table was pasted: a layer's findings table that went into a sibling task (the frontend part filed under the
frontend task) gets its «withdraw / later / fixed» in that sibling's thread, and the main task's thread stays silent about it. List
the destinations from the previous report's tracker-comment section and from the round log before planning, and read each thread
since the previous round — a «fixed» found there is a fix claim the round either verifies or names as out of scope. Precedent: a
retest read only the main task's thread; the customer's verdicts on five frontend findings — two withdrawn, three marked fixed —
sat in the sibling frontend task, and the round planned no check of the claimed fixes and learned of them from its own report
reviewer.

*And «posted» is a fact read in the thread, not in the report.* Where the tracker is read-only, the report's comment section is a draft
the user pastes by hand, and a draft can stay unpasted. Before any previous question is rated «unanswered», find our own comment in the
thread by its date and opening words; absent, the questions were never asked — the team cannot have answered them. They go into this
round's comment in full, each re-rated against what the thread and the current spec now say (answered since, moot, still open), and the
report says in one line that the earlier comment was not published, or only in part — the tables without the questions (the same check for a FINDING: `report.md`, «The same statement
usually arrives in its IMPLICIT form»). Precedent: a retest listed «previous questions, unanswered» by
reference; the user asked which ones, and the thread showed the comment carrying all eight had never been posted — one was answered by a
spec edit meanwhile, two were moot after a database rebuild, five went out for the first time.

### Renaming brings the whole name to the convention, not just the date

The folder is renamed to the current date (`mv <sessions>/2026-08-10_… <sessions>/2026-08-14_…`; a folder coming out of a month
archive returns to the root of `<sessions>/` in the process). **And if the session has ACQUIRED a source task since it was
created** — it began as an initiative run, or the task was filed later — the task id goes into the folder name in the same
motion. A long-lived session otherwise stays outside the naming convention forever and, worse, stops being findable by the
search that every round's step 2 starts with: a grep for the task id across folder names. Precedent: an initiative RBAC review
acquired a spec task two months in; round 2 renamed the folder by date alone, and the customer caught the missing id.

*And the rename breaks every link to the old name, exactly as a month move does, while no script rewrites them for it.* The
links live where the sweep would look — the cases, the registries, the knowledge base — and in one place it would not expect:
another live session that cites this one, a sibling task's brief or raw source written while this round was running. Right after
the `mv`, grep the repository for the old folder name, rewrite each hit in its own style, and run `session.py links <sessions>`.
Precedent: a round-2 rename left the case file and three files of a parallel sibling session — its plan's source list and both
briefs — pointing at the folder's previous date; a grep for the old name found all four at once.

### The previous round is read whole — and checked for being FINISHED

Read all the previous files before planning the round — plan, results, report, retro — and apply their lessons immediately. Then
check that the round ended: a retro exists, the automation step was decided, every promise of its report holds where it points — a
side finding it calls filed has its registry row, its tracker comment is in the thread (the rider above, «posted»). What it
left undone is done in THIS round: the row written, the questions put into this comment, one retro for both rounds. Precedent: a
round ended at its report — automation undecided, no retro; the user pasted only the findings tables, a side finding the report
called filed had no row, and round 2 found all three by chance.

### Every file of the round is named by the script, one call per file

Each file the round creates gets its name from `python3 "<plugin root>/skills/qa/scripts/session.py" next-file <folder>
<role> <round>`, run at the moment that file is created — not once for the round, and not by reading the scheme's example. The
script takes the next free number from the folder as it stands, so three calls in a row give three numbers; one call reused gives
one number three times. `check_session.py` over the folder refuses two files on one number. Precedent: a second round wrote its
plan, its brief and its result as `8-plan-2.md`, `8-manual-task-2.md`, `8-manual-result-2.md` — the script was installed and named
in the skill, and was never called.

### A round whose trigger is the REQUIREMENTS arriving, not a fix — and which therefore launches nobody

The dating above answers «new deploy or the same one», and the shape most rounds take follows from it. There is a third answer,
and it is the one a session started on a requirement-less task is heading for: **nothing was deployed, and what arrived is the
answer to the report's own questions to the analyst.** A numbered question that asks for a value gets a numbered one-line
answer — a type, a number, an owner — and each of those lines is a requirement the previous round did not have. The round it
triggers does no environment work and starts no executor: there is nothing new to observe, and re-measuring the same build
produces the same evidence at full price. Its whole product is a re-framing, and it is worth the pass because the delivered
report is now wrong in the reader's hands — it presents as open questions things the customer has answered, and it carries
findings whose cell says «needs an analyst's decision» about a decision that has since been made. Those cells lose that
sentence and gain the value, with the measured gap stated against it; the questions section becomes a table of answers and what
each one implies; items closed as «no requirement exists» are re-rated exactly as `report.md` requires of any new source of
requirements — some come back as findings, stronger than the candidates they replace, because a violated clause beats a gap.
Say in the report, in one line, that the round did not go to the environment and why; a reader who sees a fresh round assumes
fresh measurements. Two riders. The same round is the moment to re-check what the answers did to the SCOPE, not only to the
verdicts: an answer of the form «I was wrong, it is the other flow» closes an uncovered item outright and demotes another, and
neither happens if only the pass/fail column is revisited. And this is the entry that pays for writing the questions well in
the first place — numbered, one per item, each asking for a value rather than for a yes/no, and delivered through the channel
the poser actually reads. Precedent: a spike with no requirements at all was accepted by registering behaviour and asking four
numbered questions; the poser answered all four within five hours, one answer set a limit five times higher than the measured
one, another said «I was wrong, it is the other flow» — and the round that turned those four lines into requirements ran
without a single executor.

*And «the same build» is a fact to check, not the default.* The answers say nothing about deploys: where the round turns aged
findings into texts for a backlog, each one is dated against the served build as `report.md` requires of any finding from an
earlier round («When the customer files the finding by hand») — and the round still launches nobody, since reading served code
is the manager's recon.

### What the executor's brief carries over is the line-by-line verdict, not the gist

Not the «gist of the findings» from the previous round but their verdict per AC/FR (`pass` / `fail` / `partial` / not covered) — the table of
the brief template's «Retest» section, one row per requirement. Without a «was: pass» the executor cannot tell a regression from a
long-standing defect — and regressions are usually the most valuable findings of a retest.

### Re-launch the analyst only when the input changed

The requirements changed (a new version of the spec, comments with clarifications) or the round's scope widened. Same
requirements — the cases are already written and the round goes straight to the manual tester: another analyst pass over
unchanged requirements yields the same cases at the same cost.

### The previous session is a single file in the root

A run from before the switch to folders: create a folder per the scheme and move the file inside with a dumb `mv`, without
renaming. It becomes the archive of round 1, and a `grep` on the task keeps finding the whole history in one place.

### Stale evidence gets its warning inside the archived file

The previous result was written against a contract that has changed since (fields renamed, an endpoint path moved) — append as
the first line of that file «⚠️ the contract changed on <date>: <was> → <now>, the current one is <file>». The round-2 executor
reads evidence as a ready-made recipe; having the rename recorded only in `0-session.md` means betting that they will read both
files, and in the right order — so the brief's «Retest» section names the warning too («Stale evidence»). Precedent: assertions nearly
went out against dead field names.

### A round whose whole scope is one «not covered» line is a residual round, and the line is its plan

The «needed» the delivery wrote — whose action, which measurement — becomes the scenario verbatim: a different design reopens a question the line had
already settled. The process is sized to the residue: no new plan file (the round's row in the report's history says what it closes),
the brief is that scenario plus the previous brief's rules carried over, and one catalogue reviewer reads it — not one per catalogue.
Precedent: half of one requirement went through a plan, two catalogue reviews, a report review and three executor resumptions —
ninety minutes for twenty of environment work — and the report review sent it back to the measurement the «needed» line had named.

## Folders from the old scheme

### Old names are read as they are and not renamed — except the report and the meta file

Sessions from old runs (`session.md`, `task-manual.md`, `lessons.md`, `*-r2.md`, …) are left alone; the round's new files are
created per the current scheme, continuing the numbering from the highest number in the folder (no numbers at all — the new
round starts at 8); `session.py next-file` applies this rule — run it after the two renames below.

The exception is the report and the meta file. The report sits under a former name (`6-report.md`, `report.md`,
`*-report-2.md`) → first thing, `mv` the latest (freshest) one to `99-report.md` and update that from then on. Same for the meta
file: `session.md` → `0-session.md`, appending the «Raw source» section to it. Two meta files are two answers to the question
«what session is this».

### Several reports in one folder are several answers to one question

Reports from previous rounds, if there are more than one, are merged into `99-report.md`'s «Round history» and deleted: two
reports in a folder are two answers to the question «what is the verdict on the task».
