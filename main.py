
from pathlib import Path

from dotenv import load_dotenv
from google import genai
import os

from code_review.analyzer import CodeAnalyzer
from code_review.security import SecurityAnalyzer
from code_review.ai_reviewer import AIReviewer
from code_review.demo import DemoReviewer
from code_review.report import ReportGenerator


WIDTH = 65


def display_header():

    print("\n" + "=" * WIDTH)
    print("           AI CODE REVIEW AGENT")
    print("=" * WIDTH)
    print("     Intelligent Python Code Analysis")
    print("=" * WIDTH)


def get_mode():

    print("\nSELECT EXECUTION MODE")
    print("-" * 40)
    print("1. Live Mode (Gemini AI)")
    print("2. Demo Mode (Offline)")

    while True:

        choice = input("\nEnter choice (1/2): ").strip()

        if choice == "1":
            return "live"

        if choice == "2":
            return "demo"

        print("Invalid choice.")


def read_source(file_path):

    path = Path(file_path)

    if not path.is_file():
        raise FileNotFoundError("Source file not found.")

    if path.suffix.lower() != ".py":
        raise ValueError("Only Python (.py) files are supported.")

    if path.stat().st_size > 100_000:
        raise ValueError("File is too large. Maximum size is 100 KB.")

    source_code = path.read_text(encoding="utf-8")

    if not source_code.strip():
        raise ValueError("Source file is empty.")

    return source_code


def main():

    display_header()

    try:

        file_path = input(
            "\nEnter Python file path: "
        ).strip().strip('"')

        source_code = read_source(file_path)

        mode = get_mode()

        print("\n[1/4] Running syntax and quality analysis...")

        analyzer = CodeAnalyzer()
        analysis = analyzer.analyze(file_path)

        print("Static analysis completed.")

        print("\n[2/4] Running security scan...")

        security_analyzer = SecurityAnalyzer()
        security = security_analyzer.analyze(file_path)

        print("Security scan completed.")

        print("\n[3/4] Generating code review...")

        if mode == "live":

            load_dotenv()

            api_key = os.getenv("GEMINI_API_KEY")
            model = os.getenv("GEMINI_MODEL")

            if not api_key or not model:
                raise ValueError(
                    "Check GEMINI_API_KEY and GEMINI_MODEL in .env."
                )

            client = genai.Client(api_key=api_key)

            reviewer = AIReviewer(client, model)

            try:
                review = reviewer.review(
                    source_code,
                    analysis,
                    security
                )

            except Exception as error:
                print(f"\nLive review failed: {error}")

                choice = input(
                    "Switch to Demo Mode? (y/n): "
                ).strip().lower()

                if choice != "y":
                    return

                mode = "demo"
                review = DemoReviewer().review(
                    source_code,
                    analysis,
                    security
                )

        else:

            reviewer = DemoReviewer()

            review = reviewer.review(
                source_code,
                analysis,
                security
            )

        print("\n[4/4] Generating final report...")

        print("\n" + "=" * WIDTH)
        print("                 CODE REVIEW")
        print("=" * WIDTH)

        print(review)

        report_generator = ReportGenerator()

        report_generator.save_report(
            file_path,
            review,
            analysis,
            security,
            mode
        )

        print("\n" + "=" * WIDTH)
        print("       CODE REVIEW COMPLETED SUCCESSFULLY")
        print("=" * WIDTH)

    except Exception as error:

        print("\n" + "=" * WIDTH)
        print("ERROR")
        print("=" * WIDTH)

        print(error)


if __name__ == "__main__":
    main()
