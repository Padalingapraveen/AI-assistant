
import unittest

from features.decision_tree import (
    validate_rating,
    evaluate_decision_tree,
)


class TestDecisionTree(unittest.TestCase):

    def test_low_energy(self):

        result = evaluate_decision_tree(2, 8)

        self.assertEqual(
            result.activity,
            "Rest and recharge",
        )

    def test_high_workload(self):

        result = evaluate_decision_tree(6, 9)

        self.assertEqual(
            result.activity,
            "Prioritize important tasks",
        )

    def test_learning_activity(self):

        result = evaluate_decision_tree(7, 3)

        self.assertEqual(
            result.activity,
            "Learn a new skill",
        )

    def test_energy_boundary(self):

        result = evaluate_decision_tree(4, 8)

        self.assertEqual(
            result.activity,
            "Prioritize important tasks",
        )

    def test_workload_boundary(self):

        result = evaluate_decision_tree(6, 7)

        self.assertEqual(
            result.activity,
            "Prioritize important tasks",
        )

    def test_minimum_rating(self):

        self.assertEqual(
            validate_rating(1, "Energy"), 1
        )

    def test_maximum_rating(self):

        self.assertEqual(
            validate_rating(10, "Energy"), 10
        )

    def test_below_minimum(self):

        with self.assertRaises(ValueError):
            evaluate_decision_tree(0, 5)

    def test_above_maximum(self):

        with self.assertRaises(ValueError):
            evaluate_decision_tree(5, 11)

    def test_boolean_rating(self):

        with self.assertRaises(ValueError):
            evaluate_decision_tree(True, 5)

    def test_decimal_rating(self):

        with self.assertRaises(ValueError):
            evaluate_decision_tree(5.5, 5)

    def test_decision_path(self):

        result = evaluate_decision_tree(6, 8)

        self.assertEqual(
            len(result.decision_path), 3
        )

        self.assertIn(
            "Leaf:",
            result.decision_path[-1],
        )

    def test_explanation(self):

        result = evaluate_decision_tree(3, 8)

        self.assertIn(
            "Energy=3",
            result.explanation,
        )

        self.assertIn(
            "Decision path",
            result.explanation,
        )


if __name__ == "__main__":
    unittest.main()
