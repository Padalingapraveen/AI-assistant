
"""Lightweight static security audit for NEXORA."""

import ast

from dataclasses import dataclass
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


SCAN_DIRECTORIES = (
    "config",
    "core",
    "features",
    "utils",
)


RISKY_FUNCTIONS = {

    "eval": "Dynamic expression execution",

    "exec": "Dynamic code execution",

    "compile": "Dynamic code compilation",

    "__import__": "Dynamic module import",

    "os.system": "Operating system command execution",

    "os.popen": "Operating system command execution",

    "subprocess.run": "External process execution",

    "subprocess.Popen": "External process execution",

    "subprocess.call": "External process execution",

    "subprocess.check_output": "External process execution",

    "pickle.load": "Potentially unsafe deserialization",

    "pickle.loads": "Potentially unsafe deserialization",
}


RESTRICTED_MODULES = {

    "socket",

    "requests",

    "urllib",

    "http",

    "ftplib",

    "smtplib",

    "telnetlib",

    "subprocess",
}


@dataclass(frozen=True)
class SecurityFinding:

    filename: str

    line: int

    severity: str

    message: str


def get_call_name(node) -> str:
    """Resolve simple function and attribute names."""

    if isinstance(node, ast.Name):

        return node.id

    if isinstance(node, ast.Attribute):

        parent = get_call_name(node.value)

        if parent:

            return f"{parent}.{node.attr}"

    return ""


def scan_source(
    source: str,
    filename: str = "<source>",
) -> list[SecurityFinding]:

    findings = []

    try:

        tree = ast.parse(source)

    except SyntaxError as error:

        return [

            SecurityFinding(
                filename,
                error.lineno or 0,
                "HIGH",
                "Python syntax error",
            )

        ]

    aliases = {}

    # Collect imported names and aliases.

    for node in ast.walk(tree):

        if isinstance(node, ast.Import):

            for imported in node.names:

                module = imported.name

                local_name = (
                    imported.asname
                    or module.split(".")[0]
                )

                aliases[local_name] = (
                    module
                    if imported.asname
                    else local_name
                )

                if module.split(".")[0] in RESTRICTED_MODULES:

                    findings.append(

                        SecurityFinding(
                            filename,
                            node.lineno,
                            "MEDIUM",
                            f"Restricted import: {module}",
                        )

                    )

        elif isinstance(node, ast.ImportFrom):

            module = node.module or ""

            if module.split(".")[0] in RESTRICTED_MODULES:

                findings.append(

                    SecurityFinding(
                        filename,
                        node.lineno,
                        "MEDIUM",
                        f"Restricted import: {module}",
                    )

                )

            for imported in node.names:

                local_name = (
                    imported.asname
                    or imported.name
                )

                aliases[local_name] = (
                    f"{module}.{imported.name}"
                )

    # Inspect function calls.

    for node in ast.walk(tree):

        if not isinstance(node, ast.Call):

            continue

        name = get_call_name(node.func)

        first, separator, remainder = name.partition(".")

        if first in aliases:

            name = aliases[first]

            if separator:

                name += f".{remainder}"

        if name.startswith("builtins."):

            name = name.removeprefix("builtins.")

        if name in RISKY_FUNCTIONS:

            findings.append(

                SecurityFinding(
                    filename,
                    node.lineno,
                    "HIGH",
                    RISKY_FUNCTIONS[name],
                )

            )

    return findings


def scan_project(
    root: Path = PROJECT_ROOT,
) -> list[SecurityFinding]:

    findings = []

    files = [root / "main.py"]

    for directory in SCAN_DIRECTORIES:

        folder = root / directory

        files.extend(
            sorted(folder.rglob("*.py"))
        )

    for file in files:

        try:

            source = file.read_text(
                encoding="utf-8"
            )

        except (OSError, UnicodeError):

            findings.append(

                SecurityFinding(
                    str(file),
                    0,
                    "HIGH",
                    "Unable to read source file",
                )

            )

            continue

        findings.extend(

            scan_source(
                source,
                str(file.relative_to(root)),
            )

        )

    return findings


def main() -> int:

    findings = scan_project()

    print("=" * 55)

    print("NEXORA AI - STATIC SECURITY AUDIT")

    print("=" * 55)

    if not findings:

        print("No configured security violations detected.")

        print("Audit status: PASS")

        return 0

    for finding in findings:

        print(
            f"[{finding.severity}] "
            f"{finding.filename}:{finding.line} "
            f"- {finding.message}"
        )

    print(f"\nTotal findings: {len(findings)}")

    print("Audit status: REVIEW REQUIRED")

    return 1


if __name__ == "__main__":

    raise SystemExit(main())
