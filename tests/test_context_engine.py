
import unittest

from core.session import Session

from core.context_engine import (
    is_negated_command,
    resolve_contextual_arithmetic,
    resolve_content_follow_up,
    resolve_pending_context,
    prepare_clarification,
    process_context,
)

from core.intent_engine import detect_intent


class TestContextEngine(unittest.TestCase):

    def setUp(self):
        self.session = Session(user_name="Alex")
        self.session.last_calculation_result = 50

    def test_context_addition(self):
        response = resolve_contextual_arithmetic(
            "add 10 to that", self.session
        )
        self.assertEqual(response.metadata["result"], 60)

    def test_context_subtraction(self):
        response = resolve_contextual_arithmetic(
            "subtract 10 from that", self.session
        )
        self.assertEqual(response.metadata["result"], 40)

    def test_context_multiplication(self):
        response = resolve_contextual_arithmetic(
            "multiply that by 2", self.session
        )
        self.assertEqual(response.metadata["result"], 100)

    def test_context_division(self):
        response = resolve_contextual_arithmetic(
            "divide that by 5", self.session
        )
        self.assertEqual(response.metadata["result"], 10)

    def test_context_decimal(self):
        response = resolve_contextual_arithmetic(
            "multiply that by 0.5", self.session
        )
        self.assertEqual(response.metadata["result"], 25)

    def test_context_negative_operand(self):
        response = resolve_contextual_arithmetic(
            "add -10 to that", self.session
        )
        self.assertEqual(response.metadata["result"], 40)

    def test_context_zero_division(self):
        response = resolve_contextual_arithmetic(
            "divide that by 0", self.session
        )
        self.assertFalse(response.success)
        self.assertEqual(
            self.session.last_calculation_result, 50
        )

    def test_context_missing_result(self):
        self.session.last_calculation_result = None

        response = resolve_contextual_arithmetic(
            "multiply that by 2", self.session
        )
        self.assertFalse(response.success)

    def test_context_unrelated_command(self):
        response = resolve_contextual_arithmetic(
            "hello", self.session
        )
        self.assertIsNone(response)

    def test_context_result_update(self):
        resolve_contextual_arithmetic(
            "multiply that by 2", self.session
        )
        self.assertEqual(
            self.session.last_calculation_result, 100
        )

    def test_content_follow_up(self):
        self.session.last_content_category = "joke"

        response = resolve_content_follow_up(
            "another one", self.session
        )
        self.assertEqual(response.intent, "joke")
        self.assertTrue(response.success)

    def test_content_missing_context(self):
        response = resolve_content_follow_up(
            "another one", self.session
        )
        self.assertFalse(response.success)

    def test_negation(self):
        self.assertTrue(
            is_negated_command("don't exit")
        )

    def test_negation_long_form(self):
        self.assertTrue(
            is_negated_command("do not calculate 5 + 5")
        )

    def test_positive_command(self):
        self.assertFalse(
            is_negated_command("calculate 5 + 5")
        )

    def test_pending_suggestion(self):
        result = detect_intent("calclate")

        response = prepare_clarification(
            result, self.session
        )
        self.assertEqual(
            self.session.pending_suggestion,
            "calculate",
        )
        self.assertEqual(
            response.metadata["status"],
            "awaiting_confirmation",
        )

    def test_confirm_suggestion(self):
        self.session.set_pending_suggestion("time")

        response = resolve_pending_context(
            "yes", self.session
        )
        self.assertEqual(response.intent, "time")
        self.assertIsNone(
            self.session.pending_suggestion
        )

    def test_reject_suggestion(self):
        self.session.set_pending_suggestion("time")

        resolve_pending_context("no", self.session)

        self.assertIsNone(
            self.session.pending_suggestion
        )
        self.assertEqual(
            self.session.rejected_suggestions, 1
        )

    def test_resolve_ambiguity(self):
        self.session.set_pending_ambiguity(
            ["date", "time"],
            "date and time",
        )

        response = resolve_pending_context(
            "date", self.session
        )

        self.assertEqual(response.intent, "date")
        self.assertEqual(
            self.session.resolved_ambiguities, 1
        )

    def test_clear_context(self):
        response = process_context(
            "clear context", self.session
        )

        self.assertTrue(response.success)
        self.assertIsNone(
            self.session.last_calculation_result
        )
        self.assertEqual(
            self.session.user_name, "Alex"
        )


if __name__ == "__main__":
    unittest.main()
