import unittest

from core.intent_engine import (
    detect_intent,
    suggest_command,
)


class TestIntentEngine(unittest.TestCase):

    def test_exact_match(self):
        result = detect_intent("time")

        self.assertEqual(result.intent, "time")
        self.assertEqual(result.score, 100)
        self.assertEqual(result.method, "exact")

    def test_pattern_match(self):
        result = detect_intent("what time is it")

        self.assertEqual(result.intent, "time")
        self.assertEqual(result.score, 90)
        self.assertEqual(result.method, "pattern")

    def test_keyword_match(self):
        result = detect_intent("current time please")

        self.assertEqual(result.intent, "time")
        self.assertEqual(result.score, 60)
        self.assertEqual(result.method, "keyword")

    def test_multiple_keywords(self):
        result = detect_intent("time clock please")

        self.assertEqual(result.intent, "time")
        self.assertEqual(result.score, 70)

    def test_keyword_score_cap(self):
        result = detect_intent(
            "quote motivation motivational inspire"
        )

        self.assertEqual(result.intent, "quote")
        self.assertEqual(result.score, 80)

    def test_normalized_input(self):
        result = detect_intent("  TIME???  ")

        self.assertEqual(result.intent, "time")
        self.assertEqual(result.normalized_input, "time")

    def test_greeting(self):
        self.assertEqual(
            detect_intent("hello nexora").intent,
            "greeting"
        )

    def test_date(self):
        self.assertEqual(
            detect_intent("what is today's date").intent,
            "date"
        )

    def test_calculator(self):
        self.assertEqual(
            detect_intent("calculate 25 + 10").intent,
            "calculator"
        )

    def test_direct_arithmetic(self):
        self.assertEqual(
            detect_intent("25 * 4").intent,
            "calculator"
        )

    def test_negative_arithmetic(self):
        self.assertEqual(
            detect_intent("-25 + 10.5").intent,
            "calculator"
        )

    def test_natural_language_arithmetic(self):
        self.assertEqual(
            detect_intent("what is 25 multiplied by 4").intent,
            "calculator"
        )

    def test_quote(self):
        self.assertEqual(
            detect_intent("motivate me").intent,
            "quote"
        )

    def test_joke(self):
        self.assertEqual(
            detect_intent("make me laugh").intent,
            "joke"
        )

    def test_fact(self):
        self.assertEqual(
            detect_intent(
                "teach me something interesting"
            ).intent,
            "fact"
        )

    def test_game(self):
        self.assertEqual(
            detect_intent("let's play a game").intent,
            "game"
        )

    def test_recommendation(self):
        self.assertEqual(
            detect_intent("what should i do now").intent,
            "recommendation"
        )

    def test_perceptron(self):
        self.assertEqual(
            detect_intent("run the perceptron demo").intent,
            "perceptron"
        )

    def test_help(self):
        self.assertEqual(
            detect_intent("what can you do").intent,
            "help"
        )

    def test_exit(self):
        self.assertEqual(
            detect_intent("goodbye").intent,
            "exit"
        )

    def test_explain(self):
        self.assertEqual(
            detect_intent("explain your last decision").intent,
            "explain"
        )

    def test_unknown_command(self):
        result = detect_intent("xyzabc")

        self.assertEqual(result.intent, "unknown")
        self.assertEqual(result.score, 0)

    def test_empty_input(self):
        self.assertEqual(
            detect_intent("").intent,
            "unknown"
        )

    def test_ambiguous_intent(self):
        result = detect_intent("tell me the date and time")

        self.assertTrue(result.ambiguous)
        self.assertEqual(result.intent, "ambiguous")

        names = {
            candidate.intent
            for candidate in result.candidates
        }

        self.assertEqual(names, {"date", "time"})

    def test_exact_match_priority(self):
        result = detect_intent("guessing game")

        self.assertEqual(result.intent, "game")
        self.assertEqual(result.score, 100)

    def test_typo_suggestion(self):
        result = detect_intent("calclate")

        self.assertEqual(result.intent, "unknown")
        self.assertEqual(result.suggestion, "calculate")

    def test_direct_suggestion(self):
        self.assertEqual(
            suggest_command("jkoe"),
            "joke"
        )

    def test_no_suggestion(self):
        self.assertIsNone(
            suggest_command("xyzabc")
        )

    def test_no_substring_match(self):
        self.assertEqual(
            detect_intent("this").intent,
            "unknown"
        )

    def test_no_accidental_exit(self):
        self.assertNotEqual(
            detect_intent("do not exit").intent,
            "exit"
        )

    def test_explanation(self):
        result = detect_intent("time")

        self.assertIn("exact", result.explanation)
        self.assertIn("100", result.explanation)

    def test_candidate_ranking(self):
        result = detect_intent("calculate time")

        self.assertEqual(result.intent, "calculator")

        scores = [
            candidate.score
            for candidate in result.candidates
        ]

        self.assertEqual(
            scores,
            sorted(scores, reverse=True)
        )


if __name__ == "__main__":
    unittest.main()