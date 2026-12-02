
import unittest

from core.assistant import process_command

from core.session import Session


class TestDLIntegration(unittest.TestCase):

    def setUp(self):

        self.session = Session(
            user_name="Alex"
        )

    def test_perceptron_guidance(self):

        response = process_command(
            "perceptron",
            self.session,
        )

        self.assertTrue(response.success)

        self.assertEqual(
            response.metadata["status"],
            "awaiting_inputs",
        )

    def test_perceptron_command(self):

        response = process_command(
            "perceptron 2 1 3",
            self.session,
        )

        self.assertTrue(response.success)

        self.assertEqual(
            response.intent,
            "perceptron",
        )

        self.assertEqual(
            response.metadata["output"],
            1,
        )

    def test_sigmoid_command(self):

        response = process_command(
            "neuron sigmoid 2 1 3",
            self.session,
        )

        self.assertAlmostEqual(
            response.metadata["output"],
            0.8909031788,
        )

    def test_relu_command(self):

        response = process_command(
            "neuron relu 2 1 3",
            self.session,
        )

        self.assertAlmostEqual(
            response.metadata["output"],
            2.1,
        )

    def test_invalid_neuron_input(self):

        response = process_command(
            "perceptron abc 2",
            self.session,
        )

        self.assertFalse(response.success)

        self.assertTrue(
            self.session.is_active
        )

    def test_logic_gate_command(self):

        response = process_command(
            "logic and 1 1",
            self.session,
        )

        self.assertEqual(
            response.intent,
            "logic_gate",
        )

        self.assertEqual(
            response.metadata["output"],
            1,
        )

    def test_xor_command(self):

        response = process_command(
            "logic xor 1 0",
            self.session,
        )

        self.assertEqual(
            response.metadata["output"],
            1,
        )

    def test_network_command(self):

        response = process_command(
            "network 1 1",
            self.session,
        )

        self.assertEqual(
            response.intent,
            "neural_network",
        )

        self.assertEqual(
            response.metadata["output"],
            0,
        )

    def test_invalid_network_input(self):

        response = process_command(
            "network 2 1",
            self.session,
        )

        self.assertFalse(response.success)

        self.assertTrue(
            self.session.is_active
        )

    def test_neuron_explanation(self):

        process_command(
            "perceptron 2 1 3",
            self.session,
        )

        response = process_command(
            "explain",
            self.session,
        )

        self.assertIn(
            "Weighted contributions",
            response.message,
        )

        self.assertIn(
            "Weighted sum",
            response.message,
        )


if __name__ == "__main__":
    unittest.main()
