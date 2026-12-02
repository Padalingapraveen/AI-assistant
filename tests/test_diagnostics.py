
import unittest

from config.intents import INTENTS

from config.command_catalog import CommandInfo

from core.router import HANDLERS

from core.diagnostics import (
    DiagnosticCheck,
    check_python_version,
    check_intent_structure,
    check_regex_patterns,
    check_duplicate_aliases,
    check_handler_registration,
    check_command_catalog,
    check_neural_computation,
    run_diagnostics,
    build_diagnostics_message,
)


class TestDiagnostics(unittest.TestCase):

    def test_python_compatibility(self):

        result = check_python_version()

        self.assertTrue(result.passed)

    def test_valid_intent_structure(self):

        result = check_intent_structure(
            INTENTS
        )

        self.assertTrue(result.passed)

    def test_invalid_intent_structure(self):

        result = check_intent_structure({

            "broken": {
                "exact": "not a tuple",
            },

        })

        self.assertFalse(result.passed)

    def test_valid_regex_patterns(self):

        result = check_regex_patterns(
            INTENTS
        )

        self.assertTrue(result.passed)

    def test_invalid_regex_pattern(self):

        result = check_regex_patterns({

            "broken": {
                "patterns": ("[",),
            },

        })

        self.assertFalse(result.passed)

    def test_duplicate_alias_detection(self):

        result = check_duplicate_aliases({

            "first": {
                "exact": ("hello",),
            },

            "second": {
                "exact": ("HELLO",),
            },

        })

        self.assertFalse(result.passed)

    def test_no_duplicate_aliases(self):

        result = check_duplicate_aliases(
            INTENTS
        )

        self.assertTrue(
            result.passed,
            result.details,
        )

    def test_handler_registration(self):

        result = check_handler_registration(
            INTENTS,
            HANDLERS,
        )

        self.assertTrue(
            result.passed,
            result.details,
        )

    def test_missing_handler(self):

        result = check_handler_registration(
            {"missing": {}},
            {},
        )

        self.assertFalse(result.passed)

    def test_valid_command_catalog(self):

        result = check_command_catalog(
            INTENTS
        )

        self.assertTrue(
            result.passed,
            result.details,
        )

    def test_invalid_catalog_entry(self):

        invalid_catalog = (

            CommandInfo(
                "missing_intent",
                "test",
                "Invalid Category",
                "Test command.",
                "test",
            ),

        )

        result = check_command_catalog(
            INTENTS,
            invalid_catalog,
        )

        self.assertFalse(result.passed)

    def test_neural_computation(self):

        result = check_neural_computation()

        self.assertTrue(result.passed)

    def test_diagnostic_report(self):

        checks = run_diagnostics(HANDLERS)

        self.assertEqual(len(checks), 7)

        self.assertTrue(
            all(check.passed for check in checks),
            build_diagnostics_message(checks),
        )

        message = build_diagnostics_message(
            checks
        )

        self.assertIn(
            "Checks passed: 7/7",
            message,
        )

        failure_message = build_diagnostics_message((

            DiagnosticCheck(
                "Example",
                False,
                "Test failure",
            ),

        ))

        self.assertIn(
            "REVIEW REQUIRED",
            failure_message,
        )


if __name__ == "__main__":

    unittest.main()
