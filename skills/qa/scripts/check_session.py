#!/usr/bin/env python3
"""Mechanical checks over a session's own files: leaked secrets, broken tables, oversized cells.

    check_session.py <sessions>/2026-09-14_acme-412-coupon/3-manual-result.md
    check_session.py <sessions>/2026-09-14_acme-412-coupon/          # the whole folder
    check_session.py --max-cell 850 --min-sections 3 <file> …
    check_session.py --passport <sessions>/2026-09-14_acme-412-coupon/0-session.md   # the passport rule alone

Eight rules the engine states in prose and, until now, asked an agent to honour by eye:

- **no secret value goes into a session file.** The rule is repeated in four instructions because an
  instruction is the only thing that ever enforced it — and session folders are committed into the
  customer's repository and backed up off-site. A regex is not a guarantee either, but it is the kind
  of check that never gets tired on the ninth file of the round. A folder target scans the round's
  data files too (request logs, captured bodies, step scripts — `DATA_SUFFIXES`) for this rule alone,
  and a key counts quoted as well (`"secret": "…"`), since a logged request body is JSON.
- **a table survives being copied into the tracker.** Step 6 says it outright: every row carries the
  same number of `|` as the separator row. A stray bar inside a cell shifts the columns and the
  damage is invisible in a rendered preview — the row simply reads as if the author wrote it that way.
- **a finding's cell stays under ~850 characters.** Past the limit the tracker's reader stops reading
  and the customer sends the report back to be shortened.
- **a `📎 <file>` marker names a readable file that exists in the folder's `screenshots/`.** The
  executor saves a screenshot under the candidate's name and the manager renames it to the finding's
  id when the report assigns one; a marker left pointing at the old name sends whoever files the bug
  looking for an attachment that is not there. The file itself is read too: the browser tool returns a
  plain screenshot as a JPEG shrunk to its image budget, and with a `scale` below 1 the captions in it
  are a few pixels tall — a JPEG under `MIN_SHOT_WIDTH` is that, and an extension that lies about the
  format is caught on the way.
- **no two files of a session folder share a number.** The numbering runs across the folder and is
  never reset, and round 2+ takes its names from `session.py next-file`; a round that counted by
  hand named three files `8-…` once, and the folder's order of work was gone with it. Checked only
  when the target is a folder; `0-session.md` and `99-report.md` sit outside the numbering.
- **the passport's scope is data, not prose.** `0-session.md` opens with a front block — `scope:` the
  tasks the session tests, `related:` the ones it names and does not — and every task id on the Tasks
  line (the header's first item) sits in one of the two. Watchers and digests read the block; prose
  they had to guess from, and «a neighbour, not taken: used as a tool» read as scope until the guess
  learned that wording too. A `waiting` status is data the same way: what for in parentheses, and every
  clock time there a full moment, `YYYY-MM-DD HH:MM ±HH:MM` — a bare `12:00Z` gave the watcher no
  deadline. `--passport` runs this rule alone (the Claude Code hook on every write).
- **every scenario of the brief has a heading in the manual result.** The brief's scenario table is
  keyed by ids in its `#` column, and the executor's sections carry them (`## S3 — …`, `## S2b + S6 — …`).
  A result's closing tables are written last, from the executor's context, and cite every step even
  when the file lost the sections — a scripted insertion once cut five of nine and the file still
  read as well-formed. Matched against the brief of the same round (`*-manual-task<suffix>.md`).
- **every filed finding the brief names is answered in the manual result.** The brief lists what earlier
  sessions filed on the surfaces of the round; one the result never names was not looked at, and the
  round reads as complete. Only ids that open a row of the side-findings registry count, so
  requirement and task ids in the brief are not mistaken for findings; one known from a session's report alone
  is left to the reader.

And one list that is not a verdict: the lines of a manual result that ask a question. An executor
raises questions next to the observation that prompted them, and the closing «open questions» is
usually assembled from the brief — so a self-raised one stays behind mid-file, unanswered. The
manager reads the list against the closing section; the script cannot tell an answered one.

And a second one: cited PNGs that are almost one flat colour. A crop of a high-DPR frame comes back
blank while the full frame was fine, and the executor had looked at the full frame. A list, not a
verdict: an empty page is sometimes the finding.

Exit code 0 when nothing was found, 1 when something was. Every problem is printed as
`file:line: what`, so the output pastes straight into a result file.

Nothing here understands the project's language: section names, verdicts and headings are written in
whatever `language` the profile declares, so every check rests on structure and on identifiers the
engine never translates. What cannot be checked that way is not checked at all — a validator that
guesses at meaning would be worse than none, because it would be believed.
"""

from __future__ import annotations

import argparse
import re
import sys
import zlib
from pathlib import Path

MAX_CELL = 850
MIN_SECTIONS = 3

# --- secrets -------------------------------------------------------------------------------------

# The masked forms the engine mandates, plus the shapes a placeholder takes in practice. A value
# matching any of these is not a leak — it is the rule being followed.
MASKED = re.compile(
    r"""^(?:
        <[^>]*>            # <TOKEN>, <your password here>
      | \{\{[^}]*\}\}      # {{ token }}
      | \$\{?[A-Za-z_][A-Za-z0-9_]*\}?   # $TOKEN, ${TOKEN}
      | \*{3,}             # ***
      | x{3,}              # xxx
      | \.{3,}|…           # ...
      | (?:TODO|TBD|REDACTED|MASKED|HIDDEN|SECRET|CHANGEME|null|none|N/?A)
      | ['"](?:\s*)['"]    # empty string
    )$""",
    re.X | re.I,
)

# A value assigned to a secret-shaped key. The key list is deliberately short: every extra word costs
# a false positive on prose, and prose is what session files are mostly made of. A key may follow an
# underscore (`access_token`, `client_secret`): `\b` alone sees no word boundary there, and those are
# exactly the keys an OAuth request log carries.
ASSIGNED = re.compile(
    r"""(?P<key>(?:\b|(?<=_))(?:password|passwd|pwd|secret|token|api[_-]?key|access[_-]?key
        |private[_-]?key|authorization|credential)s?\b)
        \\?["']?\s*[:=]\s*   # a quoted key too: `"secret": "…"` in a JSON log, `\"secret\":\"…\"` in a body logged as a string
        (?P<value>\S+)""",
    re.X | re.I,
)

# What a credential VALUE looks like, as opposed to a word of prose. Both halves matter: the engine's
# own verdict vocabulary («pass», «fail») and sentences like «token: expired» are the exact shapes a
# looser rule fires on, and a check that cries wolf on correct work gets switched off within a week.
# Precedent: the first version flagged the phrase «a wall the executor cannot pass: signing a
# transfer» in the engine's own lesson catalogue.
CREDENTIAL_VALUE = re.compile(r"^[A-Za-z0-9._~+/=-]{8,}$")

# Shapes that are a secret whatever they are assigned to.
SHAPES: list[tuple[str, re.Pattern[str]]] = [
    ("a JWT", re.compile(r"\beyJ[A-Za-z0-9_-]{6,}\.[A-Za-z0-9_-]{6,}\.[A-Za-z0-9_-]{6,}")),
    ("a private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("an AWS access key id", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("a GitHub token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}")),
    ("a Slack token", re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}")),
    ("a bearer value", re.compile(r"\bBearer\s+(?!<)[A-Za-z0-9._~+/-]{16,}")),
    (
        "a one-time link (a magic link or an invite is a credential too)",
        re.compile(r"https?://\S*[?&](?:token|code|key|secret|invite|otp)=(?!<)[A-Za-z0-9._~+/-]{12,}", re.I),
    ),
]

def scan_secrets(lines: list[str]) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    for n, line in enumerate(lines, 1):
        for what, pattern in SHAPES:
            if pattern.search(line):
                out.append((n, f"looks like {what} — mask it and keep the value in the profile's `secrets` source"))
        for match in ASSIGNED.finditer(line):
            value = match.group("value").strip("`'\",;)]}\\")
            if MASKED.match(value) or value.startswith("<") or value.endswith(">"):
                continue
            if not CREDENTIAL_VALUE.match(value):
                continue
            if not (any(c.isdigit() for c in value) and any(c.isalpha() for c in value)):
                continue  # letters AND digits: prose is one or the other
            key = match.group("key")
            out.append(
                (n, f"`{key}` is followed by what looks like a real value — mask it (`{key}: <…>`) "
                    f"and reference the profile's `secrets` source instead")
            )
    # one problem per line is enough to act on; more is noise
    seen: set[int] = set()
    unique: list[tuple[int, str]] = []
    for n, message in out:
        if n in seen:
            continue
        seen.add(n)
        unique.append((n, message))
    return unique


# --- tables --------------------------------------------------------------------------------------

SEPARATOR = re.compile(r"^\|[\s:|\-]+\|?\s*$")


def split_cells(row: str) -> list[str]:
    """Cells of a markdown row, honouring `\\|` as an escaped bar (which does NOT break the table)."""
    parts = re.split(r"(?<!\\)\|", row.strip())
    if parts and parts[0].strip() == "":
        parts = parts[1:]
    if parts and parts[-1].strip() == "":
        parts = parts[:-1]
    return parts


def scan_tables(lines: list[str], max_cell: int) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    block: list[tuple[int, str]] = []
    fenced = False

    def flush(rows: list[tuple[int, str]]) -> None:
        sep = next((i for i, (_, text) in enumerate(rows) if SEPARATOR.match(text)), None)
        if sep is None:
            return  # a run of `|` lines that is not a table — a diagram, a quoted log
        width = len(split_cells(rows[sep][1]))
        for n, text in rows:
            if SEPARATOR.match(text):
                continue
            cells = split_cells(text)
            if len(cells) != width:
                out.append(
                    (n, f"the row has {len(cells)} cell(s) against the separator's {width} — "
                        f"an unescaped `|` inside a cell shifts the columns silently; write it as `\\|` or use a word")
                )
            for cell in cells:
                if len(cell.strip()) > max_cell:
                    out.append(
                        (n, f"a cell is {len(cell.strip())} characters, over the {max_cell} limit — "
                            f"the tracker's reader stops before the end; move the workings to the result file")
                    )
                    break

    for n, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        if line.strip().startswith("|"):
            block.append((n, line))
            continue
        if block:
            # text on the very next line is read as one more row of the table (or swallows its last row),
            # and the rendered table breaks — a blank line must separate them
            if line.strip() and any(SEPARATOR.match(text) for _, text in block):
                out.append(
                    (n, "a line of text right under a table — markdown glues it to the last row and the table "
                        "breaks when rendered; leave a blank line between them")
                )
            flush(block)
            block = []
    if block:
        flush(block)
    return out


# --- screenshots ---------------------------------------------------------------------------------

# A bare file name after the paperclip: the marker is language-neutral, and a plain «logo.png» in a
# finding about a broken image is the product's asset, not ours — so only the marker is resolved.
SCREENSHOT = re.compile(r"📎\s*`?([\w.-]+\.(?:png|jpe?g|webp))`?", re.I)

# A plain screenshot at `scale` 1 of a desktop viewport comes back 1200+ px wide; the ones taken at
# 0.5–0.7 came back 600–870, and their captions could not be read. A `zoom` is a lossless PNG at the
# display's pixel ratio (one or more pixels per CSS pixel) and is readable at any size, so only a JPEG is held to the width. Precedent: a round that
# switched to `scale` 0.5 against a tiled render kept it for every saved screenshot.
MIN_SHOT_WIDTH = 1000

EXTENSIONS = {"png": ("png",), "jpeg": ("jpg", "jpeg"), "webp": ("webp",)}


def image_info(path: Path) -> tuple[str, int] | None:
    """(format, width) from the file's own header — stdlib only, no PIL on a stock macOS."""
    try:
        data = path.read_bytes()
    except OSError:
        return None
    if data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) >= 24:
        return "png", int.from_bytes(data[16:20], "big")
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "webp", 0  # width varies by sub-format; the format is what is checked
    if data[:2] == b"\xff\xd8":
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            # SOF0–SOF15 carry the frame size; C4 (DHT), C8 (JPG) and CC (DAC) share the range and do not
            if 0xC0 <= marker <= 0xCF and marker not in (0xC4, 0xC8, 0xCC):
                return "jpeg", int.from_bytes(data[i + 7:i + 9], "big")
            if marker in (0x01, 0xFF) or 0xD0 <= marker <= 0xD9:
                i += 2 if marker != 0xFF else 1
                continue
            i += 2 + int.from_bytes(data[i + 2:i + 4], "big")
        return "jpeg", 0
    return None


# The share of non-zero bytes in a PNG's filtered pixel stream, each row's leading filter byte left out: a flat
# area filters to zeros, while the filter bytes alone put a narrow blank crop (1200 px) above a sparse wide screen.
# Flat files measured 0.000002 and below (0.00003 at 300x120), a page with one short line of text 0.00035.
BLANK_SHARE = 0.0001


def looks_blank(path: Path) -> bool:
    """A PNG that is almost one flat colour. Anything that does not decode is not judged."""
    try:
        data = path.read_bytes()
        if data[:8] != b"\x89PNG\r\n\x1a\n":
            return False
        i, stream = 8, b""
        while i + 8 <= len(data):
            size = int.from_bytes(data[i:i + 4], "big")
            if data[i + 4:i + 8] == b"IDAT":
                stream += data[i + 8:i + 8 + size]
            i += 12 + size
        raw = zlib.decompress(stream)
    except (OSError, zlib.error):
        return False
    height = int.from_bytes(data[20:24], "big")
    if not raw or not height or len(raw) % height:  # an interlaced file has no even rows
        return False
    filters = raw[::len(raw) // height]
    drawn = (len(raw) - raw.count(0)) - (height - filters.count(0))
    return drawn / len(raw) < BLANK_SHARE


def blank_notes(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    live = "\n".join(line for line in text.splitlines() if not line.lstrip().startswith(">"))
    shots = session_folder(path) / "screenshots"
    return [f"{path}: `{name}`" for name in sorted(set(SCREENSHOT.findall(live))) if looks_blank(shots / name)]


ISSUE_FOLDER = "bug-reports"


def session_folder(path: Path) -> Path:
    """The folder whose `screenshots/` a file's markers resolve against: issue files live one level down,
    in `bug-reports/`, and attach the session's own screenshots rather than copies of them."""
    return path.parent.parent if path.parent.name == ISSUE_FOLDER else path.parent


def scan_screenshots(lines: list[str], folder: Path) -> list[tuple[int, str]]:
    out: list[tuple[int, str]] = []
    for n, line in enumerate(lines, 1):
        if line.lstrip().startswith(">"):
            continue  # a quoted tracker comment (the raw source) names another session's screenshots
        for match in SCREENSHOT.finditer(line):
            name = match.group(1)
            path = folder / "screenshots" / name
            if not path.is_file():
                out.append(
                    (n, f"`📎 {name}` has no file in `screenshots/` — a candidate's screenshot is renamed "
                        f"to the finding's id when the id is assigned; `session.py shot` renames it and its markers together")
                )
                continue
            info = image_info(path)
            if info is None:
                continue  # an empty or unknown file: nothing to measure, and the marker itself resolves
            fmt, width = info
            if name.rsplit(".", 1)[-1].lower() not in EXTENSIONS[fmt]:
                out.append(
                    (n, f"`{name}` is a {fmt.upper()} under another extension — keep the extension the "
                        f"tool's file came with, and fix the marker")
                )
            if fmt == "jpeg" and 0 < width < MIN_SHOT_WIDTH:
                out.append(
                    (n, f"`{name}` is a JPEG {width} px wide — a screenshot shrunk past reading (a `scale` "
                        f"below 1); retake it as a `zoom` of the region with `save_to_disk` (a lossless PNG)")
                )
    return out


# --- scenarios against the brief ----------------------------------------------------------------

# An id in the brief's `#` column: a short prefix in any script, a number, an optional decimal part (a
# row inserted between two others, `1.5`), an optional letter — S3, B12, 7, S2b, 13.2. The template's
# placeholders (`N`, `N+1`) are not ids and are skipped.
SCENARIO_ID = re.compile(r"[^\W\d_]{0,3}\d+(?:\.\d+)?[^\W\d_]?")
DECIMAL_ID = re.compile(r"[^\W\d_]{0,3}\d+\.\d+[^\W\d_]?")
RANGE = re.compile(r"([^\W\d_]{0,3})(\d+)\s*[–-]\s*([^\W\d_]{0,3})(\d+)")
MANUAL_RESULT = re.compile(r"^\d+-manual-result(.*)\.md$")
# Executors stamp their headings with the time and the date; `(11:02–11:05)` read as a range would
# vouch for scenarios 2 to 11, so both are cut out before the words are taken.
CLOCK = re.compile(r"\d{4}-\d{2}-\d{2}(?:T[\d:.]+Z?)?|\d{1,2}:\d{2}(?::\d{2})?(?:\.\d+)?Z?")


def brief_scenario_ids(lines: list[str]) -> list[str]:
    """Ids of the brief's LAST table keyed by `#` with four columns or more. The template puts the
    scenarios last; a retest table of the previous round's verdicts and a hypotheses table come before
    it and are narrower in older briefs, which is how their ids are kept out."""
    tables: list[list[str]] = []
    current: list[str] | None = None
    for line in lines:
        s = line.strip()
        if s.startswith("|") and current is None and not SEPARATOR.match(s):
            cells = split_cells(s)
            if cells and cells[0].strip() == "#" and len(cells) >= 4:
                current = []
                tables.append(current)
            continue
        if current is not None and s.startswith("|"):
            if not SEPARATOR.match(s):
                cell = split_cells(s)[0].strip() if split_cells(s) else ""
                if SCENARIO_ID.fullmatch(cell):
                    current.append(cell)
            continue
        current = None
    return tables[-1] if tables else []


def heading_tokens(lines: list[str]) -> set[str]:
    """Every word of every heading, lowercased, with `S1–S4` unfolded — an id is found anywhere in the
    heading, because executors write it first (`## S3 — …`), after a word (`## Scenario 3`) or in
    brackets with the others run in the same pass."""
    tokens: set[str] = set()
    fenced = False
    for line in lines:
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if fenced or not re.match(r"^#{2,4} ", line):
            continue
        line = CLOCK.sub(" ", line)
        tokens.update(w.lower() for w in re.findall(r"[^\W_]+", line))
        # the word split above cuts `1.5` into `1` and `5`; a decimal id is taken whole as well
        tokens.update(w.lower() for w in DECIMAL_ID.findall(line))
        for pa, a, pb, b in RANGE.findall(line):
            if (not pb or pa.lower() == pb.lower()) and 0 < int(b) - int(a) <= 50:
                tokens.update(f"{pa}{k}".lower() for k in range(int(a), int(b) + 1))
    return tokens


def brief_of(path: Path) -> Path | None:
    """The brief a manual result answers, or None: not a manual result, or no brief of its round."""
    m = MANUAL_RESULT.match(path.name)
    if not m:
        return None
    briefs = sorted(path.parent.glob(f"*-manual-task{m.group(1)}.md"),
                    key=lambda b: int(b.name.split("-", 1)[0]) if b.name.split("-", 1)[0].isdigit() else 0)
    if not briefs:
        return None
    # the brief is the last one BEFORE the result: a suffix can repeat in one folder (an older round's third brief
    # `6-manual-task-3.md` next to round 3's `16-manual-task-3.md`), and the later brief belongs to a later result
    num = path.name.split("-", 1)[0]
    before = [b for b in briefs if num.isdigit() and b.name.split("-", 1)[0].isdigit()
              and int(b.name.split("-", 1)[0]) < int(num)]
    return (before or briefs)[-1]


def scan_scenarios(lines: list[str], path: Path) -> list[tuple[int, str]]:
    brief = brief_of(path)
    if brief is None:
        return []
    ids = brief_scenario_ids(brief.read_text(encoding="utf-8", errors="replace").splitlines())
    tokens = heading_tokens(lines)
    out: list[tuple[int, str]] = []
    for sid in ids:
        low = sid.lower()
        # S7 is also found as S7a / S7b: a scenario split into parts keeps its id with a letter; a brief that
        # numbers its rows bare (`| 3 |`, `| 0a |`, in any script) is answered by `## S3 — …` / `## S0a — …` just as well
        names = {low, f"s{low}"} if re.fullmatch(r"\d+[^\W\d_]?", low) else {low}
        if names & tokens or any(re.fullmatch(re.escape(n) + r"[^\W\d_]", t) for n in names for t in tokens):
            continue
        out.append(
            (1, f"scenario {sid} of {brief.name} has no heading — the section is missing (send it back while the "
                f"executor's context is alive) or it ran inside another (that heading names every id it ran)")
        )
    return out


# --- findings already filed, against the brief ----------------------------------------------------

REGISTRY = "side-findings.md"
# A finding's id as projects shape them, in any script: a short prefix, an optional hyphen and letter, a number —
# `API-7`, `B14`, `A-S15`.
FINDING_ID = re.compile(r"(?<![\w-])[^\W\d_]{1,5}-?[^\W\d_]?\d+(?![\w-])")
# `B14–B17`, `API-7…API-9`, `B14–17`; a bare hyphen needs the prefix repeated, since a hyphen
# and a number after an id is how a second screenshot of it is named.
FINDING_RANGE = re.compile(r"(?<![\w-])([^\W\d_]{1,5}-?[^\W\d_]?)(\d+)(?:\s*[–…-]\s*\1|[–…])(\d+)(?![\w-])")


def finding_ids(text: str) -> list[str]:
    """Every id-shaped token in order of appearance, a range unfolded."""
    found = FINDING_ID.findall(text)
    for prefix, a, b in FINDING_RANGE.findall(text):
        if 0 < int(b) - int(a) <= 50:
            found += [f"{prefix}{k}" for k in range(int(a), int(b) + 1)]
    return list(dict.fromkeys(found))


def registry_ids(path: Path) -> set[str]:
    """Ids ASSIGNED in the side-findings registry: the one that OPENS a row's first cell with a letter in it (a
    date or a row number may stand before it). An id further on in the cell is a mention — the task the finding is
    linked to. The registry lies in the sessions' root, next to the session folder or one level above a month archive."""
    folder = path.resolve().parent  # a bare file name has no parents to climb
    for root in (folder.parent, folder.parent.parent):
        registry = root / REGISTRY
        if registry.is_file():
            rows = [split_cells(line.strip()) for line in registry.read_text(encoding="utf-8", errors="replace").splitlines()
                    if line.strip().startswith("|")]
            named = [next((c for c in cells if re.search(r"[^\W\d_]", c)), "") for cells in rows]
            return {m.group(0) for cell in named if (m := FINDING_ID.match(cell.lstrip(" *`~[")))}
    return set()


def scan_filed(lines: list[str], path: Path) -> list[tuple[int, str]]:
    """Every registered finding the brief names is named in the result."""
    brief = brief_of(path)
    if brief is None:
        return []
    text = brief.read_text(encoding="utf-8", errors="replace")
    # a scenario may be numbered like a finding (`B1`); its own heading is `scan_scenarios`' business
    registered = registry_ids(path) - set(brief_scenario_ids(text.splitlines()))
    answered = set(finding_ids("\n".join(lines)))
    missing = [i for i in finding_ids(text) if i in registered and i not in answered]
    if not missing:
        return []
    return [(1, f"filed findings {brief.name} names and this file never does: {', '.join(missing)} — one line each: "
                f"reproduces / fixed / not looked at, and why")]


# --- what the round did not cover ------------------------------------------------------------------
#
# Over a hundred-odd field sessions a third of the user's «finish what is uncovered» requests named rows the
# session could have closed without them. So every row says who is needed, in an English code word whatever
# the report's language, and a report with a `self` row is not ready to be delivered.

UNCOVERED = re.compile(r"^##\s+(?:\d+[.)]\s*)?(?:not covered|(?:что\s+)?не\s*покрыт\w*)\b", re.I)
ITEM = re.compile(r"^(?:[-*]|\d+[.)])\s")
WHO_WORD = re.compile(r"`(self|user|external)`")


def scan_uncovered(lines: list[str]) -> list[tuple[int, str]]:
    """Every row of the report's «Not covered» section names who it waits for, and none waits for the session.
    A `self` cell is refused under any heading: the heading may be written in a language this pattern does not know."""
    out: list[tuple[int, str]] = []
    inside = fenced = False
    for n, raw in enumerate(lines, 1):
        line = raw.strip()
        if line.startswith("```"):
            fenced = not fenced
        if fenced:
            continue
        if re.match(r"^##?\s", line):
            inside = bool(UNCOVERED.match(line))
            continue
        if line.startswith("|"):
            if SEPARATOR.match(line) or (n < len(lines) and SEPARATOR.match(lines[n].strip())):
                continue  # the separator and the table's header
            cells = [c.strip("` *") for c in split_cells(line)]
            # inside the section a mark opens its cell («`user` — a yes to one paid call»); elsewhere it is the whole cell
            opening = [m for c in split_cells(line) if (m := WHO_WORD.match(c.strip("* ")))]
            marks = {m.group(1) for m in opening if inside or m.end() == len(m.string)}
            empty = sum(bool(re.search(r"\w", c)) for c in cells) < 2
        elif ITEM.match(line):
            marks, empty = set(WHO_WORD.findall(line)), False
        else:
            continue
        if "self" in marks and (inside or line.startswith("|")):
            out.append((n, "a `self` row in «Not covered» — the session can close it, so run it before delivering"))
        elif inside and not marks and not empty:
            out.append((n, "a «Not covered» row without `user` or `external` — say who it waits for (a row nobody but the "
                           "session is needed for is run, not listed; nothing uncovered is plain prose, no row)"))
    return out


# --- questions raised mid-file -------------------------------------------------------------------


def scan_questions(lines: list[str]) -> list[tuple[int, str]]:
    """Lines that ask something, outside code and URLs — a list for the manager, not a verdict."""
    out: list[tuple[int, str]] = []
    fenced = False
    for n, line in enumerate(lines, 1):
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        prose = re.sub(r"https?://\S+", "", re.sub(r"`[^`]*`", "", line))
        if "?" in prose:
            text = " ".join(line.split())
            out.append((n, text if len(text) <= 120 else text[:117] + "…"))
    return out


# --- the passport's front block ------------------------------------------------------------------
#
# Which tasks a session tests used to live in one prose line, and every reader outside the engine — a
# queue dashboard, a digest — parsed that prose. Each new turn of phrase was a new wrong answer: «a
# neighbour, not taken into scope, used as a tool» read as scope, because the parser knew «not in
# scope» and not «in scope: not taken». Precedent: a watcher showed a task the user had explicitly
# declined as part of another session's bundle; its exclusion rules had grown by ten precedents and
# missed the eleventh. So the scope is written as data, and the prose line is checked against it: an
# id the line names is either tested (`scope`) or named and left out (`related`) — the manager
# decides which at the moment of writing it, not a reader's regex afterwards. The qa-day digest reads the same block
# (`skills/qa-day/scripts/qa_day.py`, `parse_passport`) — a change to its format edits both.

PASSPORT = "0-session.md"
REPORT = "99-report.md"
SESSION_FOLDER = re.compile(r"^\d{4}-\d{2}-\d{2}_")
PASSPORT_SCHEMA = "1"
FRONT_KEYS = ("qa-session", "scope", "related")
# A task id as trackers shape them: `ACME-412`, or `<project path>#<number>` — `service#456`.
TASK_ID = re.compile(r"^[A-Za-z][\w./-]*?[-#]\d+$")
ID_PREFIX = re.compile(r"^(.*?)[-#]\d+$")
FLOW_LIST = re.compile(r"^\[(.*)\]$")
LINKED_ID = re.compile(r"\[\s*([A-Za-z][\w./-]*?[-#]\d+)\s*\]\(")
HEADER_ITEM = re.compile(r"^[-*]\s+\*\*")
FRONT_HINT = ("open the file with the front block of `templates/0-session.md`: `---` / `qa-session: 1` / "
              "`scope: [<ids the session tests>]` / `related: [<ids it names and does not test>]` / `---`")
# A `waiting` status (`references/session-folder.md`, «A `waiting` round»): watchers read its moment out of the
# parentheses, and the engine gives the moment ONE form. Matched by the value, not the caption — the header's
# captions are in the session's language, the status keywords are not. Precedent: `waiting (… due 12:00:30Z, the
# executor resumes at 12:02Z …)` — no date, seconds, `Z`: the watcher showed no deadline, and with the caption
# unread the card sat among «session open, agent idle» instead of «waiting for an event».
WAITING = re.compile(r"^[-*]\s+\*\*[^*]+\*\*:?\s*[`*_]*waiting(?![^\W_])(.*)$", re.I)
MOMENT = re.compile(r"\d{4}-\d{2}-\d{2} \d{2}:\d{2} [+-]\d{2}:\d{2}(?![\d:])")
WAITING_CLOCK = re.compile(r"(?<![\d:])(?:\d{4}-\d{2}-\d{2}[ T])?\d{1,2}:\d{2}(?::\d{2})?(?:\s?(?:Z|UTC|GMT|[+-]\d{2}:?\d{2}))?")


def front_block(lines: list[str]) -> tuple[dict[str, tuple[int, str]], int] | None:
    """The `---`-fenced block on the file's first line: {key: (line number, raw value)} and the index of
    the first line after it. None when the file does not open with one, or never closes it."""
    if not lines or lines[0].strip() != "---":
        return None
    for end in range(1, len(lines)):
        if lines[end].strip() == "---":
            fields: dict[str, tuple[int, str]] = {}
            for n in range(1, end):
                key, _, value = lines[n].partition(":")
                if key.strip():
                    fields[key.strip()] = (n + 1, value.strip())
            return fields, end + 1
    return None


def id_list(raw: str) -> list[str] | None:
    """`[ACME-1, service#456]` → the ids; `[]` → []; anything else → None."""
    m = FLOW_LIST.match(raw)
    if not m:
        return None
    return [item.strip() for item in m.group(1).split(",") if item.strip()]


def tasks_item(lines: list[str], start: int) -> tuple[int, str] | None:
    """The header's first `- **…:**` item — the Tasks line, matched by position because its caption is
    in the session's language — with its indented continuation lines, and its line number."""
    for i in range(start, len(lines)):
        if lines[i].startswith("## "):
            return None
        if HEADER_ITEM.match(lines[i]):
            parts = [lines[i]]
            for nxt in lines[i + 1:]:
                if not nxt.strip() or not nxt[:1].isspace() or HEADER_ITEM.match(nxt.lstrip()):
                    break
                parts.append(nxt.strip())
            return i + 1, " ".join(parts)
    return None


def named_ids(item: str, prefixes: set[str]) -> set[str]:
    """The task ids the Tasks line names: every id written as a link's text, and every bare id under a
    prefix the block already uses. A bare token of an unknown prefix may be a requirement marker
    (`FR-1`, `AC-2`), so it is not counted; a path segment (`/browse/ACME-1/`) is a link's target."""
    found = {hit.upper() for hit in LINKED_ID.findall(item)}
    for prefix in prefixes:
        pattern = rf"(?<![\w./#-]){re.escape(prefix)}[-#]\d+(?!\w)"
        found |= {hit.upper() for hit in re.findall(pattern, item, re.I)}
    return found


def scan_waiting(lines: list[str], start: int) -> list[tuple[int, str]]:
    """The header's `waiting` status: what for in parentheses, every clock time in them a full moment."""
    for i in range(start, len(lines)):
        if lines[i].startswith("## "):
            return []
        m = WAITING.match(lines[i])
        if not m:
            continue
        text = m.group(1)
        for nxt in lines[i + 1:]:  # an indented continuation is the same item
            if not nxt.strip() or not nxt[:1].isspace() or HEADER_ITEM.match(nxt.lstrip()):
                break
            text += " " + nxt.strip()
        if "(" not in text:
            return [(i + 1, "`waiting` without `(<what for>)` — the parentheses say what the round waits for "
                            "(`references/session-folder.md`, «A `waiting` round»)")]
        loose = [hit.strip() for hit in WAITING_CLOCK.findall(MOMENT.sub(" ", text))]
        if loose:
            return [(i + 1, f"`waiting`: {', '.join(f'`{t}`' for t in loose)} is not a moment watchers can read — "
                            f"write it as `YYYY-MM-DD HH:MM ±HH:MM` (`2026-12-07 21:00 +03:00`): the date always, "
                            f"minutes without seconds, the offset as ±HH:MM")]
        return []
    return []


def scan_passport(lines: list[str]) -> list[tuple[int, str]]:
    block = front_block(lines)
    if block is None:
        return [(1, f"no front block — {FRONT_HINT}; watchers and digests read the session's tasks from it")]
    fields, body_at = block
    out: list[tuple[int, str]] = scan_waiting(lines, body_at)
    for key in fields:
        if key not in FRONT_KEYS:
            out.append((fields[key][0], f"front block: unknown key `{key}` — the schema has {', '.join(FRONT_KEYS)}"))
    missing = [k for k in FRONT_KEYS if k not in fields]
    if missing:
        out.append((1, f"front block: no {', '.join(f'`{k}`' for k in missing)} — {FRONT_HINT}"))
    if "qa-session" in fields and fields["qa-session"][1] != PASSPORT_SCHEMA:
        out.append((fields["qa-session"][0], f"front block: `qa-session: {fields['qa-session'][1]}` — "
                                             f"this engine writes schema {PASSPORT_SCHEMA}"))
    declared: dict[str, set[str]] = {}
    for key in ("scope", "related"):
        if key not in fields:
            continue
        n, raw = fields[key]
        ids = id_list(raw)
        if ids is None:
            out.append((n, f"front block: `{key}` is not a one-line list — `{key}: [ACME-1, ACME-2]`, `[]` when empty"))
            continue
        for bad in [i for i in ids if not TASK_ID.match(i)]:
            out.append((n, f"front block: `{bad}` in `{key}` is not a task id (`ACME-412`, `service#456`)"))
        declared[key] = {i.upper() for i in ids if TASK_ID.match(i)}
    if "scope" in fields and id_list(fields["scope"][1]) == []:
        out.append((fields["scope"][0], "front block: `scope` is empty — the session tests at least its main task"))
    both = declared.get("scope", set()) & declared.get("related", set())
    for task in sorted(both):
        out.append((fields["related"][0], f"front block: {task} is in both `scope` and `related` — one of them"))

    item = tasks_item(lines, body_at)
    if item is not None and declared:
        known = declared.get("scope", set()) | declared.get("related", set())
        prefixes = {m.group(1) for task in known if (m := ID_PREFIX.match(task))}
        for task in sorted(named_ids(item[1], prefixes) - known):
            out.append((item[0], f"{task} is named on the Tasks line and sits in neither `scope` nor `related` — "
                                 f"tested in this session → `scope`; named but not tested (a tool, context, a "
                                 f"neighbour the user declined) → `related`"))
    return out


# --- structure -----------------------------------------------------------------------------------


def scan_structure(lines: list[str], min_sections: int) -> list[tuple[int, str]]:
    """Section COUNT only. The engine names the sections in the project's language, so matching a
    caption would break every non-English project — and a check that fires on correct work is worse
    than no check at all."""
    fenced = False
    sections = 0
    for line in lines:
        if line.strip().startswith("```"):
            fenced = not fenced
            continue
        if not fenced and line.startswith("## "):
            sections += 1
    if sections < min_sections:
        return [(1, f"{sections} section(s) of the {min_sections} the file scheme expects — "
                    f"a result carries «Summary», «Product findings» and «Executor retro» at the very least")]
    return []


# --- driver --------------------------------------------------------------------------------------


def check_file(path: Path, max_cell: int, min_sections: int) -> list[str]:
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        return [f"{path}: cannot read — {exc}"]
    # The section-count rule describes a RESULT file; plans, briefs, retros and the report have
    # their own templates and legitimately carry fewer sections. Pointed at a whole session folder
    # the check would fire on every one of them, so it is scoped by the file scheme's own naming —
    # `*-manual-result*.md`, `*-automator-result*.md` — which is English by construction and does
    # not depend on the session's language.
    sections_needed = min_sections if "result" in path.stem.lower() else 0
    problems = (scan_secrets(lines) + scan_tables(lines, max_cell) + scan_structure(lines, sections_needed)
                + scan_screenshots(lines, session_folder(path)) + scan_scenarios(lines, path)
                + scan_filed(lines, path))
    if path.name == REPORT:
        problems += scan_uncovered(lines)
    if path.name == PASSPORT and SESSION_FOLDER.match(path.parent.name):  # not the engine's own template
        problems += scan_passport(lines)
    return [f"{path}:{n}: {message}" for n, message in sorted(problems)]


def check_passport(path: Path) -> list[str]:
    """The passport rule alone, for the hook that runs on every write of a passport: the file is
    mid-round there, and the other rules have their own moment (the result, the report)."""
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        return [f"{path}: cannot read — {exc}"]
    return [f"{path}:{n}: {message}" for n, message in sorted(scan_passport(lines))]


def question_notes(path: Path) -> list[str]:
    if not MANUAL_RESULT.match(path.name):
        return []
    lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    return [f"{path}:{n}: {text}" for n, text in scan_questions(lines)]


NUMBERED = re.compile(r"^(\d+)-.+\.md$")
OUTSIDE_NUMBERING = {0, 99}


def scan_folder(folder: Path) -> list[str]:
    """Two files of one session folder carrying the same number."""
    by_number: dict[int, list[str]] = {}
    for p in sorted(folder.iterdir()):
        m = NUMBERED.match(p.name)
        if m and p.is_file() and int(m.group(1)) not in OUTSIDE_NUMBERING:
            by_number.setdefault(int(m.group(1)), []).append(p.name)
    return [f"{folder}: files {', '.join(names)} share the number {n} — the numbering runs across the "
            f"folder; name round-2+ files with `session.py next-file`, one call per file"
            for n, names in sorted(by_number.items()) if len(names) > 1]


# What a round writes beside its markdown: request logs, captured bodies, step scripts. Only the
# secrets scan applies to them — a request body logged whole carries the credential it sent even when
# the response was masked. Precedent: a helper masked `secret` in responses but logged the webhook
# subscription's request body as sent; the folder check read only `*.md` and passed. A served bundle
# saved for dating the build is not the round's own text and is skipped by size.
DATA_SUFFIXES = {".json", ".jsonl", ".txt", ".log", ".csv", ".py", ".js", ".sh"}
DATA_MAX_BYTES = 1_000_000


def check_data_file(path: Path) -> list[str]:
    try:
        lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
    except OSError as exc:
        return [f"{path}: cannot read — {exc}"]
    return [f"{path}:{n}: {message}" for n, message in scan_secrets(lines)]


def collect_data(targets: list[str]) -> list[Path]:
    out: list[Path] = []
    for target in targets:
        path = Path(target).expanduser()
        if path.is_dir():
            out.extend(sorted(p for p in path.rglob("*") if p.is_file() and p.suffix in DATA_SUFFIXES
                              and "__pycache__" not in p.parts and p.stat().st_size <= DATA_MAX_BYTES))
    return out


def collect(targets: list[str]) -> list[Path]:
    out: list[Path] = []
    for target in targets:
        path = Path(target).expanduser()
        if path.is_dir():
            out.extend(sorted(p for p in path.rglob("*.md") if p.is_file()))
        elif path.is_file():
            out.append(path)
        else:
            print(f"note: {path} is neither a file nor a directory — skipped")
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Mechanical checks over a qa-cube session's files.")
    parser.add_argument("targets", nargs="+", help="markdown files, or a session folder (its data files scanned for secrets alone)")
    parser.add_argument("--max-cell", type=int, default=MAX_CELL, help=f"table cell limit (default {MAX_CELL})")
    parser.add_argument("--min-sections", type=int, default=MIN_SECTIONS, help=f"default {MIN_SECTIONS}")
    parser.add_argument("--no-structure", action="store_true", help="skip the section-count check")
    parser.add_argument("--passport", action="store_true",
                        help="only the passport rule (front block, `waiting` moment), over each given 0-session.md")
    args = parser.parse_args()

    if args.passport:
        found = [p for t in args.targets for p in check_passport(Path(t).expanduser())]
        for problem in found:
            print(f"  · {problem}")
        return 1 if found else 0

    files = collect(args.targets)
    data_files = collect_data(args.targets)  # a logs folder holds no markdown and is still scanned
    if not files and not data_files:
        print("note: nothing to check")
        return 0

    problems: list[str] = []
    notes: list[str] = []
    blank: list[str] = []
    for target in args.targets:
        if Path(target).expanduser().is_dir():
            problems.extend(scan_folder(Path(target).expanduser()))
    for path in files:
        problems.extend(check_file(path, args.max_cell, 0 if args.no_structure else args.min_sections))
        notes.extend(question_notes(path))
        blank.extend(blank_notes(path))
    for path in data_files:
        problems.extend(check_data_file(path))
    files = files + data_files

    if notes:
        print("Questions raised in the file — each one answered, or carried into the closing open questions?\n")
        for note in notes:
            print(f"  ? {note}")
        print()
    if blank:
        print("Cited screenshots that are almost one flat colour — open each; blank is evidence only where blank is the finding:\n")
        for note in blank:
            print(f"  ? {note}")
        print()
    if not problems:
        print(f"ok: {len(files)} file(s) checked, nothing found")
        return 0
    print(f"✘ {len(problems)} problem(s) in {len(files)} file(s):\n")
    for problem in problems:
        print(f"  · {problem}")
    print("\nSecrets: mask the value and reference the profile's `secrets` source — session folders are")
    print("committed and backed up. Tables: they get copied into the tracker whole.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
