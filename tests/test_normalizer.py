import unittest

from core.normalizer import normalize_text, tokenize


class TestNormalizer(unittest.TestCase):

    def test_lowercase(self):
        self.assertEqual(
            normalize_text("HELLO"), "hello"
        )

    def test_surrounding_spaces(self):
        self.assertEqual(
            normalize_text("   hello   "), "hello"
        )

    def test_multiple_spaces(self):
        self.assertEqual(
            normalize_text("tell   me   a joke"),
            "tell me a joke"
        )

    def test_punctuation(self):
        self.assertEqual(
            normalize_text("What is the time???"),
            "what is the time"
        )

    def test_multiplication_symbol(self):
        self.assertEqual(
            normalize_text("10 × 5"), "10 * 5"
        )

    def test_division_symbol(self):
        self.assertEqual(
            normalize_text("20 ÷ 4"), "20 / 4"
        )

    def test_negative_numbers(self):
        self.assertEqual(
            normalize_text("−10 + 2.5"),
            "-10 + 2.5"
        )

    def test_empty_input(self):
        self.assertEqual(normalize_text(""), "")

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            normalize_text(123)

    def test_tokenization(self):
        self.assertEqual(
            tokenize("What is the time?"),
            ["what", "is", "the", "time"]
        )


if __name__ == "__main__":
    unittest.main()