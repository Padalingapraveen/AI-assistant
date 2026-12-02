
import unittest

from features.perceptron import (
    evaluate_neuron,
    perceptron_demo,
    validate_neural_value,
)


class TestPerceptron(unittest.TestCase):

    def test_three_inputs(self):

        result = perceptron_demo([2, 1, 3])

        self.assertAlmostEqual(
            result.weighted_sum, 2.1
        )

        self.assertEqual(result.output, 1)

    def test_two_inputs(self):

        result = perceptron_demo([2, 1])

        self.assertAlmostEqual(
            result.weighted_sum, -0.3
        )

        self.assertEqual(result.output, 0)

    def test_negative_output(self):

        result = perceptron_demo([0, 0, 0])

        self.assertEqual(result.output, 0)

    def test_zero_boundary(self):

        result = evaluate_neuron(
            [1, 1],
            [1, 1],
            -2,
        )

        self.assertEqual(result.weighted_sum, 0)

        self.assertEqual(result.output, 0)

    def test_contributions(self):

        result = perceptron_demo([2, 1, 3])

        for actual, expected in zip(
            result.contributions,
            (1.0, -0.3, 2.4),
        ):

            self.assertAlmostEqual(
                actual, expected
            )

    def test_sigmoid_output(self):

        result = perceptron_demo(
            [2, 1, 3],
            "sigmoid",
        )

        self.assertAlmostEqual(
            result.output,
            0.8909031788,
        )

    def test_relu_output(self):

        result = perceptron_demo(
            [2, 1, 3],
            "relu",
        )

        self.assertAlmostEqual(
            result.output, 2.1
        )

    def test_custom_weights(self):

        result = evaluate_neuron(
            [2, 3],
            [1, 2],
            -1,
        )

        self.assertEqual(
            result.weighted_sum, 7
        )

    def test_empty_inputs(self):

        with self.assertRaises(ValueError):

            evaluate_neuron([], [], 0)

    def test_mismatched_weights(self):

        with self.assertRaises(ValueError):

            evaluate_neuron(
                [1, 2],
                [1],
                0,
            )

    def test_too_few_demo_inputs(self):

        with self.assertRaises(ValueError):

            perceptron_demo([1])

    def test_too_many_demo_inputs(self):

        with self.assertRaises(ValueError):

            perceptron_demo([1, 2, 3, 4])

    def test_invalid_numeric_values(self):

        for value in (
            "abc",
            True,
            float("nan"),
            float("inf"),
        ):

            with self.subTest(value=value):

                with self.assertRaises(ValueError):

                    validate_neural_value(value)

    def test_input_limit(self):

        with self.assertRaises(ValueError):

            perceptron_demo([1001, 2])

    def test_explanation(self):

        result = perceptron_demo([2, 1, 3])

        self.assertIn(
            "Weighted contributions",
            result.explanation,
        )

        self.assertIn(
            "Bias",
            result.explanation,
        )

        self.assertIn(
            "Output",
            result.explanation,
        )


if __name__ == "__main__":
    unittest.main()
