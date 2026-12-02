
import unittest

from core.session import Session

from features.session_analytics import (
    get_most_used_intent,
    get_context_usage_rate,
    format_duration,
    get_session_metrics,
    build_session_report,
)


class TestSessionAnalytics(unittest.TestCase):

    def setUp(self):
        self.session = Session(user_name="Alex")

    def test_empty_intent_usage(self):
        self.assertIsNone(
            get_most_used_intent(self.session)
        )

    def test_most_used_intent(self):
        self.session.intent_usage = {
            "calculator": 5,
            "joke": 2,
        }

        self.assertEqual(
            get_most_used_intent(self.session),
            "calculator",
        )

    def test_tied_intents(self):
        self.session.intent_usage = {
            "calculator": 3,
            "joke": 3,
        }

        self.assertIsNone(
            get_most_used_intent(self.session)
        )

    def test_excluded_intents(self):
        self.session.intent_usage = {
            "unknown": 10,
            "calculator": 2,
        }

        self.assertEqual(
            get_most_used_intent(self.session),
            "calculator",
        )

    def test_zero_context_rate(self):
        self.assertEqual(
            get_context_usage_rate(self.session),
            0.0,
        )

    def test_context_usage_rate(self):
        self.session.command_count = 10

        self.session.contextual_command_count = 4

        self.assertEqual(
            get_context_usage_rate(self.session),
            40.0,
        )

    def test_duration_format(self):
        self.assertEqual(
            format_duration(3661),
            "01:01:01",
        )

    def test_negative_duration(self):
        self.assertEqual(
            format_duration(-10),
            "00:00:00",
        )

    def test_session_metrics(self):
        self.session.command_count = 5

        metrics = get_session_metrics(
            self.session
        )

        self.assertEqual(
            metrics["user_name"], "Alex"
        )

        self.assertEqual(
            metrics["total_commands"], 5
        )

    def test_session_report(self):
        report = build_session_report(
            self.session
        )

        self.assertIn("SESSION ANALYTICS", report)
        self.assertIn("Alex", report)
        self.assertIn("Total commands", report)


if __name__ == "__main__":
    unittest.main()
