
import unittest

from features.activation import (
    step_activation,
    sigmoid_activation,
    relu_activation,
    apply_activation,
)


class TestActivation(unittest.TestCase):

    def test_step_positive(self):

        self.assertEqual(
            step_activation(2), 1
        )

    def test_step_negative(self):

        self.assertEqual(
            step_activation(-2), 0
        )

    def test_step_zero(self):

        self.assertEqual(
            step_activation(0), 0
        )

    def test_sigmoid_zero(self):

        self.assertAlmostEqual(
            sigmoid_activation(0), 0.5
        )

    def test_sigmoid_positive(self):

        self.assertGreater(
            sigmoid_activation(2), 0.5
        )

    def test_sigmoid_negative(self):

        self.assertLess(
            sigmoid_activation(-2), 0.5
        )

    def test_sigmoid_extreme_values(self):

        self.assertAlmostEqual(
            sigmoid_activation(1000), 1.0
        )

        self.assertAlmostEqual(
            sigmoid_activation(-1000), 0.0
        )

    def test_relu_positive(self):

        self.assertEqual(
            relu_activation(5), 5
        )

    def test_relu_negative(self):

        self.assertEqual(
            relu_activation(-5), 0
        )

    def test_relu_zero(self):

        self.assertEqual(
            relu_activation(0), 0
        )

    def test_activation_dispatch(self):

        self.assertEqual(
            apply_activation(2, "step"), 1
        )

        self.assertEqual(
            apply_activation(-2, "relu"), 0
        )

        self.assertAlmostEqual(
            apply_activation(0, "sigmoid"), 0.5
        )

    def test_invalid_activation(self):

        with self.assertRaises(ValueError):

            apply_activation(2, "unknown")


if __name__ == "__main__":
    unittest.main()
