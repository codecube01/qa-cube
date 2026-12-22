#!/usr/bin/env python3
"""Mechanical checks of an edit to the engine's own text — the part of a review that needs no judgment.

Most engine edits are made by the retro of a session running in another project, straight into an engine
clone, and the review that follows kept finding the same mechanical slips: a version bumped with no line in
CHANGELOG.md, an entry added to a catalogue with its «Contents» group left untouched, a count in the text
(«read seven ways», «all three still pay») that no longer matches its list. This module catches those, so the
review is left with what only a reader sees — a duplicate, a wrong address, a second precedent patched onto an
entry (the corpus holds dozens of legitimate riders with their own, so that one stays with the reviewer).

Four kinds of check:

* **counts** are read off the text as it stands, so they hold in CI on a clean tree too;
* **budgets** are too: the size of every file an agent reads whole (see BUDGETS);
* **pointers** too: every «`file.md`, «Title»» between engine files lands on a heading or a bold lead sentence;
* **ratchets** compare the working tree with HEAD — «this edit made it worse». The catalogues are not 1:1
  with their indexes (a family is one index line), so a check of the whole text would either fail on the
  corpus or say nothing; a ratchet says exactly «the edit you are making». On a clean tree (CI) they are
  silent by construction.

validate-plugin.py calls `problems(ROOT)`; the functions below are pure and tested in
tests/test_check_engine_edits.py.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

NUMBERS = {w: i for i, w in enumerate(
    "zero one two three four five six seven eight nine ten eleven twelve".split())}
_NUM = "|".join(NUMBERS)

# What an edit to these paths changes is what an installed copy runs, so it needs a patch bump.
ENGINE_PATHS = ("skills/", "agents/", "hooks/", "PROFILE-CONTRACT.md")
CATALOGUES = "skills/*/references/*.md"
AGENTS = "agents/*.md"
# The harness and browser adapters: the engine's body names an action by its role («launch the role»,
# «ask the user»), and the adapter of the harness or the browser tool says how. A heading missing from one
# adapter is a question that harness cannot answer — and the engine sends every session there.
ADAPTERS = "skills/*/references/*/*.md"
HARNESS_QUESTIONS = ("## Detect", "## Launch a role", "## Continue a running executor", "## Ask the user",
                     "## Plugin root", "## Transcripts", "## Hooks", "## Connecting an MCP server",
                     "## Updating the installed engine", "## Updating the engine from a clone")
# Words that name one harness's tools. Outside the adapters (and the harness's own wiring) they make the
# engine Claude Code's alone: a Codex session reads «launch `Agent`» and has no such tool.
HARNESS_TOKENS = ("subagent_type", "AskUserQuestion", "SendMessage", "CLAUDE_PLUGIN_ROOT", "claude plugin", "claude mcp", "~/.claude/")
HARNESS_ALLOWED = ("skills/qa/references/harness/", "hooks/", "skills/qa/scripts/", "skills/qa-day/scripts/")
BROWSER_QUESTIONS = ("## Install", "## Preflight", "## Connect and pick the tab", "## Page scripts and their budget",
                     "## Screenshots", "## Network", "## Known failures")

# Characters, not lines (rewrapping moves lines; tokens are what is paid, ~4 characters each). A catalogue is
# read whole at its step and an agent's instruction at every launch, so every entry a retro adds is paid in
# every session, including the ones where it never applies — and the corpus had only ever grown. Each budget
# is the file's size when the budget was set plus ~10% room; past it, the edit makes room instead of growing.
# Lower a number when its file shrinks, so the room does not come back. SKILL.md has its own budget in
# validate-plugin.py.
BUDGETS = {
    "skills/qa/references/planning.md": 286_165,  # its index carries the rules (~21k) since 0.18.19; +10% at 0.19.42 (215k full), 0.19.154 (236k full) and 0.19.225 (260k full)
    "skills/qa/references/manual-brief.md": 204_975,  # its index carries the rules since 0.18.23; +10% at 0.19.105 (154k full), 0.19.156 (169k full) and 0.19.225 (186k full)
    "skills/qa/references/report.md": 114_950,  # its index carries the rules since 0.18.23; +10% at 0.19.105 (95k full) and at 0.19.225 (104k full)
    "skills/qa/references/browser-techniques.md": 47_915,  # lowered after the tool-specific entries left for browser/ (33.3k); +10% at 0.19.42, 0.19.105 and 0.19.225 (43.5k full)
    # the default budget, full at 0.19.42 — +10% each
    "skills/qa/references/automation.md": 19_965,  # +10% more at 0.19.105 (16.5k full) and at 0.19.225 (18.1k full)
    "skills/qa/references/session-folder.md": 21_960,  # +10% at 0.19.155 (16.5k full), the `waiting` status; +10% at 0.19.157 (18.1k full), the passport's front block; +10% at 0.19.225 (19.9k full)
    "skills/qa/references/executor.md": 18_150,  # +10% more at 0.19.225 (16.5k full)
    "skills/qa/references/shell-pitfalls.md": 16_500,  # the default budget, full at 0.19.225 — +10%
    "skills/qa/references/browser/playwriter.md": 21_960,  # +10% more at 0.19.105 (16.5k full), 0.19.156 (18.1k full) and 0.19.225 (19.9k full)
    "agents/qa-manual.md": 27_500,  # lowered after the 0.18.25 audit (22.7k), so the room does not come back; +10% at 0.19.225 (24.9k full)
}
DEFAULT_BUDGET = 15_000


# --- the text as it stands --------------------------------------------------------------------------

def _paragraphs(text: str) -> list[str]:
    return re.split(r"\n[ \t]*\n", text)


def _entries(paragraph: str) -> int:
    """Catalogue entries in a paragraph: one that opens with bold or italic, or each top-level list item
    that does (consecutive items sit in one paragraph)."""
    items = len(re.findall(r"^- \*", paragraph, re.M))
    return items or int(bool(re.match(r"\s*\*", paragraph)))


def _is_heading(paragraph: str) -> bool:
    return paragraph.lstrip().startswith("#")


def _unquoted(text: str) -> str:
    """A count inside «…» is an example being quoted, not a count of the text around it."""
    return re.sub(r"«[^»\n]*»", "«»", text)


def count_problems(text: str, rel: str) -> list[str]:
    """Counts written in words that must match what they count."""
    out: list[str] = []
    for lineno, line in enumerate(text.splitlines(), 1):
        line = _unquoted(line)
        # «one probe, read eight ways: a · b · c»
        # (a comma list wraps across lines and is not counted; the «·» index lines are one line each)
        for m in re.finditer(rf"\b({_NUM})\s+ways:\s+([^\n]+)", line):
            if " · " not in m.group(2):
                continue
            items = len(m.group(2).split(" · "))
            if items != NUMBERS[m.group(1)]:
                out.append(f"{rel}:{lineno}: «{m.group(1)} ways» lists {items} item(s)")

    paras = _paragraphs(text)
    for i, para in enumerate(paras):
        lineno = text[: text.find(para)].count("\n") + 1
        # «The eight entries below» — the entries up to the next heading
        for m in re.finditer(rf"\b[Tt]he ({_NUM}) entries below\b", _unquoted(para)):
            n = 0
            for nxt in paras[i + 1:]:
                if _is_heading(nxt):
                    break
                n += _entries(nxt)
            if n != NUMBERS[m.group(1)]:
                out.append(f"{rel}:{lineno}: «the {m.group(1)} entries below» — {n} entries follow")
        # «all four still pay» — the items of the nearest list above
        for m in re.finditer(rf"\ball ({_NUM}) still\b", _unquoted(para)):
            n = 0
            for prev in reversed(paras[:i]):
                items = re.findall(r"^- ", prev, re.M)
                if items:
                    n += len(items)
                elif n:
                    break
            if n != NUMBERS[m.group(1)]:
                out.append(f"{rel}:{lineno}: «all {m.group(1)} still» — the list above has {n} item(s)")
    return out


RULES_INDEX = "Every line below is the rule"


def index_rule_problems(text: str, rel: str) -> list[str]:
    """In a catalogue whose «Contents» says its lines are the rules, every index line carries an arrow: a trigger, then what to do.
    A line without one is a shape named without its rule — the reading the rules index exists to make unnecessary."""
    m = re.search(r"^## Contents\n(.*?)^## ", text, re.S | re.M)
    if not m or RULES_INDEX not in m.group(1):
        return []
    out = []
    start = text[: m.start(1)].count("\n") + 1
    for i, line in enumerate(m.group(1).splitlines(), start):
        if line.startswith("- ") and "→" not in line:
            out.append(f"{rel}:{i}: an index line without «→» — the Contents of this catalogue are the rules: trigger → what the plan does")
    return out


def budget_problems(text: str, rel: str) -> list[str]:
    """A catalogue or an agent instruction over its size budget."""
    budget = BUDGETS.get(rel, DEFAULT_BUDGET)
    if len(text) <= budget:
        return []
    return [f"{rel}: {len(text)} characters (budget {budget}, ~{budget // 4000}k tokens) — make room in the "
            f"same edit: fold entries that share a mechanism into one family (step 7 of skills/qa/SKILL.md), "
            f"merge a second precedent into the first; the budget moves only by a deliberate commit in the "
            f"engine's repository, never by a retro"]


def adapter_problems(root: Path) -> list[str]:
    """Every harness adapter (its README aside) and every browser adapter answers all of its questions, as headings."""
    out = []
    for kind, questions in (("harness", HARNESS_QUESTIONS), ("browser", BROWSER_QUESTIONS)):
        for path in sorted(root.glob(f"skills/qa/references/{kind}/*.md")):
            if path.name == "README.md":
                continue
            headings = set(path.read_text().splitlines())
            rel = str(path.relative_to(root))
            out += [f"{rel}: missing heading «{q}» — every {kind} adapter answers it, even if only with "
                    f"«not available here» and the fallback" for q in questions if q not in headings]
    return out


def browser_value_problems(root: Path) -> list[str]:
    """Every value the contract allows for `browser` (but `none`) has its adapter, `browser/<value>.md`.
    The value IS the adapter's name: the engine sends a browser round to that file, and a missing one is a round with no limits read."""
    m = re.search(r"^browser:\s*([\w-]+)\s*(?:#\s*(.*))?$", (root / "PROFILE-CONTRACT.md").read_text(), re.M)
    if not m:
        return ["PROFILE-CONTRACT.md: no `browser:` line in the Capabilities block"]
    values = {m.group(1), *(v.strip() for v in (m.group(2) or "").split("|"))} - {"none", ""}
    return [f"PROFILE-CONTRACT.md: `browser: {v}` has no adapter skills/qa/references/browser/{v}.md"
            for v in sorted(values) if not (root / f"skills/qa/references/browser/{v}.md").is_file()]


def harness_leak_problems(root: Path) -> list[str]:
    """No engine file outside the adapters names a harness's own tool; the adapter says it instead."""
    out = []
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root).as_posix()
        if not path.is_file() or not rel.startswith(ENGINE_PATHS) or rel.startswith(HARNESS_ALLOWED):
            continue
        for i, line in enumerate(path.read_text(errors="replace").splitlines(), 1):
            out += [f"{rel}:{i}: names «{t.strip()}» — say it through the harness adapter "
                    f"(skills/qa/references/harness/)" for t in HARNESS_TOKENS if t in line]
    return out


POINTER = re.compile(r"`(?:\.\./)*(?:skills/qa/)?(?:references/|templates/)?([a-z0-9-]+\.md)`,?\s+(?:sections?\s+)?«([^»]+)»")
QUOTES = str.maketrans("", "", "«»\"“”")


def _plain(text: str) -> str:
    """Markup and line wrapping are not the title: drop bold markers and quotes, collapse whitespace, ignore case."""
    return re.sub(r"\s+", " ", text.replace("**", "")).strip().lower().translate(QUOTES)


def pointer_titles(text: str) -> list[str]:
    """What a pointer may land on: a heading, or an entry's bold lead sentence — an italic rider is not one."""
    heads = [re.sub(r"^#+\s*", "", line) for line in text.splitlines() if line.startswith("#")]
    return [_plain(t) for t in heads + re.findall(r"\*\*(.+?)\*\*", text, flags=re.S)]


def unresolved_pointers(text: str, targets: dict[str, str]) -> list[str]:
    """Every «`file.md`, «Title»» pointer into an engine file whose title is no heading or bold lead of that file."""
    bad = []
    for name, title in POINTER.findall(re.sub(r"\s+", " ", text)):
        if name not in targets:
            continue  # a project's profile subfile or a file outside the engine
        if not any(_plain(title) in t for t in pointer_titles(targets[name])):
            bad.append(f"{name} «{title}»")
    return bad


def pointer_problems(root: Path) -> list[str]:
    files = sorted([*root.glob("skills/qa/**/*.md"), *root.glob(AGENTS)])
    targets = {p.name: p.read_text() for p in files}
    return [f"{p.relative_to(root)}: pointer to {bad} lands on no heading or bold lead sentence — name the "
            f"entry's bold head (an italic rider is not a target)"
            for p in files for bad in unresolved_pointers(p.read_text(), targets)]


# --- ratchets: the edit against HEAD ----------------------------------------------------------------

def _sections(text: str) -> dict[str, str]:
    """`## Name` → its body; the «Contents» section is split off by the caller."""
    parts = re.split(r"^## (.+)$", text, flags=re.M)
    return {parts[i].strip(): parts[i + 1] for i in range(1, len(parts), 2)}


def _index_groups(contents: str) -> dict[str, str]:
    """A «Contents» block's `**Group**` headings → their lines; no groups → one group named «»."""
    parts = re.split(r"^\*\*(.+?)\*\*$", contents, flags=re.M)
    if len(parts) == 1:
        return {"": contents}
    return {parts[i].strip(): parts[i + 1] for i in range(1, len(parts), 2)}


def index_problems(old: str, new: str, rel: str) -> list[str]:
    """A section that gained an entry must touch its index group (the whole index, where it has none).

    Not «one index line per entry»: a shape added to a family is one more `·` item inside a line that is
    already there. But an index that did not change at all while its section grew is always a miss.
    """
    old_s, new_s = _sections(old), _sections(new)
    if "Contents" not in new_s:
        return []
    old_idx = _index_groups(old_s.get("Contents", ""))
    new_idx = _index_groups(new_s["Contents"])
    out = []
    for name, body in new_s.items():
        if name == "Contents":
            continue
        grew = sum(map(_entries, _paragraphs(body))) - sum(map(_entries, _paragraphs(old_s.get(name, ""))))
        if grew <= 0:
            continue
        group = name if name in new_idx else ("" if "" in new_idx else None)
        if group is None:
            continue  # a section the index does not list at all — not this check's business
        if new_idx[group] == old_idx.get(group):
            where = f"its «{name}» group" if group else "it"
            out.append(f"{rel}: section «{name}» gained {grew} entr{'y' if grew == 1 else 'ies'}, "
                       f"but the «Contents» index does not mention {where} — add the index line")
    return out


def version_problems(changed: list[str], old_version: str | None, new_version: str | None,
                     changelog_changed: bool) -> list[str]:
    out = []
    if old_version is None:
        return out
    # bytecode an import leaves beside a script is no edit (CI imports check_session.py before this runs)
    engine = [p for p in changed if p.startswith(ENGINE_PATHS) and "__pycache__/" not in p and not p.endswith(".pyc")]
    if engine and new_version == old_version:
        out.append(f"the engine changed ({', '.join(engine[:3])}{'…' if len(engine) > 3 else ''}) but "
                   f".claude-plugin/plugin.json is still {old_version} — bump the patch version, or the "
                   f"edit never reaches an installed copy")
    if new_version != old_version and not changelog_changed:
        out.append(f"the version moved {old_version} → {new_version} but CHANGELOG.md is untouched — "
                   f"add a 2–3 line entry under [Unreleased]")
    return out


# A version section is a release: the release commit renames [Unreleased] to the version plugin.json
# holds at that moment. A section added under any other number is a patch bump dressed as a release —
# it never gets a tag and splits [Unreleased]. Precedent: three retros in a row each opened their own
# dated section for their patch version instead of adding their lines under [Unreleased].
SECTION = re.compile(r"^## \[(\d+\.\d+\.\d+)\]", re.M)


def changelog_section_problems(old: str, new: str, version: str | None) -> list[str]:
    added = [v for v in SECTION.findall(new) if v not in set(SECTION.findall(old))]
    return [f"CHANGELOG.md: section [{v}] added, but plugin.json is {version} — a version section is opened "
            f"only by a release; put its lines under [Unreleased]" for v in added if v != version]


# --- wiring -----------------------------------------------------------------------------------------

def _git(root: Path, *args: str) -> str | None:
    try:
        return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                              check=True).stdout
    except (subprocess.CalledProcessError, FileNotFoundError):
        return None


def _head(root: Path, rel: str) -> str:
    return _git(root, "show", f"HEAD:{rel}") or ""


def problems(root: Path) -> list[str]:
    out: list[str] = []
    for path in sorted(root.glob(CATALOGUES)):
        out += count_problems(path.read_text(), str(path.relative_to(root)))
    for path in sorted([*root.glob(CATALOGUES), *root.glob(ADAPTERS), *root.glob(AGENTS)]):
        out += budget_problems(path.read_text(), str(path.relative_to(root)))
    out += adapter_problems(root)
    out += harness_leak_problems(root)
    out += browser_value_problems(root)
    out += pointer_problems(root)
    for path in sorted(root.glob(CATALOGUES)):
        out += index_rule_problems(path.read_text(), str(path.relative_to(root)))

    if _git(root, "rev-parse", "--verify", "-q", "HEAD") is None:
        return out  # no git, or no commit yet — nothing to ratchet against
    changed = (_git(root, "diff", "--name-only", "HEAD") or "").split()
    changed += (_git(root, "ls-files", "--others", "--exclude-standard") or "").split()
    if not changed:
        return out

    for rel in changed:
        path = root / rel
        if not path.is_file() or path.suffix != ".md":
            continue
        new, old = path.read_text(), _head(root, rel)
        if path.match(CATALOGUES):
            out += index_problems(old, new, rel)

    def version(text: str) -> str | None:
        try:
            return json.loads(text).get("version")
        except (json.JSONDecodeError, AttributeError):
            return None

    plugin = root / ".claude-plugin/plugin.json"
    new_version = version(plugin.read_text()) if plugin.exists() else None
    out += version_problems(changed, version(_head(root, ".claude-plugin/plugin.json")), new_version,
                            "CHANGELOG.md" in changed)
    changelog = root / "CHANGELOG.md"
    if "CHANGELOG.md" in changed and changelog.exists():
        out += changelog_section_problems(_head(root, "CHANGELOG.md"), changelog.read_text(), new_version)
    return out


if __name__ == "__main__":
    import sys
    found = problems(Path(__file__).resolve().parents[2])
    for p in found:
        print(f"  · {p}")
    sys.exit(1 if found else 0)
