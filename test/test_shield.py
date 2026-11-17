import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest.mock import patch

from crush_quarantine import CrushShield, auto_reply
from crush_quarantine.__main__ import main


class ShieldTests(unittest.TestCase):
    def test_deployment_announces_and_logs(self):
        shield = CrushShield("Lab partner")
        with redirect_stdout(io.StringIO()) as output:
            shield.deploy()
        self.assertIsNotNone(shield.activated_at)
        self.assertIn("Lab partner", output.getvalue())
        self.assertEqual(shield.history(), [output.getvalue().strip()])

    def test_flagged_message_generates_countermeasures_and_reduces_meter(self):
        shield = CrushShield("Lab partner", reply_mode="busy")
        with patch("crush_quarantine.gamification.random.randint", return_value=10):
            result = shield.respond_to_message("I like you")
        self.assertEqual(result["action"], "distract+reply")
        self.assertEqual(result["reply"], auto_reply("busy"))
        self.assertEqual(shield.meter.level, 90)
        for key in ("distraction", "meme", "reduce", "reality", "disillusion", "intervention"):
            self.assertTrue(result[key].strip(), key)
        self.assertIn(result["distraction"], shield.history()[-1])

    def test_normal_message_leaves_meter_unchanged(self):
        shield = CrushShield("Lab partner")
        self.assertEqual(shield.respond_to_message("Let's study"), {"action": "noop"})
        self.assertEqual(shield.meter.level, 100)
        self.assertEqual(shield.history(), ["No crush detected; no action."])

    def test_history_is_a_copy(self):
        shield = CrushShield("Lab partner")
        shield.respond_to_message("hello")
        shield.history().clear()
        self.assertEqual(len(shield.history()), 1)

    def test_chaos_and_ghost_options(self):
        shield = CrushShield("Lab partner", chaos=True, reply_mode="ghost")
        with patch("crush_quarantine.detector.random.random", return_value=0):
            result = shield.respond_to_message("hello")
        self.assertEqual(result["action"], "distract+reply")
        self.assertEqual(result["reply"], "")

    def test_invalid_reply_modes(self):
        with self.assertRaises(ValueError):
            auto_reply("confess")
        with self.assertRaises(ValueError):
            CrushShield("Lab partner", reply_mode="confess")


class CommandLineTests(unittest.TestCase):
    def test_crush_message(self):
        with redirect_stdout(io.StringIO()) as output:
            main(["--target", "Lab partner", "--reply-mode", "busy", "I like you"])
        self.assertIn("Shield deployed for Lab partner", output.getvalue())
        self.assertIn("Flagged crush:", output.getvalue())
        self.assertIn(auto_reply("busy"), output.getvalue())

    def test_normal_message(self):
        with redirect_stdout(io.StringIO()) as output:
            main(["Let's", "study"])
        self.assertIn("No crush detected; no action.", output.getvalue())

    def test_missing_message(self):
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
            main([])
        self.assertEqual(error.exception.code, 2)
