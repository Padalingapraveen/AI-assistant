
import unittest

from core.assistant import process_command

from core.session import Session


class TestEndToEnd(unittest.TestCase):

    def setUp(self):

        self.session = Session(
            user_name="Alex"
        )

    def send(self, command):

        return process_command(
            command,
            self.session,
        )

    def test_personalized_workflow(self):

        greeting = self.send("hello")

        date = self.send("date")

        time = self.send("time")

        for response in (
            greeting,
            date,
            time,
        ):

            self.assertTrue(response.success)

            self.assertIn(
                "Alex",
                response.message,
            )

    def test_contextual_calculation(self):

        self.send("calculate 20 + 30")

        response = self.send(
            "multiply that by 2"
        )

        self.assertTrue(response.success)

        self.assertEqual(
            self.session.last_calculation_result,
            100,
        )

    def test_calculation_error_recovery(self):

        self.send("calculate 10 + 5")

        invalid = self.send(
            "calculate 5 / 0"
        )

        self.assertFalse(invalid.success)

        self.assertEqual(
            self.session.last_calculation_result,
            15,
        )

        valid = self.send(
            "calculate 10 * 2"
        )

        self.assertTrue(valid.success)

        self.assertEqual(
            self.session.last_calculation_result,
            20,
        )

    def test_content_follow_up(self):

        first = self.send("joke")

        second = self.send("another one")

        self.assertEqual(
            second.intent,
            "joke",
        )

        self.assertNotEqual(
            first.metadata["content"],
            second.metadata["content"],
        )

    def test_typo_confirmation(self):

        suggestion = self.send("calclate")

        self.assertFalse(
            suggestion.success
        )

        response = self.send("yes")

        self.assertEqual(
            response.intent,
            "calculator",
        )

    def test_typo_rejection(self):

        self.send("calclate")

        self.send("no")

        response = self.send("time")

        self.assertEqual(
            response.intent,
            "time",
        )

        self.assertTrue(
            self.session.is_active
        )

    def test_ambiguity_resolution(self):

        response = self.send(
            "tell me the date and time"
        )

        self.assertEqual(
            response.intent,
            "ambiguous",
        )

        resolved = self.send("date")

        self.assertEqual(
            resolved.intent,
            "date",
        )

        self.assertTrue(resolved.success)

    def test_game_complete_workflow(self):

        self.send("game")

        self.session.active_game.secret_number = 12

        low = self.send("5")

        self.assertIn(
            "low",
            low.message.lower(),
        )

        win = self.send("12")

        self.assertEqual(
            win.metadata["status"],
            "won",
        )

        self.assertFalse(
            self.session.has_active_game()
        )

        self.assertEqual(
            self.session.game_stats.games_won,
            1,
        )

    def test_system_command_during_game(self):

        self.send("game")

        attempts = (
            self.session.active_game.attempts_used
        )

        response = self.send("version")

        self.assertEqual(
            response.intent,
            "version",
        )

        self.assertTrue(
            self.session.has_active_game()
        )

        self.assertEqual(
            self.session.active_game.attempts_used,
            attempts,
        )

    def test_recommendation_and_explanation(self):

        response = self.send("recommend")

        self.assertTrue(response.success)

        self.assertEqual(
            response.intent,
            "recommendation",
        )

        explanation = self.send("explain")

        self.assertTrue(
            explanation.success
        )

        self.assertTrue(
            explanation.message.strip()
        )

    def test_neuron_and_explanation(self):

        response = self.send(
            "perceptron 2 1 3"
        )

        self.assertEqual(
            response.metadata["output"],
            1,
        )

        explanation = self.send("explain")

        self.assertIn(
            "Weighted contributions",
            explanation.message,
        )

    def test_neural_error_recovery(self):

        invalid = self.send(
            "perceptron nan 2"
        )

        self.assertFalse(invalid.success)

        valid = self.send(
            "network 1 0"
        )

        self.assertTrue(valid.success)

        self.assertEqual(
            valid.metadata["output"],
            1,
        )

    def test_session_isolation(self):

        self.send("calculate 10 + 20")

        other = Session(
            user_name="Sam"
        )

        self.assertIsNone(
            other.last_calculation_result
        )

        self.assertEqual(
            other.command_count,
            0,
        )

        self.assertNotEqual(
            self.session.user_name,
            other.user_name,
        )

    def test_exit_during_game(self):

        self.send("game")

        response = self.send("exit")

        self.assertTrue(
            response.should_exit
        )

        self.assertFalse(
            self.session.is_active
        )

        self.assertFalse(
            self.session.has_active_game()
        )

    def test_complete_mixed_session(self):

        commands = (

            "hello",

            "date",

            "calculate 5 + 5",

            "multiply that by 3",

            "quote",

            "another one",

            "perceptron 2 1 3",

            "logic xor 1 0",

            "network 1 1",

            "about",

            "version",

            "diagnostics",

            "help neural",

        )

        for command in commands:

            with self.subTest(command=command):

                response = self.send(command)

                self.assertTrue(
                    response.success,
                    response.message,
                )

                self.assertTrue(
                    self.session.is_active
                )

        self.assertEqual(
            self.session.last_calculation_result,
            30,
        )

        response = self.send("exit")

        self.assertTrue(
            response.should_exit
        )


if __name__ == "__main__":

    unittest.main()
