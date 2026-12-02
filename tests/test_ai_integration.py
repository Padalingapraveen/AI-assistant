
import unittest

from core.assistant import process_command
from core.session import Session


class TestAIIntegration(unittest.TestCase):

    def setUp(self):

        self.session = Session(
            user_name="Alex"
        )

    def test_recommendation_command(self):

        response = process_command(
            "recommend", self.session
        )

        self.assertTrue(response.success)

        self.assertEqual(
            response.intent,
            "recommendation",
        )

    def test_recommendation_explanation(self):

        process_command(
            "recommend", self.session
        )

        response = process_command(
            "explain", self.session
        )

        self.assertIn(
            "Current hour",
            response.message,
        )

    def test_personalized_recommendation(self):

        process_command("joke", self.session)

        process_command("joke", self.session)

        response = process_command(
            "personalized recommendation",
            self.session,
        )

        self.assertEqual(
            response.metadata["category"],
            "joke",
        )

    def test_classification_command(self):

        response = process_command(
            "classify I love learning",
            self.session,
        )

        self.assertTrue(response.success)

        self.assertEqual(
            response.metadata["label"],
            "positive",
        )

    def test_classification_guidance(self):

        response = process_command(
            "classify", self.session
        )

        self.assertEqual(
            response.metadata["status"],
            "awaiting_text",
        )

    def test_classification_priority(self):

        response = process_command(
            "classify I love this game",
            self.session,
        )

        self.assertEqual(
            response.intent,
            "classification",
        )

        self.assertFalse(
            self.session.has_active_game()
        )

    def test_decision_tree_command(self):

        response = process_command(
            "decision tree 3 8",
            self.session,
        )

        self.assertEqual(
            response.metadata["activity"],
            "Rest and recharge",
        )

    def test_invalid_decision_tree(self):

        response = process_command(
            "decision tree 0 11",
            self.session,
        )

        self.assertFalse(response.success)

        self.assertTrue(self.session.is_active)

    def test_ai_concepts_menu(self):

        response = process_command(
            "ai concepts", self.session
        )

        self.assertIn(
            "AI AND ML LEARNING LAB",
            response.message,
        )

    def test_learn_concept(self):

        response = process_command(
            "learn machine learning",
            self.session,
        )

        self.assertTrue(response.success)

        self.assertEqual(
            response.intent, "ai_learning"
        )

        self.assertIn(
            "patterns",
            response.message,
        )


if __name__ == "__main__":
    unittest.main()
