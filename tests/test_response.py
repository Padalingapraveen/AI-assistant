import unittest

from core.response import Response


class TestResponse(unittest.TestCase):

    def test_default_response(self):
        response = Response(message="Hello")

        self.assertEqual(response.message, "Hello")
        self.assertTrue(response.success)
        self.assertFalse(response.should_exit)

    def test_error_response(self):
        response = Response(
            message="Invalid input",
            success=False,
        )

        self.assertFalse(response.success)

    def test_exit_response(self):
        response = Response(
            message="Goodbye",
            intent="exit",
            should_exit=True,
        )

        self.assertTrue(response.should_exit)

    def test_independent_metadata(self):
        first = Response(message="First")
        second = Response(message="Second")

        first.metadata["result"] = 50

        self.assertEqual(second.metadata, {})


if __name__ == "__main__":
    unittest.main()