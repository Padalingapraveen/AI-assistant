
import unittest

from config.settings import (

    MAX_COMMAND_LENGTH,

    MAX_NAME_LENGTH,

    MAX_HISTORY_SIZE,

    MAX_OPERAND_ABSOLUTE_VALUE,

    MAX_NEURAL_INPUT_VALUE,
)

from utils.validators import (
    validate_command,
    validate_name,
)

from features.calculator import calculate

from features.perceptron import perceptron_demo

from features.game import (
    create_game,
    evaluate_guess,
)

from core.session import Session


class TestBoundaries(unittest.TestCase):

    def test_command_exact_limit(self):

        command = "a" * MAX_COMMAND_LENGTH

        self.assertEqual(
            validate_command(command),
            command,
        )

    def test_command_above_limit(self):

        with self.assertRaises(ValueError):

            validate_command(
                "a" * (MAX_COMMAND_LENGTH + 1)
            )

    def test_name_exact_limit(self):

        name = "A" * MAX_NAME_LENGTH

        self.assertEqual(
            validate_name(name),
            name,
        )

    def test_name_above_limit(self):

        with self.assertRaises(ValueError):

            validate_name(
                "A" * (MAX_NAME_LENGTH + 1)
            )

    def test_calculator_operand_limit(self):

        result = calculate(
            MAX_OPERAND_ABSOLUTE_VALUE,
            "+",
            0,
        )

        self.assertEqual(
            result,
            MAX_OPERAND_ABSOLUTE_VALUE,
        )

    def test_calculator_above_operand_limit(self):

        with self.assertRaises(ValueError):

            calculate(
                MAX_OPERAND_ABSOLUTE_VALUE + 1,
                "+",
                0,
            )

    def test_neural_input_limit(self):

        result = perceptron_demo([
            MAX_NEURAL_INPUT_VALUE,
            0,
        ])

        self.assertEqual(
            result.inputs[0],
            MAX_NEURAL_INPUT_VALUE,
        )

    def test_neural_above_input_limit(self):

        with self.assertRaises(ValueError):

            perceptron_demo([
                MAX_NEURAL_INPUT_VALUE + 1,
                0,
            ])

    def test_game_range_boundaries(self):

        game = create_game(
            "easy",
            secret_number=10,
        )

        for guess in (
            game.minimum - 1,
            game.maximum + 1,
        ):

            result = evaluate_guess(
                game,
                guess,
            )

            self.assertFalse(result.success)

        self.assertEqual(
            game.attempts_used,
            0,
        )

        for guess in (
            game.minimum,
            game.maximum,
        ):

            result = evaluate_guess(
                game,
                guess,
            )

            self.assertTrue(result.success)

    def test_history_capacity(self):

        session = Session(
            user_name="Tester"
        )

        for index in range(
            MAX_HISTORY_SIZE + 10
        ):

            session.record_command(
                f"command {index}",
                "unknown",
            )

        self.assertEqual(
            len(session.history),
            MAX_HISTORY_SIZE,
        )

        self.assertEqual(
            session.command_count,
            MAX_HISTORY_SIZE + 10,
        )

        self.assertEqual(
            session.history[0]["command"],
            "command 10",
        )


if __name__ == "__main__":

    unittest.main()
