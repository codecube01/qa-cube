"""hooks/rename-session.sh: which launch of /qa names the session, and which leaves the name alone.

The slip it guards: Claude re-invokes the qa skill mid-session (reloading the text after a compaction,
opening a new round) with free-form args, and the hook took the last number of «continues at step 4» or
«round 2» for the task — the session named after the task was renamed «4», then «2».

Run: python3 -m unittest discover -s tests
"""

from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
HOOK = REPO / "hooks/rename-session.sh"
TITLE = '{"type":"custom-title","customTitle":"%s","sessionId":"s1"}\n'


@unittest.skipUnless(shutil.which("jq") and shutil.which("bash"), "the hook needs bash and jq")
class RenameSession(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.transcript = Path(self.dir.name) / "s1.jsonl"
        self.transcript.write_text('{"type":"user","message":{"content":"hi"}}\n')

    def tearDown(self):
        self.dir.cleanup()

    def run_hook(self, payload: dict) -> str:
        payload = {"session_id": "s1", "transcript_path": str(self.transcript), **payload}
        out = subprocess.run(["bash", str(HOOK)], input=json.dumps(payload), capture_output=True, text=True, check=True)
        return out.stdout

    def prompt(self, text: str) -> str:
        return self.run_hook({"hook_event_name": "UserPromptSubmit", "prompt": text})

    def skill(self, args: str, skill: str = "qa-cube:qa") -> str:
        return self.run_hook({"hook_event_name": "PreToolUse", "tool_input": {"skill": skill, "args": args}})

    def titles(self) -> list[str]:
        lines = [json.loads(line) for line in self.transcript.read_text().splitlines()]
        return [o["customTitle"] for o in lines if o.get("type") == "custom-title"]

    def test_an_ordinary_message_with_a_number_is_ignored(self):
        self.assertEqual(self.prompt("check step 3 again"), "")
        self.assertEqual(self.titles(), [])

    def test_typed_qa_names_the_session(self):
        self.assertIn("Session renamed: 449", self.prompt("/qa ACME-449 on stage3"))
        self.assertEqual(self.titles(), ["449"])

    def test_typed_qa_renames_even_a_named_session(self):
        self.transcript.write_text(TITLE % "412")
        self.prompt("/qa https://tracker.example/acme/-/work_items/676")
        self.assertEqual(self.titles(), ["412", "676"])

    def test_first_skill_call_names_the_session(self):
        self.assertIn("Session renamed: 412", self.skill("ACME-412"))
        self.assertEqual(self.titles(), ["412"])

    # The slip itself: a re-invocation's args carry a step or round number, not the task.
    def test_skill_reinvocation_keeps_the_name(self):
        self.transcript.write_text(TITLE % "412")
        self.assertEqual(self.skill("(reload text only — session continues at step 4 acceptance)"), "")
        self.assertEqual(self.skill("continue session 2026-12-11_acme-412 — round 2"), "")
        self.assertEqual(self.titles(), ["412"])

    # A comment after the link carries numbers of its own (finding ids), and the last of them is not the task.
    def test_a_task_key_beats_the_numbers_of_the_comment(self):
        self.prompt("/qa https://tracker.example/acme/browse/ACME-412/ only recheck: B198 - now B199 - now")
        self.prompt("/qa ACME-413 only recheck B198 and AC-7")
        self.prompt("/qa recheck B198 https://tracker.example/acme/browse/ACME-414/")
        self.assertEqual(self.titles(), ["412", "413", "414"])

    def test_a_link_beats_a_key_written_before_it(self):
        self.prompt("/qa recheck AC-7 of https://tracker.example/browse/ACME-412/ #5")
        self.assertEqual(self.titles(), ["412"])

    def test_a_requirement_label_is_not_a_task_key(self):
        self.prompt("/qa recheck AC-7 for task 412")
        self.prompt("/qa recheck FR-1 of ACME-413")
        self.assertEqual(self.titles(), ["412", "413"])

    def test_a_hash_number_beats_a_key(self):
        self.prompt("/qa #449 after ACME-7")
        self.assertEqual(self.titles(), ["449"])

    def test_automatic_title_does_not_count_as_a_name(self):
        self.transcript.write_text('{"type":"ai-title","aiTitle":"Look around","sessionId":"s1"}\n')
        self.skill("ACME-412")
        self.assertEqual(self.titles(), ["412"])

    def test_other_skills_are_ignored(self):
        self.assertEqual(self.skill("ACME-412", skill="qa-cube:qa-day"), "")
        self.assertEqual(self.titles(), [])


if __name__ == "__main__":
    unittest.main()
