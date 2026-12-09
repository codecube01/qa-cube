---
qa-session: 1
scope: [<main task id>, <each related task pulled into scope>]
related: [<each task the Tasks line names but the session does NOT test — a tool, context, a neighbour; or empty>]
---
# Session: <name>

- **Tasks:** <link to the main one> <+ related tasks pulled into scope (front+back in one session)> <+ tasks named here but left out, and why — every id on this line sits in `scope` or `related` above>
- **Mode:** full cycle | automation-only (status→mode mapping — in the profile)
- **Requirements:** spec-grade | draft — <one-phrase rationale: are there acceptance criteria / FRs / numbered items>
- **Environment:** <env>
- **Harness:** <claude-code | codex | opencode | other — per `references/harness/README.md`>
- **Status:** in progress | preflight-done | waiting (<what for>; a moment as `YYYY-MM-DD HH:MM ±HH:MM`) | dropped | done | bugs | blocked
- **TMS cases:** <ids; with `test-cases: upfront` the analyst writes them before the run, with `inline` they appear after the executor>
- **Autotest:** <test: class/file#method> (appears after the executor)

## Round log

| Round | Date | Trigger | Outcome |
|---|---|---|---|
| 1 | <date> | initial check | <verdict, briefly> |

## Uncovered requirements

_(filled in by the manager right after accepting the analyst's work — before launching
the manual tester; in round 2+ statuses get updated, rows are never deleted)_

| Requirement (quote) | Why there is no case | Status |
|---|---|---|
| «<verbatim quote of the requirement>» | <not in the contract / no BE task behind the requirement / not verifiable with our means> | open |

## Raw source: task text and comments

_(verbatim, no paraphrasing — the source of requirements for every round; mask secrets)_

### <task key/link> — <title>

<full task description>

**Comments:**

- **<author>, <date>:** <comment text verbatim>

### <related task pulled into scope>

<same: description + comments>
