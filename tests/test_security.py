
import unittest

from unittest.mock import patch

from core.assistant import process_command

from core.session import Session

from config.settings import MAX_COMMAND_LENGTH

from utils.validators import (
    validate_command,
    validate_name,
    validate_number,
)


class TestSecurity(unittest.TestCase):

    def setUp(self):

        self.session = Session(
            user_name="SecurityTester"
        )

    def send(self, command):

        return process_command(
            command,
            self.session,
        )

    def test_python_expression_rejected(self):

        response = self.send(
            "calculate __import__('math').sqrt(4)"
        )

        self.assertFalse(response.success)

    def test_eval_not_executed(self):

        with patch("builtins.eval") as mocked:

            response = self.send(
                "calculate eval('2+2')"
            )

            mocked.assert_not_called()

        self.assertFalse(response.success)

    def test_exec_not_executed(self):

        with patch("builtins.exec") as mocked:

            response = self.send(
                "calculate exec('x=1')"
            )

            mocked.assert_not_called()

        self.assertFalse(response.success)

    def test_shell_like_input(self):

        response = self.send(
            "calculate 2 + 2; echo test"
        )

        self.assertFalse(response.success)

        self.assertTrue(
            self.session.is_active
        )

    def test_null_character(self):

        response = self.send("hello\x00")

        self.assertFalse(response.success)

    def test_terminal_escape_sequence(self):

        response = self.send(
            "hello\x1b[31m"
        )

        self.assertFalse(response.success)

    def test_embedded_newline(self):

        response = self.send(
            "hello\nexit"
        )

        self.assertFalse(response.success)

        self.assertTrue(
            self.session.is_active
        )

    def test_oversized_command(self):

        response = self.send(
            "a" * (MAX_COMMAND_LENGTH + 1)
        )

        self.assertFalse(response.success)

    def test_invalid_command_type(self):

        for value in (
            None,
            123,
            [],
            {},
            True,
        ):

            with self.subTest(value=value):

                response = self.send(value)

                self.assertFalse(
                    response.success
                )

    def test_invalid_name_control_character(self):

        with self.assertRaises(ValueError):

            validate_name("Alex\x1b[31m")

    def test_nonfinite_numbers(self):

        for value in (
            "nan",
            "inf",
            "-inf",
            float("nan"),
            float("inf"),
        ):

            with self.subTest(value=value):

                with self.assertRaises(ValueError):

                    validate_number(value)

    def test_boolean_numeric_input(self):

        with self.assertRaises(ValueError):

            validate_number(True)

    def test_failed_calculation_preserves_state(self):

        self.send("calculate 10 + 20")

        response = self.send(
            "calculate 10 / 0"
        )

        self.assertFalse(response.success)

        self.assertEqual(
            self.session.last_calculation_result,
            30,
        )

    def test_negated_exit(self):

        self.send("do not exit")

        self.assertTrue(
            self.session.is_active
        )

    def test_unknown_input_does_not_exit(self):

        response = self.send(
            "unrecognizedcommandxyz"
        )

        self.assertFalse(response.success)

        self.assertFalse(
            response.should_exit
        )

        self.assertTrue(
            self.session.is_active
        )


if __name__ == "__main__":

    unittest.main()
