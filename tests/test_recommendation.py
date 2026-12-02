
import unittest

from datetime import datetime

from features.recommendation import (
    recommend_activity,
    recommend_personalized,
)


class TestRecommendation(unittest.TestCase):

    def at_hour(self, hour):

        return datetime(
            2026, 1, 1, hour, 0
        )

    def test_morning(self):

        result = recommend_activity(
            self.at_hour(8)
        )

        self.assertEqual(
            result.category, "morning"
        )

    def test_afternoon(self):

        result = recommend_activity(
            self.at_hour(14)
        )

        self.assertEqual(
            result.category, "afternoon"
        )

    def test_evening(self):

        result = recommend_activity(
            self.at_hour(18)
        )

        self.assertEqual(
            result.category, "evening"
        )

    def test_night(self):

        result = recommend_activity(
            self.at_hour(23)
        )

        self.assertEqual(
            result.category, "night"
        )

    def test_morning_boundary(self):

        self.assertEqual(
            recommend_activity(
                self.at_hour(5)
            ).category,
            "morning",
        )

    def test_afternoon_boundary(self):

        self.assertEqual(
            recommend_activity(
                self.at_hour(12)
            ).category,
            "afternoon",
        )

    def test_evening_boundary(self):

        self.assertEqual(
            recommend_activity(
                self.at_hour(17)
            ).category,
            "evening",
        )

    def test_night_boundary(self):

        self.assertEqual(
            recommend_activity(
                self.at_hour(21)
            ).category,
            "night",
        )

    def test_explanation(self):

        result = recommend_activity(
            self.at_hour(14)
        )

        self.assertIn(
            "Current hour = 14",
            result.explanation,
        )

    def test_personalized_preference(self):

        result = recommend_personalized({
            "joke": 5,
            "fact": 2,
        })

        self.assertEqual(
            result.category, "joke"
        )

        self.assertEqual(
            result.suggested_command, "joke"
        )

    def test_empty_preference_fallback(self):

        result = recommend_personalized(
            {},
            self.at_hour(8),
        )

        self.assertEqual(
            result.category, "morning"
        )

    def test_tied_preference_fallback(self):

        result = recommend_personalized(
            {"joke": 2, "fact": 2},
            self.at_hour(18),
        )

        self.assertEqual(
            result.category, "evening"
        )


if __name__ == "__main__":
    unittest.main()
