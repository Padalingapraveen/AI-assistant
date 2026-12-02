import unittest

from core.router import route_command
from core.intent_engine import detect_intent
from core.session import Session


class TestRouter(unittest.TestCase):

    def setUp(self):
        self.session = Session(user_name="Alex")

    def test_greeting_handler(self):
        response = route_command(
            detect_intent("hello"),
            self.session,
        )

        self.assertEqual(response.intent, "greeting")
        self.assertIn("Alex", response.message)

    def test_exit_handler(self):
        response = route_command(
            detect_intent("exit"),
            self.session,
        )

        self.assertTrue(response.should_exit)
        self.assertFalse(self.session.is_active)

    def test_help_handler(self):
        response = route_command(
            detect_intent("help"),
            self.session,
        )

        self.assertIn("calculate", response.message)
        self.assertIn("exit", response.message)

    def test_unknown_handler(self):
        response = route_command(
            detect_intent("xyzabc"),
            self.session,
        )

        self.assertFalse(response.success)
        self.assertIn("help", response.message)

    def test_suggestion_handler(self):
        response = route_command(
            detect_intent("calclate"),
            self.session,
        )

        self.assertIn("calculate", response.message)
        self.assertFalse(response.success)

    def test_ambiguous_handler(self):
        response = route_command(
            detect_intent("date and time"),
            self.session,
        )

        self.assertEqual(response.intent, "ambiguous")
        self.assertIn("date", response.message)
        self.assertIn("time", response.message)

    def test_perceptron_feature_available(self):

        session = Session(
            user_name="Alex"
        )

        result = detect_intent("perceptron")

        response = route_command(
            result,
            session,
        )

        self.assertEqual(
            response.intent,
            "perceptron",
        )

        self.assertTrue(response.success)

        self.assertEqual(
            response.metadata["status"],
            "awaiting_inputs",
        )
    def test_response_metadata(self):
        response = route_command(
            detect_intent("hello"),
            self.session,
        )

        self.assertEqual(
            response.metadata["intent_score"],
            100
        )

        self.assertEqual(
            response.metadata["matching_method"],
            "exact"
        )

    def test_explain_without_history(self):
        response = route_command(
            detect_intent("explain"),
            self.session,
        )

        self.assertFalse(response.success)

    def test_explain_with_history(self):
        self.session.record_decision(
            score=90,
            method="pattern",
            explanation="Time pattern matched.",
        )

        response = route_command(
            detect_intent("explain"),
            self.session,
        )

        self.assertIn(
            "Time pattern matched.",
            response.message
        )


if __name__ == "__main__":
    unittest.main()