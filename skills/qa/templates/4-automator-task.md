# Task brief: automation

## Context

<one paragraph: what the feature is, link to the task; in automation-only mode — note that there is no evidence from a manual round>

## Evidence

- Manual run: `3-manual-result.md`, scenarios <numbers>   (or: «none — do a minimal run yourself»)
- Output language: <language from the profile — everything you write and narrate goes in it; test code follows the project's code style>
- Env: <env>
- Permissions: <the profile's rows the work touches, copied: `tms: do`, `own-data: do`, `shared: ask — the user's yes of <date> for <what>` — a class not listed here is not done>
- Host class: <its hooks that change shared state and do not restore it — the snapshot to take and the restore owed after each run, and how to see before each run that no other runner (CI or another session's local run) is on the environment; «none» when the hooks restore or the test joins no class>

## What to read (targeted, not everything)

- <profile subfiles this task needs: usually the Autotests section + the code map>
- The engine's shell pitfalls: `<absolute path>/skills/qa/references/shell-pitfalls.md`
- The executor's catalogue: `<absolute path>/skills/qa/references/executor.md` — its «Contents», which is the rules
- <an API test: `<absolute path>/skills/qa/references/api-techniques.md` — the first screen + §<the sections, «GraphQL» only for a GraphQL API>>
- The remaining profile subfiles — only when stuck.

## What to automate

| Scenario | Candidate (class/file) | TMS case |
|---|---|---|
| <from the plan, usually the 1–2 main ones; a scenario or branch that runs only if a fact the run measures holds — «only if <fact>» in this cell, not in a facts section the table does not point to> | <per the code map in the profile> | <id>, steps <numbers> where the scenario is steps of an existing case — the source of each expected result, cited, never retold — with `test-cases: upfront` from the analyst, with `inline` from the manual tester; with `none` there are no cases and the link goes to the tracker task |

## Deliverable

- Write to: `5-automator-result.md` (every fix iteration — immediately)
- Mandatory: <test: class/file#method>, case `<TMS case>` (with `test-cases: none` there is no case — what gets checked is the link to the tracker task per the profile's convention), the test-to-case link in the code, <run log>, the «Executor retro» section
