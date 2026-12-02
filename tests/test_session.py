import unittest

from core.session import Session
from config.settings import MAX_HISTORY_SIZE


class TestSession(unittest.TestCase):

    def test_default_name(self):
        session = Session()
        self.assertEqual(session.user_name, "Guest")

    def test_custom_name(self):
        session = Session(user_name="Alex")
        self.assertEqual(session.user_name, "Alex")

    def test_record_command(self):
        session = Session()
        session.record_command("time", "time")

        self.assertEqual(session.command_count, 1)
        self.assertEqual(session.previous_command, "time")
        self.assertEqual(session.previous_intent, "time")

    def test_history_limit(self):
        session = Session()

        for i in range(MAX_HISTORY_SIZE + 5):
            session.record_command(str(i), "test")

        self.assertEqual(
            len(session.history),
            MAX_HISTORY_SIZE
        )

        self.assertEqual(
            session.history[0]["command"], "5"
        )

    def test_preferences(self):
        session = Session()
        session.set_preference("content", "joke")

        self.assertEqual(
            session.get_preference("content"),
            "joke"
        )

    def test_default_preference(self):
        session = Session()

        self.assertEqual(
            session.get_preference("missing", "default"),
            "default"
        )

    def test_intent_usage(self):
        session = Session()

        session.record_command("time", "time")
        session.record_command("current time", "time")

        self.assertEqual(
            session.intent_usage["time"], 2
        )

    def test_independent_sessions(self):
        first = Session()
        second = Session()

        first.record_command("hello", "greeting")

        self.assertEqual(len(second.history), 0)

    def test_duration(self):
        session = Session()
        self.assertGreaterEqual(session.get_duration(), 0)

    def test_end_session(self):
        session = Session()
        session.end_session()

        self.assertFalse(session.is_active)


if __name__ == "__main__":
    unittest.main()