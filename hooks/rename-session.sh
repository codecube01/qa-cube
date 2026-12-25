#!/usr/bin/env bash
# A hook that renames the session after the task number taken from /qa's arguments. Two launch
# paths mean two events:
#  - UserPromptSubmit (no matcher): the user typed «/qa …» or «/qa-cube:qa …» as a slash
#    command — the skill is injected into the context without invoking the Skill tool, so
#    PreToolUse does not fire here and we catch the prompt directly;
#  - PreToolUse (matcher: Skill): Claude invoked the qa skill through the tool (e.g. from the
#    phrase «test task X»). This path names only a session that has no title yet: Claude also
#    re-invokes the skill mid-session (reloading the text after a compaction, opening a new round)
#    with free-form args, and the last number of «continues at step 4» or «round 2» is not a task.
#    A typed «/qa …» renames always: that is the user's own word, e.g. a new task in the same session.
set -euo pipefail

# The hook runs on EVERY prompt (UserPromptSubmit has no matcher) and the «is this /qa?»
# test below is made with jq — so without jq the script dies at the first parse, before the
# early exit, and every ordinary message in every project earns a «jq: command not found».
# jq is stock on recent macOS but is missing from older ones and from slim linux images, so
# its absence turns into a silent no-op: no session rename, nothing else affected.
command -v jq >/dev/null 2>&1 || exit 0

input=$(cat)
event=$(jq -r '.hook_event_name // empty' <<<"$input")

if [ "$event" = "UserPromptSubmit" ]; then
  prompt=$(jq -r '.prompt // empty' <<<"$input")
  case "$prompt" in
    /qa|/qa\ *) args="${prompt#/qa}" ;;
    /qa-cube:qa|/qa-cube:qa\ *) args="${prompt#/qa-cube:qa}" ;;
    *) exit 0 ;;
  esac
else
  skill=$(jq -r '.tool_input.skill // empty' <<<"$input")
  case "$skill" in qa|qa-cube:qa) ;; *) exit 0 ;; esac
  args=$(jq -r '.tool_input.args // empty' <<<"$input")
  # A title already set (by this hook or by /rename) stays. Claude Code's own automatic titles
  # are `ai-title` lines and do not count.
  transcript=$(jq -r '.transcript_path // empty' <<<"$input")
  if [ -n "$transcript" ] && [ -f "$transcript" ] && grep -q '^{"type":"custom-title"' "$transcript"; then
    exit 0
  fi
fi

# Priority: a link to a work item / issue → a browse/<KEY>-<num> link → the #<num> form → the first
# <KEY>-<num> → the last number. The key goes before the last number because a comment typed after the
# task («recheck B198, B199») ends in numbers of its own.
# Requirement labels (AC-7, FR-1) have the key's shape and are never the task.
# stageN is dropped in advance («ACME-449 on stage3» ≠ task 3); the last number rather than the
# first, because in a URL like .../group/team/project/-/work_items/676 the first number is the «2» in the group name.
args_clean=$(sed -E 's/stage[0-9]+//g' <<<"$args")
num=$(grep -oE '(work_items|issues)/[0-9]+' <<<"$args_clean" | grep -oE '[0-9]+' | head -1 || true)
[ -n "$num" ] || num=$(grep -oE 'browse/[A-Z][A-Z0-9_]*-[0-9]+' <<<"$args_clean" | head -1 | grep -oE '[0-9]+$' || true)
[ -n "$num" ] || num=$(grep -oE '#[0-9]+' <<<"$args_clean" | head -1 | tr -d '#' || true)
[ -n "$num" ] || num=$(grep -oE '[A-Z][A-Z0-9_]*-[0-9]+' <<<"$args_clean" | grep -vE '^(AC|FR|NFR|US)-' | head -1 | grep -oE '[0-9]+$' || true)
[ -n "$num" ] || num=$(grep -oE '[0-9]+' <<<"$args_clean" | tail -1 || true)
[ -n "$num" ] || exit 0

sid=$(jq -r '.session_id // empty' <<<"$input")
transcript=$(jq -r '.transcript_path // empty' <<<"$input")
[ -n "$transcript" ] || exit 0

line=$(printf '{"type":"custom-title","customTitle":"%s","sessionId":"%s"}' "$num" "$sid")
if [ -f "$transcript" ]; then
  printf '%s\n' "$line" >> "$transcript"
else
  # /qa is the first prompt of a fresh session: the transcript file does not exist yet, it
  # appears only after this hook finishes. Wait for it in the background and append the title
  # once it shows up.
  nohup bash -c '
    for _ in $(seq 1 120); do
      [ -f "$1" ] && { printf "%s\n" "$2" >> "$1"; exit 0; }
      sleep 1
    done
  ' _ "$transcript" "$line" >/dev/null 2>&1 &
fi

echo "{\"systemMessage\": \"Session renamed: $num\"}"
