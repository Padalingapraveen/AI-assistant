
import unittest

from features.neural_network import (
    validate_binary_input,
    evaluate_logic_gate,
    forward_xor,
)


class TestNeuralNetwork(unittest.TestCase):

    def test_and_truth_table(self):

        for a, b, expected in (
            (0, 0, 0),
            (0, 1, 0),
            (1, 0, 0),
            (1, 1, 1),
        ):

            with self.subTest(a=a, b=b):

                result = evaluate_logic_gate(
                    "and", [a, b]
                )

                self.assertEqual(
                    result.output, expected
                )

    def test_or_truth_table(self):

        for a, b, expected in (
            (0, 0, 0),
            (0, 1, 1),
            (1, 0, 1),
            (1, 1, 1),
        ):

            result = evaluate_logic_gate(
                "or", [a, b]
            )

            self.assertEqual(
                result.output, expected
            )

    def test_not_truth_table(self):

        self.assertEqual(
            evaluate_logic_gate(
                "not", [0]
            ).output,
            1,
        )

        self.assertEqual(
            evaluate_logic_gate(
                "not", [1]
            ).output,
            0,
        )

    def test_nand_truth_table(self):

        for a, b, expected in (
            (0, 0, 1),
            (0, 1, 1),
            (1, 0, 1),
            (1, 1, 0),
        ):

            result = evaluate_logic_gate(
                "nand", [a, b]
            )

            self.assertEqual(
                result.output, expected
            )

    def test_nor_truth_table(self):

        for a, b, expected in (
            (0, 0, 1),
            (0, 1, 0),
            (1, 0, 0),
            (1, 1, 0),
        ):

            result = evaluate_logic_gate(
                "nor", [a, b]
            )

            self.assertEqual(
                result.output, expected
            )

    def test_xor_truth_table(self):

        for a, b, expected in (
            (0, 0, 0),
            (0, 1, 1),
            (1, 0, 1),
            (1, 1, 0),
        ):

            with self.subTest(a=a, b=b):

                self.assertEqual(
                    forward_xor(a, b).output,
                    expected,
                )

    def test_hidden_layer(self):

        result = forward_xor(1, 0)

        self.assertEqual(
            result.hidden_outputs, (1, 1)
        )

    def test_output_layer(self):

        result = forward_xor(1, 1)

        self.assertEqual(
            result.output_neuron.inputs,
            (1.0, 0.0),
        )

        self.assertEqual(result.output, 0)

    def test_invalid_gate(self):

        with self.assertRaises(ValueError):

            evaluate_logic_gate(
                "unknown", [1, 0]
            )

    def test_invalid_binary_input(self):

        with self.assertRaises(ValueError):

            validate_binary_input(2)

    def test_boolean_binary_input(self):

        with self.assertRaises(ValueError):

            validate_binary_input(True)

    def test_invalid_input_count(self):

        with self.assertRaises(ValueError):

            evaluate_logic_gate("and", [1])

    def test_network_explanation(self):

        result = forward_xor(1, 0)

        self.assertIn(
            "Hidden neuron 1",
            result.explanation,
        )

        self.assertIn(
            "Output neuron",
            result.explanation,
        )

        self.assertIn(
            "Final XOR output: 1",
            result.explanation,
        )


if __name__ == "__main__":
    unittest.main()
