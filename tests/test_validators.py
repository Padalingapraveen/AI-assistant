import unittest

from utils.validators import (
    validate_name,
    validate_command,
    validate_number,
)

from config.settings import (
    MAX_NAME_LENGTH,
    MAX_COMMAND_LENGTH,
)


class TestValidators(unittest.TestCase):

    def test_valid_name(self):
        self.assertEqual(
            validate_name(" Alex "), "Alex"
        )

    def test_empty_name(self):
        self.assertEqual(validate_name(""), "Guest")

    def test_numeric_name(self):
        with self.assertRaises(ValueError):
            validate_name("12345")

    def test_long_name(self):
        with self.assertRaises(ValueError):
            validate_name("A" * (MAX_NAME_LENGTH + 1))

    def test_invalid_name_type(self):
        with self.assertRaises(ValueError):
            validate_name(None)

    def test_valid_command(self):
        self.assertEqual(
            validate_command(" time "), "time"
        )

    def test_empty_command(self):
        with self.assertRaises(ValueError):
            validate_command("   ")

    def test_long_command(self):
        with self.assertRaises(ValueError):
            validate_command(
                "a" * (MAX_COMMAND_LENGTH + 1)
            )

    def test_control_character(self):
        with self.assertRaises(ValueError):
            validate_command("hello\x00")

    def test_valid_number(self):
        self.assertEqual(validate_number("25.5"), 25.5)

    def test_invalid_number(self):
        with self.assertRaises(ValueError):
            validate_number("abc")

    def test_nan(self):
        with self.assertRaises(ValueError):
            validate_number("nan")

    def test_infinity(self):
        with self.assertRaises(ValueError):
            validate_number("inf")

    def test_boolean(self):
        with self.assertRaises(ValueError):
            validate_number(True)


if __name__ == "__main__":
    unittest.main()