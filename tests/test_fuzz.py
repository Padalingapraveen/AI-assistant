
import random

import string

import unittest

from config.settings import (
    FUZZ_TEST_SEED,
    FUZZ_TEST_ITERATIONS,
    MAX_COMMAND_LENGTH,
)

from core.assistant import process_command

from core.session import Session

from core.response import Response


class TestFuzz(unittest.TestCase):

    def setUp(self):

        self.random = random.Random(
            FUZZ_TEST_SEED
        )

    def check_input(self, command):

        # Use an independent session for each input.

        session = Session(
            user_name="FuzzTester"
        )

        response = process_command(
            command,
            session,
        )

        self.assertIsInstance(
            response,
            Response,
        )

        self.assertIsInstance(
            response.message,
            str,
        )

        self.assertTrue(
            response.message.strip()
        )

        return response

    def test_random_ascii_commands(self):

        alphabet = (
            string.ascii_letters
            + string.digits
            + string.punctuation
            + " "
        )

        for _ in range(FUZZ_TEST_ITERATIONS):

            length = self.random.randint(
                1,
                100,
            )

            command = "".join(

                self.random.choice(alphabet)

                for _ in range(length)
            )

            with self.subTest(command=command):

                self.check_input(command)

    def test_random_unicode_commands(self):

        alphabet = (
            "தமிழ்日本語你好éß"
            "😀🚀©✓×÷−"
        )

        for _ in range(100):

            command = "".join(

                self.random.choice(alphabet)

                for _ in range(
                    self.random.randint(1, 40)
                )
            )

            with self.subTest(command=command):

                self.check_input(command)

    def test_random_calculator_inputs(self):

        for _ in range(100):

            left = self.random.randint(
                -10000,
                10000,
            )

            right = self.random.randint(
                -10000,
                10000,
            )

            operator = self.random.choice(
                ["+", "-", "*", "/", "%", "**"]
            )

            command = (
                f"calculate {left} "
                f"{operator} {right}"
            )

            with self.subTest(command=command):

                self.check_input(command)

    def test_random_neural_inputs(self):

        values = [
            "0",
            "1",
            "-1",
            "1001",
            "nan",
            "inf",
            "abc",
            "1.5",
        ]

        for _ in range(100):

            arguments = " ".join(

                self.random.choice(values)

                for _ in range(
                    self.random.randint(1, 5)
                )
            )

            command = f"perceptron {arguments}"

            with self.subTest(command=command):

                self.check_input(command)

    def test_oversized_random_inputs(self):

        for _ in range(25):

            length = (
                MAX_COMMAND_LENGTH
                + self.random.randint(1, 1000)
            )

            command = "x" * length

            response = self.check_input(
                command
            )

            self.assertFalse(
                response.success
            )


if __name__ == "__main__":

    unittest.main()
