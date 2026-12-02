import unittest

from features.calculator import (
    extract_expression,
    parse_expression,
    calculate,
    solve_expression,
    format_number,
)

from config.settings import (
    MAX_OPERAND_ABSOLUTE_VALUE,
    MAX_EXPRESSION_LENGTH,
)


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(calculate(12, "+", 8), 20)

    def test_subtraction(self):
        self.assertEqual(calculate(12, "-", 8), 4)

    def test_multiplication(self):
        self.assertEqual(calculate(12, "*", 8), 96)

    def test_division(self):
        self.assertEqual(calculate(12, "/", 4), 3)

    def test_negative_numbers(self):
        self.assertEqual(calculate(-10, "+", 5), -5)

    def test_decimal_numbers(self):
        self.assertEqual(calculate(10.5, "/", 2), 5.25)

    def test_float_precision(self):
        self.assertAlmostEqual(
            calculate(0.1, "+", 0.2),
            0.3,
        )

    def test_zero_division(self):
        with self.assertRaises(ValueError):
            calculate(5, "/", 0)

    def test_negative_zero_division(self):
        with self.assertRaises(ValueError):
            calculate(5, "/", -0.0)

    def test_unsupported_operator(self):
        with self.assertRaises(ValueError):
            calculate(5, "%", 2)

    def test_parse_expression(self):
        self.assertEqual(
            parse_expression("25 * 4"),
            (25.0, "*", 4.0),
        )

    def test_parse_negative_expression(self):
        self.assertEqual(
            parse_expression("-25 + 10"),
            (-25.0, "+", 10.0),
        )

    def test_parse_decimal_expression(self):
        self.assertEqual(
            parse_expression(".5 + 1.5"),
            (0.5, "+", 1.5),
        )

    def test_command_prefix(self):
        self.assertEqual(
            extract_expression("calculate 12 + 8"),
            "12 + 8",
        )

    def test_natural_language_addition(self):
        result = solve_expression(
            "what is 20 plus 30"
        )

        self.assertEqual(result.result, 50)

    def test_natural_language_subtraction(self):
        result = solve_expression(
            "what is 50 minus 20"
        )

        self.assertEqual(result.result, 30)

    def test_natural_language_multiplication(self):
        result = solve_expression(
            "what is 25 multiplied by 4"
        )

        self.assertEqual(result.result, 100)

    def test_natural_language_division(self):
        result = solve_expression(
            "what is 50 divided by 2"
        )

        self.assertEqual(result.result, 25)

    def test_unicode_multiplication(self):
        result = solve_expression("10 × 5")

        self.assertEqual(result.result, 50)

    def test_unicode_division(self):
        result = solve_expression("20 ÷ 4")

        self.assertEqual(result.result, 5)

    def test_empty_expression(self):
        with self.assertRaises(ValueError):
            solve_expression("")

    def test_invalid_expression(self):
        with self.assertRaises(ValueError):
            solve_expression("calculate abc")

    def test_multiple_operations(self):
        with self.assertRaises(ValueError):
            solve_expression("2 + 3 * 4")

    def test_code_like_input(self):
        with self.assertRaises(ValueError):
            solve_expression("calculate print(123)")

    def test_long_expression(self):
        with self.assertRaises(ValueError):
            solve_expression(
                "9" * (MAX_EXPRESSION_LENGTH + 1)
            )

    def test_operand_limit(self):
        with self.assertRaises(ValueError):
            calculate(
                MAX_OPERAND_ABSOLUTE_VALUE + 1,
                "+",
                1,
            )

    def test_non_finite_number(self):
        with self.assertRaises(ValueError):
            calculate(float("inf"), "+", 1)

    def test_boolean_operand(self):
        with self.assertRaises(ValueError):
            calculate(True, "+", 1)

    def test_result_explanation(self):
        result = solve_expression("20 + 30")

        self.assertIn("Addition", result.explanation)
        self.assertIn("50", result.explanation)

    def test_number_formatting(self):
        self.assertEqual(format_number(50.0), "50")
        self.assertEqual(format_number(-0.0), "0")


if __name__ == "__main__":
    unittest.main()