"""Tests for skills/qa/scripts/check_session.py.

A checker over somebody else's writing has two ways to fail, and only one of them is visible. It can
miss a leaked token — and nobody finds out until the repository is shared. Or it can fire on correct
work — and then it is switched off within a week, which costs both checks at once.

So the cases come in pairs: what must be caught, and what must stay quiet. The quiet half is the
bigger one on purpose — session files are mostly prose, written in the project's own language, and
prose is where a secret-shaped regex goes wrong.

Run: python3 -m unittest discover -s tests
"""

from __future__ import annotations

import importlib.util
import os
import tempfile
import unittest
import zlib
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SCRIPT = REPO / "skills" / "qa" / "scripts" / "check_session.py"

_spec = importlib.util.spec_from_file_location("check_session", SCRIPT)
check_session = importlib.util.module_from_spec(_spec)
assert _spec.loader is not None
_spec.loader.exec_module(check_session)


def secrets(text: str) -> list[str]:
    return [m for _, m in check_session.scan_secrets(text.splitlines())]


def tables(text: str, max_cell: int = 850) -> list[str]:
    return [m for _, m in check_session.scan_tables(text.splitlines(), max_cell)]


# --- secrets: what must be caught -----------------------------------------------------------------


class SecretsCaughtTest(unittest.TestCase):
    def test_a_password_with_a_real_looking_value(self):
        self.assertTrue(secrets("password: hunter2xyz\n"))

    def test_a_bearer_header(self):
        self.assertTrue(secrets("Authorization: Bearer abcdefghijklmnop0123456789\n"))

    def test_a_jwt_anywhere_in_the_line(self):
        jwt = "eyJhbGciOi.eyJzdWIiOjEyMw.SflKxwRJSMeK"
        self.assertTrue(secrets(f"the response carried {jwt} in the body\n"))

    def test_a_private_key_block(self):
        self.assertTrue(secrets("-----BEGIN RSA PRIVATE KEY-----\n"))

    def test_a_cloud_key_id(self):
        self.assertTrue(secrets("AKIAIOSFODNN7EXAMPLE\n"))

    def test_a_forge_token(self):
        self.assertTrue(secrets("ghp_16CharactersAndThenSomeMore0123\n"))

    def test_a_one_time_link_is_a_credential_too(self):
        """Even one the executor requested themselves — the engine says so in as many words."""
        self.assertTrue(secrets("Invite: https://shop.example.com/join?token=Ab3xY9kLmN0pQr5s\n"))

    def test_one_line_yields_one_problem_not_four(self):
        line = "password: hunter2xyz token: Ab3xY9kLmN0pQr5s\n"
        self.assertEqual(len(secrets(line)), 1)

    def test_a_quoted_key_in_a_logged_json_body(self):
        """A request log is JSON: the key arrives in quotes and the value is followed by `}`."""
        self.assertTrue(secrets('{"url": "https://hook.example.com", "secret": "Ab3xY9kLmN0pQr5s"}\n'))

    def test_a_key_inside_a_body_logged_as_an_escaped_string(self):
        """A response body logged as a JSON string escapes its quotes: `\\"access_key\\":\\"…\\"`."""
        value = "bWMt" + "MDFhQWxwaGFCZXRh0123"
        self.assertTrue(secrets('{"body": "{\\"access_key\\":\\"' + value + '\\"}"}\n'))

    def test_an_underscore_prefixed_key_in_an_oauth_log(self):
        """`\\b` sees no boundary between `_` and a letter: `access_token` slipped past the key list."""
        value = "Ab3xY9" + "kLmN0pQr5s"
        for key in ("access_token", "refresh_token", "id_token", "client_secret"):
            with self.subTest(key=key):
                self.assertTrue(secrets(f'{{"{key}": "{value}"}}\n'))

    def test_a_key_with_a_suffix_stays_quiet(self):
        self.assertEqual(secrets('{"token_type": "bearer_long_word", "password_set": "yes_it_is_set"}\n'), [])


# --- secrets: what must stay quiet ----------------------------------------------------------------


class SecretsQuietTest(unittest.TestCase):
    def test_the_masked_forms_the_engine_mandates(self):
        text = (
            "Authorization: <TOKEN>\n"
            "password: ***\n"
            "api_key: $ACME_API_KEY\n"
            "token: ${SHOP_TOKEN}\n"
            "secret: TODO\n"
            "password: <your password here>\n"
        )
        self.assertEqual(secrets(text), [])

    def test_prose_that_merely_uses_the_words(self):
        """The shape a looser rule fires on — and the engine's own verdict vocabulary lives here."""
        text = (
            "a wall the executor cannot pass: signing a transfer\n"
            "token: expired\n"
            "FR-2 — verdict: pass\n"
            "the password field is required\n"
            "credentials: the profile's secrets source\n"
        )
        self.assertEqual(secrets(text), [])

    def test_a_value_of_letters_only_is_not_treated_as_a_credential(self):
        """A deliberate trade: letters-and-digits is the shape of a token, and demanding less would
        put every «token: missing» in the report."""
        self.assertEqual(secrets("token: missingvalue\n"), [])

    def test_a_short_value_is_not_a_credential(self):
        self.assertEqual(secrets("pwd: 12ab\n"), [])


# --- tables ---------------------------------------------------------------------------------------


GOOD_TABLE = """| № | Requirement | Description |
|---|---|---|
| B-1 | FR-2 | the total is wrong |
| B-2 | FR-3 | fine |
"""


class TableTest(unittest.TestCase):
    def test_a_well_formed_table_is_quiet(self):
        self.assertEqual(tables(GOOD_TABLE), [])

    def test_an_unescaped_bar_inside_a_cell_is_caught(self):
        """The damage is invisible in a rendered preview — the row just reads as written."""
        broken = GOOD_TABLE.replace("the total is wrong", "the columns ID | Name | Status are swapped")
        found = tables(broken)
        self.assertEqual(len(found), 1)
        self.assertIn("5 cell(s) against the separator's 3", found[0])

    def test_text_glued_under_a_table_is_caught(self):
        """No blank line: the renderer folds the paragraph into the table and the table breaks."""
        found = tables(GOOD_TABLE.rstrip("\n") + "\nThe id B-4 was not issued.\n")
        self.assertEqual(len(found), 1)
        self.assertIn("right under a table", found[0])
        self.assertEqual(tables(GOOD_TABLE.rstrip("\n") + "\n\nThe id B-4 was not issued.\n"), [])

    def test_an_escaped_bar_is_allowed(self):
        ok = GOOD_TABLE.replace("the total is wrong", r"the columns ID \| Name are swapped")
        self.assertEqual(tables(ok), [])

    def test_an_oversized_cell_is_caught_once_per_row(self):
        big = GOOD_TABLE.replace("the total is wrong", "x" * 900)
        found = tables(big)
        self.assertEqual(len(found), 1)
        self.assertIn("over the 850 limit", found[0])

    def test_the_limit_is_configurable(self):
        text = GOOD_TABLE.replace("the total is wrong", "x" * 100)
        self.assertEqual(tables(text, max_cell=850), [])
        self.assertTrue(tables(text, max_cell=50))

    def test_bars_inside_a_fenced_block_are_not_a_table(self):
        """A quoted log or a tracker comment often holds `|` — and neither is a table."""
        text = "```\n| not | a | table |\n| at | all\n```\n"
        self.assertEqual(tables(text), [])

    def test_a_run_of_bar_lines_without_a_separator_is_left_alone(self):
        self.assertEqual(tables("| just | some | bars |\n| and | more | bars |\n"), [])


# --- structure --------------------------------------------------------------------------------------


class StructureTest(unittest.TestCase):
    def test_too_few_sections_is_reported(self):
        found = check_session.scan_structure("# R\n\n## Summary\n".splitlines(), 3)
        self.assertEqual(len(found), 1)
        self.assertIn("1 section(s)", found[0][1])

    def test_sections_in_any_language_count(self):
        """Nothing here matches a caption: the files are written in the project's language."""
        text = "# Результат\n\n## Итог\n\n## Находки по продукту\n\n## Ретро исполнителя\n"
        self.assertEqual(check_session.scan_structure(text.splitlines(), 3), [])

    def test_headings_inside_a_fence_do_not_count(self):
        text = "# R\n\n## Summary\n\n```\n## not a heading\n## nor this\n```\n"
        self.assertEqual(len(check_session.scan_structure(text.splitlines(), 3)), 1)


# --- screenshots ------------------------------------------------------------------------------------


class ScreenshotTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        (self.dir / "screenshots").mkdir()
        (self.dir / "screenshots" / "ACME-12.png").write_bytes(b"")

    def shots(self, text: str) -> list[str]:
        return [m for _, m in check_session.scan_screenshots(text.splitlines(), self.dir)]

    def test_a_marker_whose_file_exists_is_quiet(self):
        self.assertEqual(self.shots("| **ACME-12 · Major** | FR-1 | broken *Tech.: 📎 ACME-12.png* |\n"), [])

    def test_a_marker_left_on_the_candidate_name_is_caught(self):
        """The rename at id assignment is the step that gets forgotten."""
        found = self.shots("*Tech.: 📎 c3.png*\n")
        self.assertEqual(len(found), 1)
        self.assertIn("c3.png", found[0])

    def test_an_issue_file_resolves_against_the_session_screenshots(self):
        (self.dir / "bug-reports").mkdir()
        issue = self.dir / "bug-reports" / "issue-ACME-12.md"
        issue.write_text("**Environment:** stage, 📎 ACME-12.png\n", encoding="utf-8")
        self.assertEqual(check_session.session_folder(issue), self.dir)
        self.assertEqual(check_session.check_file(issue, 1000, 0), [])
        issue.write_text("**Environment:** stage, 📎 ACME-13.png\n", encoding="utf-8")
        self.assertTrue(check_session.check_file(issue, 1000, 0))

    def test_a_marker_in_backticks_is_resolved_too(self):
        self.assertEqual(self.shots("📎 `ACME-12.png`\n"), [])
        self.assertTrue(self.shots("📎 `ACME-13.png`\n"))

    def test_quoted_marker_is_not_checked(self):
        # a tracker comment quoted verbatim into the raw source names screenshots of another session
        self.assertEqual(self.shots("  > | F-5 · Minor | text _📎 F-5.png_ |\n"), [])

    def test_an_image_named_without_the_marker_is_the_product_s_not_ours(self):
        self.assertEqual(self.shots("the page requests logo.png and gets a 404\n"), [])

    def test_a_placeholder_in_a_template_is_quiet(self):
        self.assertEqual(self.shots("*Tech.: …, 📎 <ID>.png*\n"), [])

    # Headers only: the checker reads the size from them and never decodes the picture.
    @staticmethod
    def png(width: int) -> bytes:
        return b"\x89PNG\r\n\x1a\n" + b"\x00\x00\x00\x0dIHDR" + width.to_bytes(4, "big") + (500).to_bytes(4, "big")

    @staticmethod
    def jpeg(width: int) -> bytes:
        app0 = b"\xff\xe0\x00\x10JFIF\x00" + b"\x00" * 9  # a segment before the frame, as the tool writes it
        sof0 = b"\xff\xc0\x00\x11\x08" + (500).to_bytes(2, "big") + width.to_bytes(2, "big") + b"\x03" + b"\x00" * 9
        return b"\xff\xd8" + app0 + sof0 + b"\xff\xd9"

    def put(self, name: str, data: bytes) -> None:
        (self.dir / "screenshots" / name).write_bytes(data)

    def test_a_jpeg_shrunk_by_scale_is_caught(self):
        """The tool's plain screenshot at `scale` 0.6: 739 px wide, captions five pixels tall."""
        self.put("c1.jpg", self.jpeg(739))
        found = self.shots("📎 c1.jpg\n")
        self.assertEqual(len(found), 1)
        self.assertIn("739", found[0])
        self.assertIn("zoom", found[0])

    def test_a_jpeg_at_full_scale_is_quiet(self):
        self.put("c1.jpg", self.jpeg(1232))
        self.assertEqual(self.shots("📎 c1.jpg\n"), [])

    def test_a_small_zoom_is_quiet(self):
        """A `zoom` is a lossless PNG of a region — narrow, and readable."""
        self.put("c1.png", self.png(314))
        self.assertEqual(self.shots("📎 c1.png\n"), [])

    def test_a_jpeg_named_png_is_caught(self):
        self.put("c1.png", self.jpeg(1232))
        found = self.shots("📎 c1.png\n")
        self.assertEqual(len(found), 1)
        self.assertIn("JPEG under another extension", found[0])

    def test_jpg_and_jpeg_are_one_format(self):
        self.put("c1.jpeg", self.jpeg(1232))
        self.assertEqual(self.shots("📎 c1.jpeg\n"), [])

    @staticmethod
    def picture(rows: list[bytes], row_filter: int = 0) -> bytes:
        def chunk(kind: bytes, body: bytes) -> bytes:
            return len(body).to_bytes(4, "big") + kind + body + b"\x00" * 4  # the checksum is not read
        stream = zlib.compress(b"".join(bytes([row_filter]) + row for row in rows))
        half = len(stream) // 2  # an encoder may split the stream over several chunks
        header = (len(rows[0]) // 3).to_bytes(4, "big") + len(rows).to_bytes(4, "big") + b"\x08\x02\x00\x00\x00"
        return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", stream[:half]) + chunk(b"IDAT", stream[half:])

    def test_a_blank_crop_is_listed_and_a_drawn_one_is_not(self):
        self.put("c1.png", self.picture([b"\x00" * 3000] * 50))
        self.put("c2.png", self.picture([b"\x00" * 2900 + b"\x7f" * 100] * 50))
        result = self.dir / "3-manual-result.md"
        result.write_text("- c1 📎 c1.png\n- c2 📎 c2.png\n> quoted 📎 c1.png\n", encoding="utf-8")
        self.assertEqual([n.rsplit(" ", 1)[-1] for n in check_session.blank_notes(result)], ["`c1.png`"])

    def test_the_filter_byte_of_each_row_does_not_hide_a_narrow_blank_crop(self):
        """Real encoders filter every row (Up = 2): on 1200 px those bytes alone are 0.00028 of the stream."""
        self.put("c1.png", self.picture([b"\x00" * 3600] * 50, row_filter=2))
        self.assertTrue(check_session.looks_blank(self.dir / "screenshots" / "c1.png"))

    def test_a_file_that_does_not_decode_is_not_judged(self):
        self.put("c1.png", self.png(314))
        self.assertFalse(check_session.looks_blank(self.dir / "screenshots" / "c1.png"))
        self.assertFalse(check_session.looks_blank(self.dir / "screenshots" / "missing.png"))


# --- the driver ---------------------------------------------------------------------------------


class DriverTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)

    def write(self, name: str, text: str) -> Path:
        path = self.dir / name
        path.write_text(text, encoding="utf-8")
        return path

    def test_a_clean_file_produces_no_problems(self):
        path = self.write("ok.md", "# R\n\n## A\n\n## B\n\n## C\n" + GOOD_TABLE)
        self.assertEqual(check_session.check_file(path, 850, 3), [])

    def test_problems_are_printed_as_file_line_message(self):
        path = self.write("bad.md", "# R\n\n## A\n\n## B\n\n## C\n\npassword: hunter2xyz\n")
        found = check_session.check_file(path, 850, 3)
        self.assertEqual(len(found), 1)
        self.assertTrue(found[0].startswith(f"{path}:9:"))

    def test_a_folder_target_collects_markdown_only(self):
        self.write("a.md", "# a\n")
        self.write("b.md", "# b\n")
        (self.dir / "notes.txt").write_text("password: hunter2xyz\n", encoding="utf-8")
        collected = check_session.collect([str(self.dir)])
        self.assertEqual(sorted(p.name for p in collected), ["a.md", "b.md"])

    def test_a_folder_target_scans_the_round_s_data_files_for_secrets(self):
        logs = self.dir / "logs"
        logs.mkdir()
        (logs / "requests.jsonl").write_text('{"secret": "Ab3xY9kLmN0pQr5s"}\n', encoding="utf-8")
        (logs / "big.js").write_text("x" * (check_session.DATA_MAX_BYTES + 1), encoding="utf-8")
        (logs / "shot.png").write_bytes(b"\x89PNG")
        collected = check_session.collect_data([str(self.dir)])
        self.assertEqual([p.name for p in collected], ["requests.jsonl"])
        self.assertTrue(check_session.check_data_file(collected[0]))

    def test_a_missing_target_is_skipped_not_fatal(self):
        self.assertEqual(check_session.collect([str(self.dir / "nope.md")]), [])

    def test_structure_is_only_required_of_a_result_file(self):
        """Plans, briefs, retros and the report have templates of their own and legitimately carry
        fewer sections — pointed at a whole session folder, the rule would fire on every one."""
        plan = self.write("1-plan.md", "# Plan\n\n## Scenarios\n")
        self.assertEqual(check_session.check_file(plan, 850, 3), [])
        result = self.write("3-manual-result.md", "# Result\n\n## Scenarios\n")
        self.assertTrue(check_session.check_file(result, 850, 3))
        self.assertEqual(check_session.check_file(result, 850, 0), [])


class FolderNumberingTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        for name in ("0-session.md", "1-plan.md", "2-manual-task.md", "3-manual-result.md", "7-retro.md", "99-report.md"):
            (self.dir / name).write_text("# x\n", encoding="utf-8")

    def test_a_round_that_counted_by_hand_is_caught(self):
        for name in ("8-plan-2.md", "8-manual-task-2.md", "8-manual-result-2.md"):
            (self.dir / name).write_text("# x\n", encoding="utf-8")
        found = check_session.scan_folder(self.dir)
        self.assertEqual(len(found), 1)
        self.assertIn("share the number 8", found[0])
        self.assertIn("next-file", found[0])

    def test_a_round_numbered_by_the_script_is_quiet(self):
        for name in ("8-plan-2.md", "9-manual-task-2.md", "10-manual-result-2.md"):
            (self.dir / name).write_text("# x\n", encoding="utf-8")
        self.assertEqual(check_session.scan_folder(self.dir), [])

    def test_the_meta_file_and_the_report_sit_outside_the_numbering(self):
        self.assertEqual(check_session.scan_folder(self.dir), [])

    def test_screenshots_and_issue_files_are_not_numbered_files(self):
        (self.dir / "screenshots").mkdir()
        (self.dir / "issue-B12.md").write_text("# x\n", encoding="utf-8")
        self.assertEqual(check_session.scan_folder(self.dir), [])


BRIEF = """# Brief

## Retest

| # | Requirement | Round 1 | What got in the way |
|---|---|---|---|
| R1 | the total is rounded | pass | — |

## Scenarios

| # | Scenario | Expected effect | Fixture | Identity |
|---|---|---|---|---|
| 0 | the refuting check | confirmed | — | qa-1 |
| S1 | the coupon applies once | the total drops once | cart A | qa-1 |
| S2 | a second apply is refused | 409, the total unchanged | cart A | qa-1 |
| S3 | the coupon on an empty cart | refused | cart B | qa-1 |
| N | <scenario> | <effect> | <fixture> | <who> |
"""


class ScenarioHeadingsTest(unittest.TestCase):
    """Scenario ids are identifiers, so the match is language-neutral; the quiet cases are the ways
    executors actually write headings."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        (self.dir / "2-manual-task.md").write_text(BRIEF, encoding="utf-8")

    def missing(self, result: str, name: str = "3-manual-result.md") -> list[str]:
        path = self.dir / name
        path.write_text(result, encoding="utf-8")
        found = check_session.scan_scenarios(result.splitlines(), path)
        return [m.split()[1] for _, m in found]

    def test_the_brief_s_scenario_table_is_the_last_one_keyed_by_hash(self):
        self.assertEqual(check_session.brief_scenario_ids(BRIEF.splitlines()), ["0", "S1", "S2", "S3"])

    def test_a_result_cut_after_its_first_sections_is_caught(self):
        result = "## 0. Fingerprint\n\n## S1 — applies once — pass\n\n## Summary\n"
        self.assertEqual(self.missing(result), ["S2", "S3"])

    def test_every_id_in_a_heading_of_its_own_is_quiet(self):
        result = "## 0. Fingerprint\n## S1 — once\n## S2. twice\n## Сценарий S3 — пустая корзина\n"
        self.assertEqual(self.missing(result), [])

    def test_ids_run_together_in_one_heading_are_quiet(self):
        result = "## 0 — fingerprint\n## S1 + S2 (one cart) — pass\n### S3 (inside the same pass)\n"
        self.assertEqual(self.missing(result), [])

    def test_a_range_in_a_heading_is_unfolded(self):
        result = "## 0. Fingerprint (12:01–12:03)\n## S1–S3. The coupon\n"
        self.assertEqual(self.missing(result), [])

    def test_a_scenario_split_into_parts_keeps_its_id(self):
        result = "## 0\n## S1\n## S2a — first apply\n## S2b — second apply\n## S3\n"
        self.assertEqual(self.missing(result), [])

    def test_a_number_inside_a_timestamp_is_not_an_id(self):
        result = "## S1 (10:03:00)\n## S2\n## S3\n"
        self.assertEqual(self.missing(result), ["0"])

    def test_a_clock_range_in_a_heading_vouches_for_no_numbered_scenario(self):
        brief = BRIEF.replace("| S1 |", "| 1 |").replace("| S2 |", "| 2 |").replace("| S3 |", "| 3 |")
        (self.dir / "2-manual-task.md").write_text(brief, encoding="utf-8")
        result = "## 0. Fingerprint (2026-10-08T11:01:00Z)\n## 1 — once (11:02–11:05 UTC)\n"
        self.assertEqual(self.missing(result), ["2", "3"])

    def test_a_decimal_id_inserted_between_rows_is_checked_and_answered_whole(self):
        brief = BRIEF.replace("| S2 |", "| 1.5 |")
        (self.dir / "2-manual-task.md").write_text(brief, encoding="utf-8")
        self.assertEqual(self.missing("## 0\n## S1\n## 1.5 — the probe (14:21:19)\n## S3\n"), [])
        self.assertEqual(self.missing("## 0\n## S1 (14:21:19)\n## S3\n"), ["1.5"])

    def test_a_date_in_a_heading_vouches_for_no_numbered_scenario(self):
        self.assertNotIn("14", check_session.heading_tokens(["## S1 — once (2026-12-17)"]))

    def test_a_bare_numbered_brief_is_answered_by_s_prefixed_headings(self):
        brief = BRIEF.replace("| S1 |", "| 1 |").replace("| S2 |", "| 2 |").replace("| S3 |", "| 3 |")
        (self.dir / "2-manual-task.md").write_text(brief, encoding="utf-8")
        result = "## S0 — fingerprint\n## S1 — base\n## S2a — part\n"
        self.assertEqual(self.missing(result), ["3"])

    def test_a_bare_id_with_a_letter_in_any_script_is_answered_by_an_s_prefixed_heading(self):
        brief = BRIEF.replace("| S1 |", "| 0а |")
        (self.dir / "2-manual-task.md").write_text(brief, encoding="utf-8")
        result = "## S0а — snapshot\n## S2\n## S3\n"
        self.assertEqual(self.missing(result), [])

    def test_a_round_two_result_is_matched_against_the_round_two_brief(self):
        (self.dir / "8-manual-task-2.md").write_text(BRIEF.replace("| S3 |", "| S4 |"), encoding="utf-8")
        result = "## 0\n## S1\n## S2\n## S3\n"
        self.assertEqual(self.missing(result, "9-manual-result-2.md"), ["S4"])

    def test_a_repeated_suffix_matches_the_brief_just_before_the_result(self):
        (self.dir / "6-manual-task-3.md").write_text(BRIEF, encoding="utf-8")
        (self.dir / "16-manual-task-3.md").write_text(BRIEF.replace("| S3 |", "| S9 |"), encoding="utf-8")
        result = "## 0\n## S1\n## S2\n## S3\n"
        self.assertEqual(self.missing(result, "7-manual-result-3.md"), [])
        self.assertEqual(self.missing(result, "17-manual-result-3.md"), ["S9"])

    def test_no_brief_or_no_scenario_table_is_quiet(self):
        (self.dir / "2-manual-task.md").write_text("# Brief\n\n- scenario one\n", encoding="utf-8")
        self.assertEqual(self.missing("## Summary\n"), [])
        self.assertEqual(self.missing("## Summary\n", "5-automator-result.md"), [])


class FiledFindingsTest(unittest.TestCase):
    """A finding the brief names and the result never does; ids count only when the registry assigned them."""

    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        self.addCleanup(self._tmp.cleanup)
        (self.root / "side-findings.md").write_text(
            "| # | Finding |\n|---|---|\n| API-7 / **Minor** | a raw id, see API-9 |\n| Р-3 / **Major** | no separators |\n",
            encoding="utf-8")
        self.dir = self.root / "2026-09-14_coupon"
        self.make(self.dir)

    def make(self, folder: Path) -> None:
        folder.mkdir(parents=True)
        (folder / "2-manual-task.md").write_text("Filed: API-7, Р-3. FR-2, API-9, API-70\n", encoding="utf-8")

    def found(self, result: str, name: str = "3-manual-result.md", folder: Path | None = None) -> str:
        return " ".join(m for _, m in check_session.scan_filed(result.splitlines(), (folder or self.dir) / name))

    def test_an_unanswered_finding_is_named_in_any_script(self):
        found = self.found("API-7 reproduces")
        self.assertIn("Р-3", found)
        self.assertNotIn("API-7", found)

    def test_ids_the_registry_did_not_assign_are_quiet(self):
        self.assertEqual(self.found("API-7 fixed, Р-3 not looked at"), "")

    def test_a_longer_id_does_not_answer_a_shorter_one(self):
        self.assertIn("API-7", self.found("API-70 fixed, Р-3 fixed"))

    def registry(self, rows: str, brief: str) -> None:
        (self.root / "side-findings.md").write_text(rows, encoding="utf-8")
        (self.dir / "2-manual-task.md").write_text(brief, encoding="utf-8")

    def test_an_id_without_a_hyphen_counts_and_a_task_linked_in_its_cell_does_not(self):
        self.registry("| # | Finding |\n|---|---|\n| **B14 · Minor** *(see ACME-412)* | text |\n", "B14, ACME-412\n")
        found = self.found("nothing")
        self.assertIn("B14", found)
        self.assertNotIn("ACME-412", found)

    def test_a_date_column_before_the_id_is_skipped(self):
        self.registry("| Date | Finding |\n|---|---|\n| 2026-09-01 | API-7 · a raw id |\n", "API-7\n")
        self.assertIn("API-7", self.found("nothing"))

    def test_a_range_names_everything_inside_it(self):
        self.registry("| # |\n|---|\n| B14 |\n| B15 |\n| B16 |\n", "B14, B15, B16\n")
        self.assertEqual(self.found("B14–B16 reproduce"), "")
        self.assertIn("B15", self.found("B14-" + "16.png"))
        self.registry("| # |\n|---|\n| API-7 |\n| API-8 |\n| API-9 |\n", "API-7…API-9\n")
        self.assertIn("API-8", self.found("API-7, API-9 fixed"))

    def test_a_scenario_numbered_like_a_finding_is_not_a_finding(self):
        self.registry("| # |\n|---|\n| B1 |\n", "| # | Scenario | Steps | Effect |\n|---|---|---|---|\n| B1 | a | b | c |\n")
        self.assertEqual(self.found("nothing"), "")

    def test_a_month_archive_finds_the_registry_above_it(self):
        archived = self.root / "2026-08" / "2026-08-14_coupon"
        self.make(archived)
        self.assertIn("API-7", self.found("Р-3 fixed", folder=archived))

    def test_no_registry_or_not_a_manual_result_is_quiet(self):
        self.assertEqual(self.found("", "5-automator-result.md"), "")
        (self.root / "side-findings.md").unlink()
        self.assertEqual(self.found(""), "")

    def test_a_relative_path_still_finds_the_registry(self):
        back = os.getcwd()
        self.addCleanup(os.chdir, back)
        os.chdir(self.dir)
        found = check_session.scan_filed(["API-7 fixed"], Path("3-manual-result.md"))
        self.assertIn("Р-3", found[0][1])


class QuestionNotesTest(unittest.TestCase):
    def test_a_question_in_prose_is_listed(self):
        found = check_session.scan_questions(["## S2", "how did this cart get a second coupon?", "ok"])
        self.assertEqual([n for n, _ in found], [2])

    def test_code_and_urls_are_not_questions(self):
        lines = ["`GET /cart?id=7`", "https://shop.example.com/cart?id=7", "```", "a ? b", "```"]
        self.assertEqual(check_session.scan_questions(lines), [])

    def test_notes_are_only_taken_from_a_manual_result(self):
        with tempfile.TemporaryDirectory() as tmp:
            plan = Path(tmp) / "1-plan.md"
            plan.write_text("why this order?\n", encoding="utf-8")
            self.assertEqual(check_session.question_notes(plan), [])


def passport(block: str, tasks: str) -> list[str]:
    text = f"{block}# Session: coupon stacking\n\n- **Tasks:** {tasks}\n- **Mode:** full cycle\n\n## Round log\n"
    return [m for _, m in check_session.scan_passport(text.splitlines())]


BLOCK = "---\nqa-session: 1\nscope: [ACME-412]\nrelated: [ACME-411]\n---\n"
LINK = "https://tracker.example.com/browse/"


class PassportCaughtTest(unittest.TestCase):
    def test_a_declined_neighbour_written_as_a_link_must_be_declared(self):
        # the shape that paid for the rule: named, linked, «not taken» in prose — and in no list
        block = "---\nqa-session: 1\nscope: [ACME-412]\nrelated: []\n---\n"
        found = passport(block, f"[ACME-412]({LINK}ACME-412/). A neighbour — [ACME-411]({LINK}ACME-411/): "
                                f"**not taken into scope, used as a tool**.")
        self.assertEqual(len(found), 1)
        self.assertIn("ACME-411", found[0])

    def test_a_bare_id_under_a_known_prefix_must_be_declared(self):
        found = passport(BLOCK, "[ACME-412](x) with ACME-411 and ACME-430 in the same bundle")
        self.assertEqual(len(found), 1)
        self.assertIn("ACME-430", found[0])

    def test_no_block_at_all(self):
        found = passport("", "[ACME-412](x)")
        self.assertEqual(len(found), 1)
        self.assertIn("no front block", found[0])

    def test_an_empty_scope(self):
        found = passport("---\nqa-session: 1\nscope: []\nrelated: []\n---\n", "nothing")
        self.assertTrue(any("empty" in m for m in found), found)

    def test_an_id_in_both_lists(self):
        found = passport("---\nqa-session: 1\nscope: [ACME-412]\nrelated: [ACME-412]\n---\n", "[ACME-412](x)")
        self.assertTrue(any("both" in m for m in found), found)

    def test_a_placeholder_left_from_the_template(self):
        found = passport("---\nqa-session: 1\nscope: [<main task id>]\nrelated: []\n---\n", "x")
        self.assertTrue(any("not a task id" in m for m in found), found)

    def test_a_block_list_is_not_a_one_line_list(self):
        found = passport("---\nqa-session: 1\nscope: ACME-412\nrelated: []\n---\n", "x")
        self.assertTrue(any("one-line list" in m for m in found), found)

    def test_an_unknown_key_and_a_missing_one(self):
        found = passport("---\nqa-session: 1\nscope: [ACME-412]\nstatus: done\n---\n", "[ACME-412](x)")
        self.assertTrue(any("unknown key `status`" in m for m in found), found)
        self.assertTrue(any("`related`" in m for m in found), found)

    def test_an_unclosed_block_is_no_block(self):
        found = passport("---\nqa-session: 1\nscope: [ACME-412]\n", "x")
        self.assertTrue(any("no front block" in m for m in found), found)

    def test_a_continuation_line_of_the_tasks_item_is_read(self):
        text = BLOCK + "# Session: x\n\n- **Tasks:** [ACME-412](x),\n  and the backend part [ACME-430](y)\n- **Mode:** m\n"
        found = [m for _, m in check_session.scan_passport(text.splitlines())]
        self.assertEqual(len(found), 1)
        self.assertIn("ACME-430", found[0])


def waiting(status: str) -> list[str]:
    text = f"{BLOCK}# Session: x\n\n- **Tasks:** [ACME-412](x)\n- **Status:** {status}\n\n## Round log\n"
    return [m for _, m in check_session.scan_passport(text.splitlines())]


class WaitingCaughtTest(unittest.TestCase):
    def test_a_bare_clock_time_with_seconds_and_z(self):
        # the shape that paid for the rule: no date, seconds, `Z` — the watcher showed no deadline
        found = waiting("waiting (the token expires for S3: due 12:00:30Z, the executor resumes at 12:02Z)")
        self.assertEqual(len(found), 1)
        self.assertIn("`12:00:30Z`, `12:02Z`", found[0])

    def test_an_iso_moment_is_not_the_engine_form(self):
        found = waiting("waiting (the nightly job — 2026-12-07T21:00Z)")
        self.assertEqual(len(found), 1)
        self.assertIn("2026-12-07T21:00Z", found[0])

    def test_seconds_inside_a_full_moment(self):
        self.assertEqual(len(waiting("waiting (2026-12-07 21:00:30 +03:00 — the nightly job)")), 1)

    def test_no_parentheses(self):
        found = waiting("waiting")
        self.assertEqual(len(found), 1)
        self.assertIn("what for", found[0])

    def test_an_emphasised_status_is_read(self):
        for status in ("**waiting** (12:00)", "`waiting` (12:00)", "_waiting_ (12:00)"):
            self.assertEqual(len(waiting(status)), 1, status)

    def test_a_continuation_line_is_read(self):
        text = (f"{BLOCK}# Session: x\n\n- **Tasks:** [ACME-412](x)\n- **Status:** waiting (the deploy,\n"
                f"  then the timer at 21:00)\n\n## Round log\n")
        self.assertEqual(len(check_session.scan_passport(text.splitlines())), 1)


class WaitingQuietTest(unittest.TestCase):
    def test_the_engine_form(self):
        self.assertEqual(waiting("waiting (2026-12-07 21:00 +03:00 — the nightly job's report)"), [])

    def test_no_moment_at_all(self):
        self.assertEqual(waiting("waiting (development: whose side the API-1 error is)"), [])

    def test_a_localized_caption(self):
        text = f"{BLOCK}# Сессия: x\n\n- **Задачи:** [ACME-412](x)\n- **Статус:** waiting (ответ разработки)\n"
        self.assertEqual(check_session.scan_passport(text.splitlines()), [])

    def test_other_statuses_are_not_read(self):
        self.assertEqual(waiting("in progress — round 2 started 12:00"), [])

    def test_a_time_below_the_header_is_not_the_status(self):
        text = f"{BLOCK}# Session: x\n\n- **Status:** in progress\n\n## Round log\n\n- waiting (12:00)\n"
        self.assertEqual(check_session.scan_passport(text.splitlines()), [])


class PassportQuietTest(unittest.TestCase):
    def test_a_declared_neighbour(self):
        self.assertEqual(passport(BLOCK, f"[ACME-412](x). A neighbour — [ACME-411]({LINK}ACME-411/): a tool."), [])

    def test_a_localized_caption(self):
        text = BLOCK + "# Сессия: x\n\n- **Задачи:** [ACME-412](x), смежная ACME-411 не берётся\n"
        self.assertEqual(check_session.scan_passport(text.splitlines()), [])

    def test_requirement_markers_are_not_tasks(self):
        self.assertEqual(passport(BLOCK, "[ACME-412](x) — FR-1, AC-2 and API-3 of its spec"), [])

    def test_an_id_inside_a_link_target_is_not_a_mention(self):
        self.assertEqual(passport(BLOCK, f"[the coupon task]({LINK}ACME-412/), see also ACME-411"), [])

    def test_the_project_path_form(self):
        other = "group/api" + "#" + "851"  # assembled so the identifier check sees no tracker id here
        block = f"---\nqa-session: 1\nscope: [service#456]\nrelated: [{other}]\n---\n"
        self.assertEqual(passport(block, f"[service#456](x); the backend part [{other}](y) is a tool"), [])

    def test_the_project_path_form_must_be_declared_too(self):
        other = "group/api" + "#" + "851"
        block = "---\nqa-session: 1\nscope: [service#456]\nrelated: []\n---\n"
        found = passport(block, f"[service#456](x); the backend part [{other}](y)")
        self.assertEqual(len(found), 1)
        self.assertIn(other.upper(), found[0])

    def test_ids_are_matched_case_insensitively(self):
        self.assertEqual(passport(BLOCK, "acme-412 and [acme-411](x)"), [])

    def test_ids_elsewhere_in_the_header_are_not_the_tasks_line(self):
        text = BLOCK + "# Session: x\n\n- **Tasks:** [ACME-412](x)\n- **Status:** bugs — filed ACME-500, ACME-501\n"
        self.assertEqual(check_session.scan_passport(text.splitlines()), [])

    def test_the_engine_template_is_not_a_session_passport(self):
        template = REPO / "skills" / "qa" / "templates" / "0-session.md"
        self.assertEqual(check_session.check_file(template, 850, 0), [])


class PassportDriverTest(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self._tmp.name) / "2026-09-14_acme-412-coupon"
        self.dir.mkdir()
        self.path = self.dir / "0-session.md"

    def tearDown(self):
        self._tmp.cleanup()

    def test_a_session_passport_is_checked_in_the_folder_run(self):
        self.path.write_text("# Session: x\n\n- **Tasks:** [ACME-412](x)\n", encoding="utf-8")
        self.assertTrue(any("no front block" in p for p in check_session.check_file(self.path, 850, 0)))

    def test_the_passport_mode_checks_the_block_alone(self):
        self.path.write_text(BLOCK + "# Session: x\n\n- **Tasks:** [ACME-412](x)\n\n| a | b |\n|---|\n", encoding="utf-8")
        self.assertEqual(check_session.check_passport(self.path), [])


class UncoveredTest(unittest.TestCase):
    HEAD = "## Не покрыто (с причинами)\n\n| # | Что | Почему | Кто | Чем закрыть |\n|---|---|---|---|---|\n"

    def scan(self, text):
        return [m for _, m in check_session.scan_uncovered(text.splitlines())]

    def test_marked_rows_pass(self):
        self.assertEqual(self.scan(self.HEAD + "| 1 | a | b | `user` | c |\n| 2 | a | b | `external` | c |\n"), [])

    def test_a_row_the_session_can_close_fails(self):
        self.assertIn("run it before", self.scan(self.HEAD + "| 1 | a | b | `self` | c |\n")[0])

    def test_an_unmarked_row_fails_in_a_table_and_a_list(self):
        self.assertEqual(len(self.scan(self.HEAD + "| 1 | a | b | c | d |\n")), 1)
        self.assertEqual(len(self.scan("## Not covered and why\n\n- the export\n1. the import\n")), 2)

    def test_prose_and_other_sections_are_left_alone(self):
        self.assertEqual(self.scan("## Not covered\n\nNothing.\n\n## Automation\n\n- Test: x\n"), [])
        self.assertEqual(self.scan("### Не покрыто в раунде 3\n\n- x\n"), [])

    def test_a_numbered_heading_is_known_and_self_is_refused_under_any(self):
        table = "\n\n| # | What | Who |\n|---|---|---|\n| 1 | a | `self` |\n"
        for heading in ("## 5. Not covered", "## Nicht abgedeckt", "## Непокрытое"):
            self.assertEqual(len(self.scan(heading + table)), 1, heading)

    def test_the_mark_is_a_cell_of_its_own(self):
        self.assertEqual(len(self.scan(self.HEAD + "| 1 | role `user` refused | b | | c |\n")), 1)
        self.assertEqual(self.scan(self.HEAD + "| 1 | field `self` in the answer | b | `external` — support | c |\n"), [])
        self.assertEqual(self.scan(self.HEAD + "| — | — | — | — | — |\n"), [])

    def test_only_the_report_is_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            for name, count in (("99-report.md", 1), ("1-plan.md", 0)):
                path = Path(tmp) / name
                path.write_text("## Not covered\n\n- the export\n", encoding="utf-8")
                self.assertEqual(len(check_session.check_file(path, 850, 0)), count, name)


class EngineFilesTest(unittest.TestCase):
    """The engine's own corpus is the largest body of correct prose available, and it is full of the
    shapes this checker hunts: masked credentials, wide tables, long cells. A false positive here is
    a false positive in every session."""

    def test_the_engine_corpus_is_quiet(self):
        targets = [
            REPO / "skills" / "qa" / "references",
            REPO / "skills" / "qa" / "templates",
            REPO / "agents",
        ]
        problems: list[str] = []
        for path in check_session.collect([str(t) for t in targets]):
            problems.extend(check_session.check_file(path, 850, 0))
        self.assertEqual(problems, [], "\n".join(problems))


if __name__ == "__main__":
    unittest.main()
