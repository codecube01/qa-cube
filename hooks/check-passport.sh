#!/usr/bin/env bash
# A PostToolUse hook on Write/Edit/MultiEdit: after every write of a session's `0-session.md` it runs
# the passport rule of `check_session.py --passport` (the front block, the `waiting` moment) and, on a
# problem, hands it back to the agent
# (exit 2: stderr goes to the model, which fixes the block in its next move). The rule lives in the
# script, so a harness without hooks gets the same check from the script by hand.
#
# Only a passport inside a session folder (`<YYYY-MM-DD>_<slug>/0-session.md`) is checked: the
# engine's own `templates/0-session.md` carries placeholders by design.
set -euo pipefail

# Without jq or python3 the check is skipped silently: the hook fires on every write in every
# project, and a missing tool must not turn each of them into an error.
command -v jq >/dev/null 2>&1 || exit 0
command -v python3 >/dev/null 2>&1 || exit 0

file=$(jq -r '.tool_input.file_path // empty')
[ -n "$file" ] || exit 0
case "$file" in
  */0-session.md) ;;
  *) exit 0 ;;
esac
folder=$(basename "$(dirname "$file")")
[[ "$folder" =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}_ ]] || exit 0
[ -f "$file" ] || exit 0

root="${CLAUDE_PLUGIN_ROOT:-$(cd "$(dirname "$0")/.." && pwd)}"
if ! out=$(python3 "$root/skills/qa/scripts/check_session.py" --passport "$file" 2>&1); then
  {
    echo 'The session passport breaks a rule watchers read it by (the front block, the `waiting` moment) — fix it now:'
    echo "$out"
  } >&2
  exit 2
fi
exit 0
