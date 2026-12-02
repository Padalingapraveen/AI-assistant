
import unittest

from dataclasses import FrozenInstanceError

from config.command_catalog import (
    COMMAND_CATALOG,
    CommandInfo,
)

from config.settings import HELP_CATEGORY_ORDER

from features.help_system import (
    get_categories,
    search_commands,
    format_command,
    build_help_menu,
)


class TestCommandCatalog(unittest.TestCase):

    def test_catalog_not_empty(self):

        self.assertTrue(COMMAND_CATALOG)

    def test_catalog_entry_type(self):

        for entry in COMMAND_CATALOG:

            self.assertIsInstance(
                entry, CommandInfo
            )

    def test_unique_commands(self):

        commands = [
            entry.command.casefold()
            for entry in COMMAND_CATALOG
        ]

        self.assertEqual(
            len(commands),
            len(set(commands)),
        )

    def test_valid_categories(self):

        for entry in COMMAND_CATALOG:

            self.assertIn(
                entry.category,
                HELP_CATEGORY_ORDER,
            )

    def test_immutable_entry(self):

        with self.assertRaises(
            FrozenInstanceError
        ):

            COMMAND_CATALOG[0].command = "changed"

    def test_get_categories(self):

        self.assertEqual(
            get_categories(),
            HELP_CATEGORY_ORDER,
        )

    def test_search_calculator(self):

        results = search_commands("calculator")

        self.assertTrue(
            any(
                entry.intent == "calculator"
                for entry in results
            )
        )

    def test_search_case_insensitive(self):

        self.assertEqual(
            search_commands("NEURAL"),
            search_commands("neural"),
        )

    def test_search_category(self):

        results = search_commands("Entertainment")

        commands = {
            entry.command
            for entry in results
        }

        self.assertTrue(
            {"quote", "joke", "fact"}
            .issubset(commands)
        )

    def test_empty_search(self):

        self.assertEqual(
            search_commands(""),
            COMMAND_CATALOG,
        )

    def test_unknown_search(self):

        self.assertEqual(
            search_commands("xyzunknown123"),
            (),
        )

        self.assertIn(
            "No commands found",
            build_help_menu("xyzunknown123"),
        )

    def test_formatted_help(self):

        message = build_help_menu()

        self.assertIn(
            "COMMAND DIRECTORY",
            message,
        )

        self.assertIn(
            "DEEP LEARNING LABORATORY",
            message,
        )

        self.assertIn(
            "Example:",
            format_command(COMMAND_CATALOG[0]),
        )


if __name__ == "__main__":

    unittest.main()
