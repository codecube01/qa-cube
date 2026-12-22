# qa-cube

[![Release](https://img.shields.io/github/v/release/codecube01/qa-cube?label=release)](https://github.com/codecube01/qa-cube/releases)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

**A QA test session, run end to end by an AI agent** — Claude Code, Codex, opencode, or any other
harness with files and a shell, on a hosted or a local model. You hand it a tracker task; it plans the
round, checks the feature on your environment, files the findings, writes the autotest, delivers a
report you can paste into the tracker — and closes with a retro that edits its own instructions.

One flow, many projects: the process lives here and is improved once. Everything project-specific
— the tracker, test management, the environments, the autotests — each project declares in its own
`.claude/qa-profile.md`.

> **Not an English speaker?** The engine's own instructions are in English, but it works in **any
> language** end to end. `/qa-setup` asks for your language first and records it as `language:` in
> the profile; every session then talks to you and writes all of its artifacts — plan, briefs,
> results, report, retro, test cases — in that language, down to what the subagents narrate in the
> console while they work.

## Install

**Claude Code**

```bash
claude plugin marketplace add codecube01/qa-cube
claude plugin install qa-cube@qa-cube
```

**Codex** — the multi-agent tools first (`[features] multi_agent = true` in `~/.codex/config.toml`), then:

```bash
codex plugin marketplace add https://github.com/codecube01/qa-cube
codex plugin add qa-cube@qa-cube
```

**opencode** (any model, local ones included) — [.opencode/INSTALL.md](.opencode/INSTALL.md): a clone and a few links.

**Any other agent** — tell it:

```
Fetch and follow instructions from https://raw.githubusercontent.com/codecube01/qa-cube/main/INSTALL.md
```

[INSTALL.md](INSTALL.md) is written for the agent: it clones the engine and wires the skills in the way your
harness loads them. What differs between harnesses at run time — how a role is launched, how you are asked a
question — the engine looks up itself, in `skills/qa/references/harness/`; nothing about the harness goes
into your project.

### Browser

UI checks drive your own Chrome, with your logins, through [Playwriter](https://playwriter.dev) by default — it
works from a shell, so in any harness:

```bash
npm i -g playwriter                          # the CLI
npx -y skills add https://playwriter.dev -g -y   # optional: Playwriter's own skill for the agent
```

plus the Playwriter extension from the Chrome Web Store (click its icon once). Claude in Chrome and Playwright MCP
are supported too; `/qa-setup` offers them where they are connected. A project with no UI to check needs none.

## 60 seconds

In your project:

```
/qa-setup                      # an interview: where the tasks are, where the cases go,
                               # what the environments are, what runs the tests
/qa <link to a task>           # the session runs
/qa <the same task>            # a retest: the next round lands in the same session folder
/qa --preflight <task>         # prepare only: plan, preflight, brief — then stop and wait
/qa-day                        # what did I test today?  --days 7 for the week
```

`/qa-setup` reconnoitres the repository first, so most of its questions arrive with the answer
already filled in. It is safe to re-run at any time.

## What you get

First, in the chat — the round at a glance, what stayed unchecked and what would close it, then what
to do about it:

```
Test results — round 2 on ACME-412, stage3

🟢 FR-1 — a coupon reduces the cart total by its face value
🟢 FR-3 — an expired coupon is refused, the message names the expiry date — was 🔴, fixed
🟡 FR-4 — the order status changes, but the operator does not see it (known: ACME-398)
🔴 FR-2 — a repeated submit applies the discount twice: 4 200 → 3 400
⚪ FR-5 — coupon stacking with loyalty: no loyalty accounts on stage3
⚪ FR-6 — the discount on a payment rollback: the worker runs once a day

Not covered — what is needed
1. 🔺 Coupon stacking with a loyalty discount (FR-5) — B-17 already applies a discount twice —
   needed: a loyalty account on stage3, five minutes of the team's time
2. 🔹 The discount returned on a payment rollback (FR-6) — needed: a round tomorrow, after the nightly worker

Verdict: bugs — one finding stands (B-17 · Critical)
…the findings, the answer to your question, the tracker comment, what was automated, the session folder…

⚠️ Paste the comment into ACME-412 — the profile's tracker token is read-only
💡 Two carts named `eval-*` were left on the environment
```

Colours are verdicts: 🟢 pass · 🟡 partial · 🔴 fail · ⚪ not covered; past five greens they collapse into one
line, so the rows that need reading stay on screen. Shapes are the importance of what stayed unchecked —
🔺 high · 🔸 medium · 🔹 low — shapes on purpose, so they never read as a verdict. Icons live in the chat only:
the report is pasted into a tracker and reads the same without them.

`⚠️` means «I cannot close this without you» and is rare by rule — zero or one line in a normal
round. `💡` is safe to ignore. Every line is an action, not a problem.

The results arrive the moment the report is written, before the retro, and the session's last screen
repeats them whole — whoever stepped away comes back to the result, not to housekeeping.

Then, on disk — a folder per session, one report per session, a row in the registry:

```
docs/test-sessions/
├── README.md                              # the registry: one line per session
├── side-findings.md                       # bugs found outside any task's scope
├── 2026-09-14_acme-412-coupon-double/
│   ├── 0-session.md                       # tasks, mode, environment, round log
│   │                                      # + the task's raw text and comments, verbatim
│   ├── 1-plan.md                          # scenarios by priority, each with its business effect
│   ├── 2-manual-task.md                   # the brief the manual tester was given
│   ├── 3-manual-result.md                 # what actually happened: requests, responses, trace ids
│   ├── 4-automator-task.md                # the brief for automation
│   ├── 5-automator-result.md              # the test, the run log, the case link
│   ├── 7-retro.md                         # what went wrong, and where each lesson was written
│   ├── 8-manual-task-2.md                 # round 2 continues the same numbering
│   ├── 9-manual-result-2.md
│   ├── 10-retro-2.md
│   ├── screenshots/                       # one per frontend finding, nothing else
│   ├── bug-reports/                       # ready-to-paste tracker tasks, only on request
│   └── 99-report.md                       # one report per session, every round updates it
└── 2026-08/                               # closed months are swept into archives
```

And the report — this is the part that gets pasted into the tracker (an example, with a fictional
project and task):

```markdown
**Source:** ACME-412 · **Current verdict (round 2, 2026-09-14):** bugs — one finding stands
**The task's goal:** a customer pays the coupon price exactly once — not achieved, B-17
**Method:** API + browser, logs by trace id

## What is confirmed (matches FR/AC)

- **FR-1.** ✓ A coupon reduces the cart total by its face value *(round 2; checked on three carts)*
- **FR-3.** ✓ An expired coupon is refused, and the message names the expiry date
- **FR-4.** partial — the order status changes for the customer; the operator's list still shows the old one
  (a known issue, ACME-398 — confirmed on this build)

## Findings

| № · Priority | Requirement | Description and risk |
|---|---|---|
| **B-17 · Critical** | FR-2 (spec §4.1) | **A customer who submits the order twice is charged the discount twice — the shop loses the difference.** The spec requires the second application to be refused; the total dropped from 4 200 to 3 400 on the repeated submit. Anyone who double-clicks pays less than the order is worth, and the audit log records one application rather than two. *Tech.: POST /cart/coupon is not idempotent; trace 8f31c2, 2026-09-14* |

Fixed: B-15 · Major — the expiry message showed a UTC date to a local-time user; confirmed on round 2.

## Not covered (with reasons)

| # | What | Reason | What closes it | Round |
|---|---|---|---|---|
| 1 | Coupon stacking with a loyalty discount (FR-5) | no loyalty accounts on the environment | a loyalty account on stage3, from the team | 2 |
| 2 | The discount returned on a payment rollback (FR-6) | the rollback worker runs once a day | a round after the nightly run | 2 |
```

Findings are written in business language on purpose: the table is read by a developer who has
neither the session, nor the files, nor the history of the runs.

## How it works

Four roles. The manager is your main agent session; the rest are subagents it launches and waits for
(in a harness without subagents the manager plays them itself, one after another, and the report says so).

- **QA Manager** (`/qa`) — reads the task *and its comments*, pulls related tasks into scope, plans
  the round, writes the briefs, accepts the results, writes the report, runs the retro. The only
  role that ever asks you a question.
- **qa-analyst** — turns the plan's scenarios into test cases **from the requirements**, before the
  run and without seeing the environment, so that a mismatch later reads as a product defect rather
  than a sloppy case. Enabled by `test-cases: upfront`.
- **qa-manual** — checks the feature on the environment, verifies business effects rather than
  status codes, and leaves evidence solid enough to write an autotest from without re-checking.
- **qa-automator** — turns that evidence into an autotest, runs it until green, links it to the
  case and marks automation.

Projects differ, and the engine expects that: the profile declares only the capabilities that
exist, and every `none` has a documented degradation. No test management? Cases become markdown
files. No autotests? The automation step is skipped and the report says so. No tracker? The input
is your own description.

## When you don't need this

Worth saying plainly, because the setup costs an interview and every session costs tokens:

- **A project with no tracker and no environment.** The engine will run on a free-form description
  against a local build, but most of what it is good at — reading a task with its comments, finding
  the related backend task, dating a retest against the status history — has nothing to work with.
- **A one-off check.** «Does this button work» does not need a session folder, a report and a
  retro. Just ask your agent.
- **A team that wants a different process.** The engine is opinionated: one report per session,
  findings phrased in business language, a mandatory retro, a file scheme it will not negotiate.
  Much of the detail is adjustable in the profile; the shape of the flow is not.

It pays for itself where the same feature comes back for a second round, where a finding has to
survive being copied into a tracker, and where what one session learned should reach the next one.

## Wiring in a project

`/qa-setup` generates `.claude/qa-profile.md` — a capability header plus a section per capability
that points at the project's own skills instead of retelling them. The contract is
[PROFILE-CONTRACT.md](PROFILE-CONTRACT.md); the file is ordinary markdown and editing it by hand is
expected.

For a team, put the marketplace into the project's `.claude/settings.json` so it connects when
colleagues clone (each of them still installs the plugin itself — external plugins are never
auto-installed):

```json
{
  "extraKnownMarketplaces": {
    "qa-cube": { "source": { "source": "github", "repo": "codecube01/qa-cube" } }
  },
  "enabledPlugins": { "qa-cube@qa-cube": true }
}
```

A local-path marketplace works for trying the engine out (`claude plugin marketplace add <path to a
clone>`) but not for distributing to a team — it only works where that path exists.

## Structure

```
.claude-plugin/         plugin.json, marketplace.json — the Claude Code plugin
.codex-plugin/          plugin.json — the Codex plugin (same version)
.agents/plugins/        marketplace.json — the Codex marketplace
.opencode/INSTALL.md    the opencode install
INSTALL.md              the install for any other harness, written for the agent
skills/qa/              the test-session engine: SKILL.md — the pipeline's procedure,
                        references/ — the lesson catalogues for steps 2, 3, 4 and 6, plus the
                        browser, API and shell recipes the executors read,
                        references/harness/ — one adapter per harness (how a role is launched,
                        how the user is asked, where the transcripts are),
                        templates/ — the session file skeletons,
                        scripts/check_session.py — a session's mechanical checks: secrets (the
                        round's logs and scripts included), table columns, the brief's scenarios
                        against the result's headings and its filed findings against the
                        result's text, 📎 markers against screenshots/
                        scripts/session.py — file numbers, finding ids, screenshots, the monthly sweep
                        scripts/transcripts.py — the retro's numbers from the session's transcripts
skills/qa-setup/        wiring a project in and updating its profile: interview → profile
skills/qa-day/          the digest of a day's (or a week's) sessions across projects: SKILL.md +
                        scripts/qa_day.py — a stdlib-only walk over the session folders
agents/                 qa-analyst, qa-manual, qa-automator
hooks/                  hooks.json + rename-session.sh — in Claude Code a «/qa <task>» session gets named by task number
                        (uses jq; where jq is absent the rename is simply skipped)
tests/                  unit tests for the scripts, the validators and the identifier check — run by CI
.github/                CI, the validators and the identifier check (CONTRIBUTING.md)
evals/                  behavioural cases for the engine itself — run by a human before a release
PROFILE-CONTRACT.md     the specification of a project profile
ROADMAP.md              what is deliberately not built yet, and why
docs/                   working design docs (not included in git)
```

## How this gets better

Every session ends with a mandatory retro. Lessons about the **project** are edited straight into
its profile, its skills and its knowledge base — they start working with the very next session.
Lessons about the **process** belong to the engine, and where they go depends on one profile key:

- **`engine-clone: none`** — the normal case for a plugin installed from the marketplace. The engine
  is read-only, so such a lesson is written into `.claude/qa-cube-feedback.md`, next to the
  profile, and every session applies it from the next one on. That makes two layers of rules
  that never repeat each other: the profile holds what is true only for your project, the
  feedback file what would hold in anyone's. Nothing is sent anywhere and nothing asks you to
  send it.
- **`engine-clone: <path to a git clone>`** — for anyone working on the engine itself. The retro
  edits the clone, bumps the patch version in `plugin.json` and updates the installed copy the way
  your harness does it (in Claude Code installing a plugin **copies** its files into a cache, so
  edits do not apply without `claude plugin update`); the update is picked up by the next session.

Nothing updates a plugin on its own. A session mentions in one line when the engine is behind
upstream, and `/qa-setup` is what actually updates it — and, having done so, says which of your
feedback rows have since arrived in the original (those stop being read: the engine carries them
now). If you ever want to hand the rest over, it
offers the text and a link to the issue tracker; posting it is your call, never the engine's.

Version history is in [CHANGELOG.md](CHANGELOG.md); what is deliberately not built yet — in
[ROADMAP.md](ROADMAP.md); how to propose a change — in [CONTRIBUTING.md](CONTRIBUTING.md). A release is a milestone for humans, not the delivery channel:
the marketplace clones `main`, and `claude plugin update` reads `version` from `plugin.json`,
never a tag. Work in progress lives on `dev`.

## License

MIT — see [LICENSE](LICENSE).
