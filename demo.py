
class DemoReviewer:

    def review(self, source_code, analysis, security):

        lines = source_code.splitlines()

        return f"""
==================================================
              OFFLINE CODE REVIEW
==================================================

CODE OVERVIEW
-------------
The submitted Python file contains {len(lines)} lines.

STATIC ANALYSIS
---------------
{analysis}

SECURITY SCAN
-------------
{security}

RECOMMENDATIONS
---------------
1. Use meaningful variable and function names.
2. Handle possible exceptions.
3. Validate external inputs.
4. Avoid hardcoded credentials.
5. Add unit tests for important functions.

NOTE
----
This is an offline demonstration report.
It does not represent a full AI-powered code review.

==================================================
"""
