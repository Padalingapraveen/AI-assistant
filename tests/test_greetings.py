import unittest

from datetime import datetime

from features.greetings import (
    get_greeting_period,
    build_greeting,
    build_welcome,
    build_farewell,
)


class TestGreetings(unittest.TestCase):

    def test_early_night(self):
        self.assertEqual(
            get_greeting_period(0), "night"
        )

    def test_morning_boundary(self):
        self.assertEqual(
            get_greeting_period(5), "morning"
        )

    def test_morning(self):
        self.assertEqual(
            get_greeting_period(11), "morning"
        )

    def test_afternoon_boundary(self):
        self.assertEqual(
            get_greeting_period(12), "afternoon"
        )

    def test_evening_boundary(self):
        self.assertEqual(
            get_greeting_period(17), "evening"
        )

    def test_night_boundary(self):
        self.assertEqual(
            get_greeting_period(21), "night"
        )

    def test_invalid_hour(self):
        with self.assertRaises(ValueError):
            get_greeting_period(24)

    def test_negative_hour(self):
        with self.assertRaises(ValueError):
            get_greeting_period(-1)

    def test_boolean_hour(self):
        with self.assertRaises(ValueError):
            get_greeting_period(True)

    def test_personalized_greeting(self):
        now = datetime(2026, 12, 2, 9, 30)

        message = build_greeting("Alex", now)

        self.assertIn("Good morning", message)
        self.assertIn("Alex", message)

    def test_welcome(self):
        self.assertIn(
            "Alex", build_welcome("Alex")
        )

    def test_farewell(self):
        self.assertIn(
            "Goodbye, Alex", build_farewell("Alex")
        )


if __name__ == "__main__":
    unittest.main()