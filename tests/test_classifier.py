
import unittest

from config.settings import (
    MAX_CLASSIFICATION_LENGTH,
)

from features.classifier import (
    extract_features,
    classify_text,
    classify_score,
)


class TestClassifier(unittest.TestCase):

    def test_positive_text(self):

        result = classify_text(
            "I love learning"
        )

        self.assertEqual(
            result.label, "positive"
        )

    def test_negative_text(self):

        result = classify_text(
            "I feel sad"
        )

        self.assertEqual(
            result.label, "negative"
        )

    def test_neutral_text(self):

        result = classify_text(
            "I have a book"
        )

        self.assertEqual(
            result.label, "neutral"
        )

    def test_positive_score(self):

        self.assertEqual(
            classify_text("excellent").score,
            3,
        )

    def test_negative_score(self):

        self.assertEqual(
            classify_text("terrible").score,
            -3,
        )

    def test_mixed_sentiment(self):

        result = classify_text(
            "love tired"
        )

        self.assertEqual(result.score, 1)

        self.assertEqual(
            result.label, "positive"
        )

    def test_balanced_sentiment(self):

        result = classify_text("good bad")

        self.assertEqual(result.score, 0)

        self.assertEqual(
            result.label, "neutral"
        )

    def test_repeated_features(self):

        result = classify_text(
            "happy happy"
        )

        self.assertEqual(result.score, 4)

    def test_case_insensitive(self):

        self.assertEqual(
            classify_text("HAPPY").label,
            "positive",
        )

    def test_punctuation(self):

        self.assertEqual(
            classify_text("Amazing!").score,
            3,
        )

    def test_feature_extraction(self):

        self.assertEqual(
            extract_features("I love AI"),
            ["i", "love", "ai"],
        )

    def test_empty_text(self):

        with self.assertRaises(ValueError):
            classify_text("")

    def test_invalid_type(self):

        with self.assertRaises(ValueError):
            classify_text(123)

    def test_long_text(self):

        with self.assertRaises(ValueError):

            classify_text(
                "a" * (
                    MAX_CLASSIFICATION_LENGTH + 1
                )
            )

    def test_score_thresholds(self):

        self.assertEqual(
            classify_score(1), "positive"
        )

        self.assertEqual(
            classify_score(-1), "negative"
        )

        self.assertEqual(
            classify_score(0), "neutral"
        )


if __name__ == "__main__":
    unittest.main()
