import unittest
from unittest.mock import patch

from crush_quarantine import detect_crush


class DetectorTests(unittest.TestCase):
    def test_crush_messages(self):
        for text in (
            "I have a crush on you", "I LIKE YOU", "You're so cute",
            "I'm falling for you", "I love you", "I have butterflies",
            "I like\n\tyou",
        ):
            with self.subTest(text=text):
                self.assertTrue(detect_crush(text))

    def test_ordinary_messages_do_not_roll_the_dice(self):
        with patch("crush_quarantine.detector.random.random") as random:
            for text in (
                "Let's code STM32", "I heard the news", "Leaves fall",
                "The crusher is broken", "Wear gloves", "", "   ",
            ):
                with self.subTest(text=text):
                    self.assertFalse(detect_crush(text))
            random.assert_not_called()

    def test_chaos_mode_probability_boundary(self):
        with patch("crush_quarantine.detector.random.random", return_value=0.009):
            self.assertTrue(detect_crush("Let's code", chaos=True))
        with patch("crush_quarantine.detector.random.random", return_value=0.01):
            self.assertFalse(detect_crush("Let's code", chaos=True))

    def test_non_text_input(self):
        with self.assertRaises(TypeError):
            detect_crush(None)
