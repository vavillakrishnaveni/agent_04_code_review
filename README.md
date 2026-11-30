# AI Code Review & Bug Detection Agent

## Overview

The AI Code Review & Bug Detection Agent is a Python-based developer tool that analyzes Python source files using static analysis, security scanning, and Generative AI.

It combines traditional code analysis tools with Google Gemini to identify potential bugs, code quality issues, security concerns, and possible improvements.

## Features

- Python syntax validation using AST
- Code quality analysis using Pylint
- Security scanning using Bandit
- AI-powered code review using Google Gemini
- Bug detection and improvement suggestions
- Live Mode and Offline Demo Mode
- Automatic retry handling for temporary API failures
- Markdown report generation
- Colored terminal output using Rich

## Technology Stack

- Python
- Google Gemini API
- Pylint
- Bandit
- Python AST
- Rich
- python-dotenv

## Project Structure

```text
agent_04_code_review/
├── code_review/
│   ├── __init__.py
│   ├── analyzer.py
│   ├── security.py
│   ├── ai_reviewer.py
│   ├── demo.py
│   └── report.py
├── sample_code/
│   └── sample.py
├── reports/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup and Installation

1. Clone the repository.

```bash
git clone https://github.com/vavillakrishnaveni/AI-Agent-Projects.git
```

2. Navigate to the project directory.

```bash
cd AI-Agent-Projects/agent_04_code_review
```

3. Create and activate a virtual environment.

```bash
python -m venv venv
```

Windows CMD:

```cmd
venv\Scripts\activate
```

4. Install dependencies.

```bash
pip install -r requirements.txt
```

5. Configure environment variables.

Create a `.env` file using `.env.example` and add your Gemini API key and supported model ID.

```env
GEMINI_API_KEY=your_api_key
GEMINI_MODEL=your_model_id
```

6. Run the application.

```bash
python main.py
```

## Execution Modes

**Live Mode:** Uses Google Gemini to generate AI-powered code reviews.

**Offline Demo Mode:** Generates a demonstration review without requiring a live API connection.

## Reports

Generated Markdown reports are saved in the `reports/` directory.

## Security

- API credentials are stored in `.env`.
- The `.env` file is excluded from version control.
- Submitted Python source files are analyzed, not executed.

## Future Improvements

- Support for additional programming languages
- Automated code fixes
- Unit test generation
- Web-based interface
- CI/CD integration

## Author

**Vavilla Krishnaveni**

B.Tech – Computer Science and Engineering (AI & ML)

Sumathi Reddy Institute of Technology for Women

---

Part of my **7 Days – 7 AI Agents** learning and development challenge.
