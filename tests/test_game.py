
import unittest

from features.game import (
    create_game,
    parse_guess,
    evaluate_guess,
    get_proximity_hint,
    cancel_game,
    GameStats,
)


class TestGame(unittest.TestCase):

    def setUp(self):
        self.game = create_game(
            "easy",
            secret_number=14,
        )

    def test_easy_difficulty(self):
        self.assertEqual(self.game.maximum, 20)
        self.assertEqual(self.game.max_attempts, 5)

    def test_medium_difficulty(self):
        game = create_game("medium", 25)

        self.assertEqual(game.maximum, 50)
        self.assertEqual(game.max_attempts, 7)

    def test_hard_difficulty(self):
        game = create_game("hard", 75)

        self.assertEqual(game.maximum, 100)
        self.assertEqual(game.max_attempts, 8)

    def test_invalid_difficulty(self):
        with self.assertRaises(ValueError):
            create_game("invalid")

    def test_invalid_secret(self):
        with self.assertRaises(ValueError):
            create_game("easy", 100)

    def test_random_secret_range(self):
        game = create_game("easy")

        self.assertTrue(
            game.minimum
            <= game.secret_number
            <= game.maximum
        )

    def test_correct_guess(self):
        result = evaluate_guess(self.game, 14)

        self.assertEqual(result.status, "won")
        self.assertEqual(self.game.attempts_used, 1)

    def test_low_guess(self):
        result = evaluate_guess(self.game, 5)

        self.assertIn("Too low", result.message)

    def test_high_guess(self):
        result = evaluate_guess(self.game, 18)

        self.assertIn("Too high", result.message)

    def test_attempt_count(self):
        evaluate_guess(self.game, 5)

        self.assertEqual(
            self.game.attempts_remaining, 4
        )

    def test_duplicate_guess(self):
        evaluate_guess(self.game, 5)

        result = evaluate_guess(self.game, 5)

        self.assertFalse(result.success)
        self.assertEqual(self.game.attempts_used, 1)

    def test_out_of_range(self):
        result = evaluate_guess(self.game, 100)

        self.assertFalse(result.success)
        self.assertEqual(self.game.attempts_used, 0)

    def test_boolean_guess(self):
        result = evaluate_guess(self.game, True)

        self.assertFalse(result.success)

    def test_game_loss(self):
        for guess in (1, 2, 3, 4, 5):
            result = evaluate_guess(self.game, guess)

        self.assertEqual(result.status, "lost")
        self.assertEqual(
            self.game.attempts_remaining, 0
        )

    def test_final_attempt_win(self):
        for guess in (1, 2, 3, 4):
            evaluate_guess(self.game, guess)

        result = evaluate_guess(self.game, 14)

        self.assertEqual(result.status, "won")

    def test_finished_game(self):
        evaluate_guess(self.game, 14)

        result = evaluate_guess(self.game, 10)

        self.assertFalse(result.success)
        self.assertEqual(self.game.attempts_used, 1)

    def test_parse_guess(self):
        self.assertEqual(parse_guess("14"), 14)

    def test_parse_natural_guess(self):
        self.assertEqual(
            parse_guess("my guess is 14"), 14
        )

    def test_invalid_guess(self):
        with self.assertRaises(ValueError):
            parse_guess("abc")

    def test_decimal_guess(self):
        with self.assertRaises(ValueError):
            parse_guess("14.5")

    def test_very_close_hint(self):
        self.assertIn(
            "very close",
            get_proximity_hint(13, self.game),
        )

    def test_close_hint(self):
        self.assertIn(
            "getting close",
            get_proximity_hint(10, self.game),
        )

    def test_far_hint(self):
        self.assertIn(
            "far away",
            get_proximity_hint(1, self.game),
        )

    def test_cancel_game(self):
        self.assertTrue(cancel_game(self.game))

        self.assertEqual(
            self.game.status, "cancelled"
        )

    def test_win_rate(self):
        stats = GameStats(
            games_played=5,
            games_won=3,
            games_lost=1,
            games_cancelled=1,
        )

        self.assertEqual(stats.win_rate, 75.0)


if __name__ == "__main__":
    unittest.main()
