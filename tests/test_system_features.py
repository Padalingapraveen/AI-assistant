
import unittest

from config.settings import (
    APP_NAME,
    APP_VERSION,
)

from core.assistant import process_command

from core.session import Session

from features.system_info import (
    get_system_info,
    build_about_message,
    build_version_message,
)


class TestSystemFeatures(unittest.TestCase):

    def setUp(self):

        self.session = Session(
            user_name="Alex"
        )

    def test_system_information(self):

        info = get_system_info()

        self.assertEqual(
            info["name"],
            APP_NAME,
        )

        self.assertEqual(
            info["version"],
            APP_VERSION,
        )

    def test_offline_configuration(self):

        info = get_system_info()

        self.assertFalse(
            info["network_required"]
        )

        self.assertEqual(
            info["external_dependencies"],
            0,
        )

    def test_no_persistent_storage(self):

        info = get_system_info()

        self.assertFalse(
            info["persistent_storage"]
        )

        self.assertFalse(
            info["model_training"]
        )

    def test_about_message(self):

        message = build_about_message()

        self.assertIn(APP_NAME, message)

        self.assertIn(
            "CAPABILITIES",
            message,
        )

    def test_version_message(self):

        self.assertEqual(
            build_version_message(),
            f"{APP_NAME} v{APP_VERSION}",
        )

    def test_about_command(self):

        response = process_command(
            "about",
            self.session,
        )

        self.assertTrue(response.success)

        self.assertEqual(
            response.intent,
            "about",
        )

    def test_version_command(self):

        response = process_command(
            "version",
            self.session,
        )

        self.assertEqual(
            response.intent,
            "version",
        )

        self.assertEqual(
            response.metadata["version"],
            APP_VERSION,
        )

    def test_diagnostics_command(self):

        response = process_command(
            "diagnostics",
            self.session,
        )

        self.assertEqual(
            response.intent,
            "diagnostics",
        )

        self.assertTrue(
            response.metadata["healthy"],
            response.message,
        )

    def test_help_search(self):

        response = process_command(
            "help calculator",
            self.session,
        )

        self.assertEqual(
            response.intent,
            "help",
        )

        self.assertIn(
            "calculate",
            response.message,
        )

    def test_unknown_help_topic(self):

        response = process_command(
            "help xyzunknown123",
            self.session,
        )

        self.assertEqual(
            response.intent,
            "help",
        )

        self.assertIn(
            "No commands found",
            response.message,
        )

        self.assertTrue(
            self.session.is_active
        )


if __name__ == "__main__":

    unittest.main()
