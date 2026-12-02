
import unittest

from core.assistant import process_command
from core.session import Session


class TestContextIntegration(unittest.TestCase):

    def setUp(self):
        self.session = Session(user_name="Alex")

    def test_contextual_calculation(self):
        process_command(
            "calculate 20 + 30", self.session
        )

        response = process_command(
            "multiply that by 2", self.session
        )

        self.assertEqual(
            response.metadata["result"], 100
        )

    def test_sequential_calculations(self):
        process_command("10 + 10", self.session)

        process_command(
            "multiply that by 3", self.session
        )

        response = process_command(
            "subtract 10 from that", self.session
        )

        self.assertEqual(
            response.metadata["result"], 50
        )

    def test_missing_calculation_context(self):
        response = process_command(
            "multiply that by 2", self.session
        )

        self.assertFalse(response.success)

    def test_contextual_division_by_zero(self):
        process_command("10 + 10", self.session)

        response = process_command(
            "divide that by 0", self.session
        )

        self.assertFalse(response.success)

        self.assertEqual(
            self.session.last_calculation_result, 20
        )

    def test_content_continuation(self):
        first = process_command(
            "joke", self.session
        )

        second = process_command(
            "another one", self.session
        )

        self.assertEqual(second.intent, "joke")

        self.assertNotEqual(
            first.metadata["content"],
            second.metadata["content"],
        )

    def test_content_category_switch(self):
        process_command("joke", self.session)
        process_command("fact", self.session)

        response = process_command(
            "another one", self.session
        )

        self.assertEqual(response.intent, "fact")

    def test_missing_content_context(self):
        response = process_command(
            "another one", self.session
        )

        self.assertFalse(response.success)

    def test_typo_confirmation(self):
        process_command("calclate", self.session)

        response = process_command(
            "yes", self.session
        )

        self.assertEqual(
            response.intent, "calculator"
        )

        self.assertEqual(
            self.session.confirmed_suggestions, 1
        )

    def test_typo_rejection(self):
        process_command("calclate", self.session)

        process_command("no", self.session)

        self.assertIsNone(
            self.session.pending_suggestion
        )

    def test_ambiguity_resolution_by_name(self):
        process_command(
            "date and time", self.session
        )

        response = process_command(
            "date", self.session
        )

        self.assertEqual(response.intent, "date")
        self.assertFalse(
            self.session.has_pending_context()
        )

    def test_ambiguity_resolution_by_number(self):
        process_command(
            "date and time", self.session
        )

        expected = self.session.pending_candidates[0]

        response = process_command(
            "1", self.session
        )

        self.assertEqual(response.intent, expected)

    def test_invalid_ambiguity_option(self):
        process_command(
            "date and time", self.session
        )

        response = process_command(
            "99", self.session
        )

        self.assertFalse(response.success)
        self.assertTrue(
            self.session.has_pending_context()
        )

    def test_negated_exit(self):
        response = process_command(
            "don't exit", self.session
        )

        self.assertFalse(response.should_exit)
        self.assertTrue(self.session.is_active)

    def test_negated_calculation(self):
        process_command("10 + 10", self.session)

        process_command(
            "do not calculate 5 + 5",
            self.session,
        )

        self.assertEqual(
            self.session.last_calculation_result, 20
        )

    def test_user_name_memory(self):
        response = process_command(
            "what is my name", self.session
        )

        self.assertIn("Alex", response.message)

    def test_session_statistics(self):
        process_command("hello", self.session)

        response = process_command(
            "session stats", self.session
        )

        self.assertIn(
            "SESSION ANALYTICS", response.message
        )

    def test_context_reset(self):
        process_command("10 + 10", self.session)
        process_command("joke", self.session)

        process_command(
            "clear context", self.session
        )

        self.assertIsNone(
            self.session.last_calculation_result
        )

        self.assertIsNone(
            self.session.last_content_category
        )

    def test_contextual_command_tracking(self):
        process_command("10 + 10", self.session)

        process_command(
            "multiply that by 2", self.session
        )

        self.assertEqual(
            self.session.contextual_command_count, 1
        )

    def test_game_context_priority(self):
        process_command("game", self.session)

        self.session.active_game.secret_number = 14

        response = process_command(
            "14", self.session
        )

        self.assertEqual(
            response.intent, "game_guess"
        )

        self.assertEqual(
            response.metadata["status"], "won"
        )

    def test_exit_clears_pending_context(self):
        process_command("calclate", self.session)

        response = process_command(
            "exit", self.session
        )

        self.assertTrue(response.should_exit)

        self.assertFalse(
            self.session.has_pending_context()
        )


if __name__ == "__main__":
    unittest.main()
