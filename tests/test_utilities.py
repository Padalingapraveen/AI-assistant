import unittest

from core.assistant import process_command
from core.session import Session


class TestUtilityIntegration(unittest.TestCase):

    def setUp(self):
        self.session = Session(user_name="Alex")

    def test_date_command(self):
        response = process_command(
            "date", self.session
        )

        self.assertTrue(response.success)
        self.assertEqual(response.intent, "date")
        self.assertIn("Alex", response.message)

    def test_time_command(self):
        response = process_command(
            "what time is it", self.session
        )

        self.assertTrue(response.success)
        self.assertEqual(response.intent, "time")

    def test_24_hour_time(self):
        response = process_command(
            "time in 24-hour format",
            self.session,
        )

        self.assertEqual(
            response.metadata["format"],
            "24-hour",
        )

    def test_calculator_command(self):
        response = process_command(
            "calculate 20 + 30",
            self.session,
        )

        self.assertTrue(response.success)
        self.assertEqual(
            response.metadata["result"], 50
        )

    def test_calculation_memory(self):
        process_command(
            "calculate 25 * 4",
            self.session,
        )

        self.assertEqual(
            self.session.last_calculation_result,
            100,
        )

    def test_invalid_calculation(self):
        response = process_command(
            "calculate 5 / 0",
            self.session,
        )

        self.assertFalse(response.success)
        self.assertTrue(self.session.is_active)

    def test_previous_result_preserved(self):
        process_command(
            "calculate 20 + 30",
            self.session,
        )

        process_command(
            "calculate 5 / 0",
            self.session,
        )

        self.assertEqual(
            self.session.last_calculation_result,
            50,
        )

    def test_calculation_explanation(self):
        process_command(
            "calculate 20 + 30",
            self.session,
        )

        response = process_command(
            "explain", self.session
        )

        self.assertIn("Addition", response.message)
        self.assertIn("pattern", response.message)

    def test_calculator_guidance(self):
        response = process_command(
            "calculator", self.session
        )

        self.assertEqual(
            response.metadata["status"],
            "awaiting_expression",
        )

    def test_natural_language_calculation(self):
        response = process_command(
            "what is 25 multiplied by 4",
            self.session,
        )

        self.assertTrue(response.success)

        self.assertEqual(
            response.metadata["result"], 100
        )


if __name__ == "__main__":
    unittest.main()