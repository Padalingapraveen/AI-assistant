
import unittest

from core.assistant import process_command
from core.session import Session


class TestEntertainmentIntegration(unittest.TestCase):

    def setUp(self):
        self.session = Session(user_name="Alex")

    def test_quote_command(self):
        response = process_command(
            "motivate me", self.session
        )

        self.assertTrue(response.success)
        self.assertEqual(response.intent, "quote")

    def test_joke_command(self):
        response = process_command(
            "tell me a joke", self.session
        )

        self.assertTrue(response.success)
        self.assertEqual(response.intent, "joke")

    def test_fact_command(self):
        response = process_command(
            "fact", self.session
        )

        self.assertTrue(response.success)
        self.assertEqual(response.intent, "fact")

    def test_content_preference(self):
        process_command("joke", self.session)
        process_command("joke", self.session)
        process_command("quote", self.session)

        self.assertEqual(
            self.session.get_preference(
                "favorite_content"
            ),
            "joke",
        )

    def test_start_game(self):
        response = process_command(
            "play medium", self.session
        )

        self.assertTrue(response.success)
        self.assertTrue(
            self.session.has_active_game()
        )

        self.assertEqual(
            self.session.active_game.difficulty,
            "medium",
        )

    def test_contextual_guess(self):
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

        self.assertEqual(
            self.session.game_stats.games_won, 1
        )

    def test_invalid_guess_preserves_attempts(self):
        process_command("game", self.session)

        response = process_command(
            "abc", self.session
        )

        self.assertFalse(response.success)

        self.assertEqual(
            self.session.active_game.attempts_used,
            0,
        )

    def test_cancel_active_game(self):
        process_command("game", self.session)

        response = process_command(
            "cancel", self.session
        )

        self.assertTrue(response.success)
        self.assertFalse(
            self.session.has_active_game()
        )

        self.assertEqual(
            self.session.game_stats.games_cancelled,
            1,
        )

    def test_restart_game(self):
        process_command("play hard", self.session)

        response = process_command(
            "restart", self.session
        )

        self.assertTrue(response.success)

        self.assertEqual(
            self.session.active_game.difficulty,
            "hard",
        )

        self.assertEqual(
            self.session.game_stats.games_played, 2
        )

        self.assertEqual(
            self.session.game_stats.games_cancelled, 1
        )

    def test_exit_during_game(self):
        process_command("game", self.session)

        response = process_command(
            "exit", self.session
        )

        self.assertTrue(response.should_exit)
        self.assertFalse(self.session.is_active)
        self.assertFalse(
            self.session.has_active_game()
        )


if __name__ == "__main__":
    unittest.main()
