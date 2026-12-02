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


if __name__ == "__main__":
    unittest.main()