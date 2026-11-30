
import subprocess
import sys


class SecurityAnalyzer:

    def analyze(self, file_path):

        try:
            process = subprocess.run(
                [
                    sys.executable,
                    "-m",
                    "bandit",
                    "-f",
                    "txt",
                    file_path
                ],
                capture_output=True,
                text=True,
                timeout=30
            )

            output = process.stdout or process.stderr

            if not output.strip():
                return "No security findings reported."

            return output

        except subprocess.TimeoutExpired:
            return "Security analysis timed out."

        except Exception as error:
            return f"Security analysis error: {error}"
