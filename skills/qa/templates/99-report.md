# Report: <session name>

_A living document: one per session, every round updates it in place. The sections below are the **current state**; the history lives in «Round history»._

**Source:** <the tracker task + related tasks pulled into scope>
**Current verdict (round N, <date>):** <one phrase — done / bugs / blocked>
**The task's goal:** <the user story in one line — achieved / not achieved / not confirmed, and why; never folded into the requirement count>
**Method:** <how it was checked: API, browser, logs>

| Round | Date | Env | Trigger | Verdict |
|---|---|---|---|---|
| 1 | <date> | <tier> | initial check | <one phrase> |
| 2 | <date> | <tier> | <returned to Testing / new deploy> | <one phrase> |

## What is confirmed (matches <FR/AC>)

- **<FR-1>.** ✓ <what exactly was checked and which effect confirmed it> *(round N; caveats about the limits of the check — in italics)*
- **<FR-2>.** partial — <which half held, which failed, and the finding behind it> <a `partial` in the executor's table is never a ✓ bullet with its caveat in italics>

## Findings

<⚠️ If the project profile defines its own report format — render by that one, not by this template.>

<The table holds ONLY CURRENT findings (open/reproducing) that come from the task's requirements; side findings go to the side-findings registry and are listed with a link BELOW the table. The table gets copied into the tracker as a whole, so its cells carry no file paths (a screenshot's `📎 <ID>.png` name is the one exception), no ids from other runs and no round numbers — only words, dates and identifiers a developer understands (tracker tasks, entities, endpoints).>

| № · Priority | Requirement | Description and risk |
|---|---|---|
| **<ID> · <Blocker\|Critical\|Major\|Minor>** | <FR/AC numbers + source, not prose> | **<A bold phrase in business language: what is broken from the user's point of view>** <evidence with numbers: what the spec requires versus what came out.> <The risk in user terms.> **<Needs an analyst's decision: …>** *Tech.: <root cause, endpoint, trace id, date>, 📎 <ID>.png — if a screenshot exists>* |

### Findings without a violated clause

<In the task's scope, but no clause of the requirements is broken: a requirements gap (the spec is silent or contradicts itself), a known defect that blocked a requirement's verification, a latent defect (a pass that holds only on today's data). Same columns, priorities and id numbering as above; goes to the tracker as its own block. No such findings — drop the subsection. A wish («not required, but…») is neither table: side findings.>

| № · Priority | Requirement | Description and risk |
|---|---|---|
| **<ID> · <priority>** | <the clause it touches, quoted — or «FR-N is silent on …»> | **<what is missing or at risk, in business language>** <evidence> **<Needs an analyst's decision: …>** |

### Closed by a development decision

<Items development decided in the task's comments («done differently», «skipped on purpose», «left as is»): not findings, no row above. Drop the subsection when there are none.>

| Requirement | Development's decision | What the round measured |
|---|---|---|
| <FR/AC> | <quoted, with its date> | <whether the decision's premise holds — a fact, not an objection> |

### Awaiting the analyst's decision

<Items a comment addressed but left open — deferred, dropped or still owed: the question, stated plainly. A gap in the spec's own text is not here — it is a row of «Findings without a violated clause». Drop the subsection when there are none.>

<Whatever got fixed during this session goes in a block below the tables: «Fixed: <ID · priority> — <what it was, what confirmed the fix>»; details — in «Round history». A fixed finding that breaks again returns to its table under its own id, the cell opening with «regression R<n>, <date>».>

<Whatever is already filed in the tracker goes in a line below the table: «Outside the table (not carried to the tracker): <what reproduces>, <date>, already filed as <task>».>

## Not covered (with reasons)

<Nothing uncovered → one sentence instead of the table. «Who» is `user` or `external`, in English in any language; a row the session can close itself is run, not listed (`SKILL.md`, step 6.5).>

| # | What | Reason | Who | What closes it | Round |
|---|---|---|---|---|---|
| <1, 2, … by importance; the same numbers as in the chat block> | <scenario/requirement, or a group sharing one cause> | <why, as measured: no access, needs a second artifact, requires a day of waiting, «X never appeared in N tries» — and how it was checked> | `user` | <whose action, which measurement, its price> | <N> |

<Outside the project's scope for good (the profile's list): <item> — one line, no row; nothing → drop the line.>

## Automation

- Test: <test: class/file#method> — <green / disabled with a reason / not written, reason>
- Case: <TMS case: id>, placed in <path/suite>

## Round history

<The newest round on top. One block per round: the delta only, no retelling of the sections above.>

### Round 2 — <date>

**Trigger:** <what happened to the task after the previous round, per the tracker>
**Fixed:** <finding IDs + what confirmed it>
**Still broken:** <IDs + what we see now>
**Newly broken:** <regression IDs>

### Round 1 — <date>

**Outcome:** <the round's verdict in one phrase>
**Findings filed:** <IDs, comma-separated>

## Environment leftovers

<what was created and stayed behind: entities, changed settings, live markers and their lifetime; «the environment was restored» is an answer too>

## Open questions

<the goal is: empty>

## Tracker comment

_(the section is dropped with `tracker: none`; keep it to 3–5 lines — what goes to the tracker is the findings table, not a retelling; every round rewrites it for its own verdict)_

```
QA: checked <date> on <env>. <Verdict in one phrase>.
Findings: <N> (<priorities>) — <where they live: report / side-findings registry>.
Not covered: <one line with the reason>.
Case: <id>. Autotest: <test> (the line is dropped if no test was written).
Report: <path to the session folder>
```
