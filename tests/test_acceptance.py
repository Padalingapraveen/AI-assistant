
import unittest

from unittest.mock import patch

from core.assistant import (
    initialize_session,
    process_command,
)

from core.session import Session


class TestAcceptance(unittest.TestCase):

    def setUp(self):

        self.session = Session(
            user_name="Alex"
        )

    def send(self, command):

        return process_command(
            command,
            self.session,
        )

    # FR-01: Startup greeting

    def test_fr01_startup_greeting(self):

        with patch(
            "core.assistant.read_input",
            return_value="Alex",
        ):

            with patch(
                "builtins.print"
            ) as output:

                session = initialize_session()

        self.assertEqual(
            session.user_name,
            "Alex",
        )

        printed = " ".join(
            str(call)
            for call in output.call_args_list
        )

        self.assertIn(
            "Welcome",
            printed,
        )

    # FR-02: Name personalization

    def test_fr02_name_memory(self):

        for command in ("hello", "date", "time"):

            response = self.send(command)

            self.assertIn(
                "Alex",
                response.message,
            )

    # FR-03: Current date

    def test_fr03_date(self):

        response = self.send("date")

        self.assertTrue(response.success)

        self.assertEqual(
            response.intent,
            "date",
        )

    # FR-04: Current time

    def test_fr04_time(self):

        response = self.send("time")

        self.assertTrue(response.success)

        self.assertEqual(
            response.intent,
            "time",
        )

    # FR-05: Arithmetic

    def test_fr05_calculator(self):

        cases = (

            ("calculate 12 + 8", 20),

            ("calculate 12 - 8", 4),

            ("calculate 12 * 8", 96),

            ("calculate 12 / 4", 3),
        )

        for command, expected in cases:

            with self.subTest(command=command):

                response = self.send(command)

                self.assertTrue(
                    response.success
                )

                self.assertEqual(
                    response.metadata["result"],
                    expected,
                )

        self.assertFalse(

            self.send(
                "calculate 5 / 0"
            ).success

        )

    # FR-06: Motivational quotes

    def test_fr06_quotes(self):

        quotes = {

            self.send("quote").metadata["content"]

            for _ in range(5)
        }

        self.assertGreaterEqual(
            len(quotes),
            2,
        )

    # FR-07: Random jokes

    def test_fr07_jokes(self):

        jokes = {

            self.send("joke").metadata["content"]

            for _ in range(5)
        }

        self.assertGreaterEqual(
            len(jokes),
            2,
        )

    # FR-08: Random facts

    def test_fr08_facts(self):

        facts = {

            self.send("fact").metadata["content"]

            for _ in range(5)
        }

        self.assertGreaterEqual(
            len(facts),
            2,
        )

    # FR-09: Guessing game

    def test_fr09_guessing_game(self):

        response = self.send("game")

        self.assertTrue(response.success)

        game = self.session.active_game

        game.secret_number = 10

        low = self.send("5")

        self.assertIn(
            "low",
            low.message.lower(),
        )

        high = self.send("15")

        self.assertIn(
            "high",
            high.message.lower(),
        )

        win = self.send("10")

        self.assertEqual(
            win.metadata["status"],
            "won",
        )

        # Verify limited attempts.

        self.send("game")

        game = self.session.active_game

        game.secret_number = game.maximum

        for guess in range(
            game.minimum,
            game.minimum + game.max_attempts,
        ):

            response = self.send(str(guess))

        self.assertEqual(
            response.metadata["status"],
            "lost",
        )

    # FR-10: Help menu

    def test_fr10_help(self):

        response = self.send("help")

        self.assertTrue(response.success)

        for command in (

            "date",
            "time",
            "calculate",
            "quote",
            "joke",
            "fact",
            "game",
            "recommend",
            "perceptron",
            "help",
            "exit",
        ):

            self.assertIn(
                command,
                response.message.lower(),
            )

    # FR-11: Graceful exit

    def test_fr11_exit(self):

        for command in (
            "exit",
            "quit",
            "bye",
        ):

            session = Session(
                user_name="Alex"
            )

            response = process_command(
                command,
                session,
            )

            self.assertTrue(
                response.should_exit
            )

            self.assertFalse(
                session.is_active
            )

    # FR-12: Unknown input

    def test_fr12_unknown_input(self):

        response = self.send("asdkfj")

        self.assertFalse(response.success)

        self.assertEqual(
            response.intent,
            "unknown",
        )

        self.assertTrue(
            self.session.is_active
        )

    # FR-13: Activity recommendation

    def test_fr13_recommendation(self):

        response = self.send("recommend")

        self.assertTrue(response.success)

        self.assertEqual(
            response.intent,
            "recommendation",
        )

        self.assertTrue(
            response.message.strip()
        )

    # FR-14: Perceptron demonstration

    def test_fr14_perceptron(self):

        positive = self.send(
            "perceptron 2 1 3"
        )

        negative = self.send(
            "perceptron 2 1"
        )

        self.assertEqual(
            positive.metadata["output"],
            1,
        )

        self.assertEqual(
            negative.metadata["output"],
            0,
        )

        self.assertAlmostEqual(
            positive.metadata["weighted_sum"],
            2.1,
        )


if __name__ == "__main__":

    unittest.main()
