import unittest

from core.assistant import process_command
from core.session import Session


class TestAssistant(unittest.TestCase):

    def setUp(self):
        self.session = Session(user_name="Alex")

    def test_greeting(self):
        response = process_command(
            "hello", self.session
        )

        self.assertEqual(response.intent, "greeting")
        self.assertIn("Alex", response.message)

    def test_normalized_greeting(self):
        response = process_command(
            "   HELLO!!!   ", self.session
        )

        self.assertEqual(response.intent, "greeting")

    def test_exit(self):
        response = process_command(
            "exit", self.session
        )

        self.assertTrue(response.should_exit)
        self.assertFalse(self.session.is_active)

    def test_exit_alias(self):
        response = process_command(
            "QUIT", self.session
        )

        self.assertTrue(response.should_exit)

    def test_empty_command(self):
        response = process_command(
            "", self.session
        )

        self.assertFalse(response.success)
        self.assertEqual(response.intent, "invalid")

    def test_unknown_command(self):
        response = process_command(
            "weather", self.session
        )

        self.assertEqual(response.intent, "unknown")
        self.assertFalse(response.success)
        self.assertTrue(self.session.is_active)

    def test_session_update(self):
        process_command("hello", self.session)

        self.assertEqual(
            self.session.previous_intent,
            "greeting"
        )

        self.assertEqual(
            self.session.command_count, 1
        )

    def test_hybrid_pattern_recognition(self):
        response = process_command(
            "What time is it?",
            self.session,
        )

        self.assertEqual(response.intent, "time")

        self.assertEqual(
            response.metadata["matching_method"],
            "pattern"
        )

    def test_decision_memory(self):
        process_command(
            "time",
            self.session,
        )

        self.assertEqual(
            self.session.last_intent_score,
            100
        )

        self.assertEqual(
            self.session.last_matching_method,
            "exact"
        )

    def test_explain_previous_decision(self):
        process_command("time", self.session)

        response = process_command(
            "explain",
            self.session,
        )

        self.assertIn("time", response.message)
        self.assertIn("100", response.message)

    def test_explanation_preserved(self):
        process_command("time", self.session)

        previous = self.session.last_explanation

        process_command("explain", self.session)

        self.assertEqual(
            self.session.last_explanation,
            previous
        )

    def test_ambiguous_command(self):
        response = process_command(
            "date and time",
            self.session,
        )

        self.assertEqual(response.intent, "ambiguous")
        self.assertTrue(self.session.is_active)

    def test_typo_does_not_execute(self):

        response = process_command(
            "exitt", self.session
        )

        self.assertFalse(response.should_exit)

        self.assertTrue(self.session.is_active)

        self.assertEqual(
            self.session.pending_suggestion,
            "exit",
        )

        self.assertEqual(
            response.metadata["status"],
            "awaiting_confirmation",
        )

if __name__ == "__main__":
    unittest.main()