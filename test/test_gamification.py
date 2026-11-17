import unittest
from unittest.mock import patch

from crush_quarantine import CrushMeter


class CrushMeterTests(unittest.TestCase):
    def test_reduction_stops_at_zero_and_reports_actual_change(self):
        meter = CrushMeter("Someone", level=7)
        self.assertEqual(meter.reduce(20), "Crush level reduced by 7%, current: 0%")
        self.assertEqual(meter.reduce(20), "Crush level reduced by 0%, current: 0%")

    def test_boost_stops_at_one_hundred_and_reports_actual_change(self):
        meter = CrushMeter("Someone", level=95)
        self.assertEqual(meter.boost(20), "Crush level increased by 5%, current: 100%")
        self.assertEqual(meter.boost(20), "Crush level increased by 0%, current: 100%")

    def test_zero_amount_does_not_change_level(self):
        meter = CrushMeter("Someone", level=50)
        meter.reduce(0)
        meter.boost(0)
        self.assertEqual(meter.level, 50)

    def test_invalid_starting_levels(self):
        for level, error in ((-1, ValueError), (101, ValueError), (1.5, TypeError),
                             (True, TypeError), ("50", TypeError)):
            with self.subTest(level=level), self.assertRaises(error):
                CrushMeter("Someone", level=level)

    def test_invalid_amounts_leave_level_unchanged(self):
        meter = CrushMeter("Someone", level=50)
        for method in (meter.reduce, meter.boost):
            for amount, error in ((-1, ValueError), (1.5, TypeError), (True, TypeError)):
                with self.subTest(method=method.__name__, amount=amount):
                    with self.assertRaises(error):
                        method(amount)
                    self.assertEqual(meter.level, 50)

    def test_random_amounts(self):
        meter = CrushMeter("Someone", level=50)
        with patch("crush_quarantine.gamification.random.randint", return_value=10) as rng:
            meter.reduce()
            rng.assert_called_once_with(5, 20)
            self.assertEqual(meter.level, 40)
        with patch("crush_quarantine.gamification.random.randint", return_value=5) as rng:
            meter.boost()
            rng.assert_called_once_with(5, 15)
            self.assertEqual(meter.level, 45)

    def test_status_boundaries(self):
        for level, status in (
            (0, "Immunity achieved! No more crush"),
            (1, "You're in control"), (29, "You're in control"),
            (30, "Careful, feelings rising"), (69, "Careful, feelings rising"),
            (70, "Critical simp levels detected!"), (100, "Critical simp levels detected!"),
        ):
            with self.subTest(level=level):
                self.assertEqual(CrushMeter("Someone", level).status(), status)
