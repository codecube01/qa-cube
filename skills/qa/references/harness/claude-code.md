# Claude Code

The reference harness: the engine was written in it, and everything below is what it does natively.

## Detect

The tool list has `AskUserQuestion` and a subagent tool with a `subagent_type` parameter — `Agent`, or `Task` in older versions. `0-session.md`:
`Harness: claude-code`.

## Launch a role

`Agent` with `subagent_type: "qa-analyst"` / `"qa-manual"` / `"qa-automator"` (a general subagent: `"general-purpose"`) — the plugin registers the three
roles from `agents/`, so the instruction is loaded as the subagent's system prompt and the prompt carries only
`Output language: <language>` as its first line, then the session folder and the brief. The subagent runs in
the background and its completion arrives as a notification on its own — wait for it, do nothing on its behalf, and arm no
`ScheduleWakeup` as a fallback: it re-fires the prompt it is given, which is the `/qa` command itself, and a second session starts on the
same folder. Precedent: a manager armed one while a reviewer ran and had to cancel it before it re-launched the preflight. In print mode
(`claude -p`) background subagents are stopped 10 minutes after the manager's last turn, mid-round: a headless session sets
`CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0`.

A launch that ends at once with an API authentication error (`403 … authentication_failed`, «Please run /login») is the account's
state, not the brief's: relaunch once with `model` set to another model — if that one runs, it is the account's access to the default model that failed —
and tell the user in one line that `/login` restores it (in a preflight run, on the card's `❗` line, since the executor cannot start
without it). Another launch on the same model learns nothing. Precedent: two catalogue reviewers died at their first call with that error; the
same brief on another model ran, and the executor launched after the user's `/login`.

## A long shell command

A command that may outlive one shell call starts with `run_in_background`; the harness's ceiling, the poll length and the precedent
are in one place: `../shell-pitfalls.md`, «A wait is a bounded poll in the FOREGROUND», its last rider.

## A round at a set time

`CronCreate` with `recurring: false` and the minute, hour, day of month and month all pinned in local time — a one-shot fires at the
next match, so with only the minute and hour pinned a round meant for three days ahead runs today — its prompt naming the round and its
brief (`../manual-brief.md`, «A round that resumes after a CALENDAR WAIT»). The schedule lives in this conversation only and fires only
while the session is idle: it dies with the conversation, so tell the user it must stay open until the moment, and schedule no
other long turn across it. `CronList` confirms it before the user steps away, and the next run it shows is the time the user is told.

## Continue a running executor

`SendMessage` to the same agent (by the id the launch returned): the executor keeps its context, and the
answer reaches it as its next turn. This is how a «Pause protocol» answer is returned (`manual-brief.md`).

## Ask the user

`AskUserQuestion`: up to four questions per call, two to four options each, the recommended option first with
«(Recommended)» in its label; the user can always type «Other». The dialog is drawn over the text printed in the same
turn, so a text the user must read before answering (a status list, a verdict) is not followed by `AskUserQuestion` in that
turn: the question goes as plain text at its end, or as the dialog in the next turn.

## Plugin root

Two directories above the «Base directory for this skill» Claude Code prints when it loads `/qa` (that line names
`<root>/skills/qa`): write that absolute path into each script command. `${CLAUDE_PLUGIN_ROOT}` may be used only after
`echo "${CLAUDE_PLUGIN_ROOT}"` has shown it set in this shell — an empty one turns the command into `python3 "/skills/…"`.
For an installed plugin the root is the install cache (`~/.claude/plugins/cache/qa-cube/qa-cube/<version>/`), never a clone.

## Transcripts

`~/.claude/projects/<project slug>/*.jsonl`, the executors' under `*/subagents/` — the default `--root` of
`transcripts.py`, so it is called without one.

## Hooks

Yes: `hooks/hooks.json` renames a `/qa <task>` session after the task number (`UserPromptSubmit` and a
`PreToolUse` on `Skill`, the latter only while the session has no title), and a `PostToolUse` on `Write|Edit|MultiEdit` runs `check_session.py --passport` over every
written `<session folder>/0-session.md` — a front block that disagrees with the Tasks line, or a `waiting` moment not
in the `YYYY-MM-DD HH:MM ±HH:MM` form, comes back to the agent as
the hook's feedback (exit 2 after the tool ran: the write has landed and is fixed by the next move, not refused).
Both use `jq`; without it they are skipped.

## Connecting an MCP server

`claude mcp list` shows what is connected; `claude mcp add <name> …` connects a server (the user runs it — `! <command>`
in the prompt puts its output into the session). New servers' tools appear from the next `claude` launch.

## Updating the installed engine

`claude plugin marketplace update qa-cube && claude plugin update qa-cube@qa-cube`; it applies after `claude` restarts. The new copy
lands in the directory named in `~/.claude/plugins/installed_plugins.json` (`installPath` of `qa-cube@qa-cube`).

## Updating the engine from a clone

An installed copy lives in the cache, and a path inside `~/.claude/plugins/` is an installation, never a clone.
After the edit and its bump (`../../SKILL.md`, step 7):
`claude plugin marketplace update qa-cube && claude plugin update qa-cube@qa-cube`; it applies from the next
`claude` launch. Which version is active: `~/.claude/plugins/installed_plugins.json`, `installPath` of
`qa-cube@qa-cube`.
