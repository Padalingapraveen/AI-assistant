
import unittest

from tools.security_audit import (
    scan_source,
    scan_project,
)


class TestSecurityAudit(unittest.TestCase):

    def test_safe_source(self):

        source = """
def add(a, b):
    return a + b
"""

        self.assertEqual(
            scan_source(source),
            [],
        )

    def test_eval_detection(self):

        findings = scan_source(
            "result = eval(user_input)"
        )

        self.assertTrue(findings)

        self.assertEqual(
            findings[0].severity,
            "HIGH",
        )

    def test_exec_detection(self):

        findings = scan_source(
            "exec(user_input)"
        )

        self.assertTrue(findings)

    def test_shell_execution_detection(self):

        source = """
import os
os.system(command)
"""

        findings = scan_source(source)

        self.assertTrue(

            any(
                finding.severity == "HIGH"
                for finding in findings
            )

        )

    def test_restricted_import_detection(self):

        source = """
import socket
"""

        findings = scan_source(source)

        self.assertTrue(

            any(
                "Restricted import" in finding.message
                for finding in findings
            )

        )

    def test_complete_project_audit(self):

        findings = scan_project()

        self.assertEqual(
            findings,
            [],
            "\n".join(
                str(finding)
                for finding in findings
            ),
        )


if __name__ == "__main__":

    unittest.main()
