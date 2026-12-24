"""Offline checks for the planner's hard limits and optional speech advice."""

import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import plan_batch  # noqa: E402


class BriefValidationTests(unittest.TestCase):
    def setUp(self):
        self.config = json.loads((ROOT / "configs/example-batch.json").read_text())
        self.briefs = plan_batch.build_briefs(self.config, duration_override=None)

    def test_shipped_example_is_valid(self):
        self.assertEqual(plan_batch.validate_briefs(self.briefs, self.config), [])

    def test_duration_and_action_limits_are_inclusive(self):
        for seconds, actions in [(4, ["wave"]), (30, ["wave", "point"])]:
            with self.subTest(seconds=seconds):
                self.briefs[0].update(duration_seconds=seconds, actions=actions)
                self.assertEqual(plan_batch.validate_briefs(self.briefs, self.config), [])

    def test_invalid_fields_identify_the_reel_and_problem(self):
        for field, value, problem in [
            ("duration_seconds", 3, "duration"),
            ("duration_seconds", 31, "duration"),
            ("aspect_ratio", "16:9", "aspect"),
            ("actions", [], "actions"),
            ("actions", ["wave", "point", "turn"], "actions"),
            ("camera_move", "", "camera"),
        ]:
            with self.subTest(field=field, value=value):
                briefs = self.briefs.copy()
                briefs[1] = {**briefs[1], field: value}
                errors = plan_batch.validate_briefs(briefs, self.config)
                self.assertEqual(len(errors), 1, errors)
                self.assertIn("Reel 2", errors[0])
                self.assertIn(problem, errors[0])

    def test_speech_limit_is_advisory(self):
        # Four seconds at 2.5 words per second leaves room for ten words.
        brief = self.briefs[0]
        brief.update(duration_seconds=4, host_line="one two three four five six seven eight nine ten")
        self.assertEqual(plan_batch.speech_warnings([brief]), [])
        brief["host_line"] += " eleven"
        warnings = plan_batch.speech_warnings([brief])
        self.assertEqual(len(warnings), 1)
        self.assertIn("Reel 1", warnings[0])
        self.assertEqual(plan_batch.validate_briefs(self.briefs, self.config), [])
