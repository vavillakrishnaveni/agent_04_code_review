
import ast
import subprocess
import sys


class CodeAnalyzer:

    def analyze(self, file_path):

        results = {
            "syntax": [],
            "quality": []
        }

        try:
            with open(file_path, "r", encoding="utf-8") as file:
                source_code = file.read()

            # Syntax analysis
            try:
                ast.parse(source_code)
                results["syntax"].append(
                    "No Python syntax errors detected."
                )

            except SyntaxError as error:
                results["syntax"].append(
                    f"Line {error.lineno}: {error.msg}"
                )

                return results

            # Static code quality analysis
            process = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "pylint",
                    "--output-format=text",
                    "--score=y",
                    file_path
                ],
                capture_output=True,
                text=True,
                timeout=30
            )

            results["quality"].append(
                process.stdout or process.stderr
                or "Pylint produced no output."
            )

        except subprocess.TimeoutExpired:
            results["quality"].append(
                "Pylint analysis timed out."
            )

        except Exception as error:
            results["quality"].append(
                f"Analysis error: {error}"
            )

        return results
