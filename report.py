
from pathlib import Path
from datetime import datetime


class ReportGenerator:

    def save_report(self, file_path, review, analysis, security, mode):

        reports_dir = Path("reports")
        reports_dir.mkdir(exist_ok=True)

        filename = Path(file_path).stem
        output_file = reports_dir / f"{filename}_review.md"

        with output_file.open("w", encoding="utf-8") as file:

            file.write("# AI Code Review Report\n\n")

            file.write(
                f"**Source file:** {Path(file_path).name}\n\n"
            )

            file.write(f"**Execution mode:** {mode.upper()}\n\n")

            file.write(
                f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
            )

            file.write("---\n\n")

            file.write("## Static Analysis\n\n")

            for item in analysis["syntax"]:
                file.write(f"- {item}\n")

            for item in analysis["quality"]:
                file.write(f"\n```text\n{item}\n```\n")

            file.write("\n## Security Analysis\n\n")
            file.write(f"```text\n{security}\n```\n")

            file.write("\n## Code Review\n\n")
            file.write(review)

        print(f"\nReport saved: {output_file}")
