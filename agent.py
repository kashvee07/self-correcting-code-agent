import os
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

client = genai.Client(api_key=API_KEY)


def clean_code(text):
    text = text.strip()

    if text.startswith("```python"):
        text = text[len("```python"):]

    elif text.startswith("```"):
        text = text[len("```"):]

    if text.endswith("```"):
        text = text[:-3]

    return text.strip()


def ask_gemini(prompt):

    try:

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        return response.text

    except errors.ClientError as e:

        if e.code == 429:
            raise RuntimeError(
                "Gemini API quota has been exceeded. "
                "Please wait for the quota to reset or "
                "switch to another available model."
            )

        raise RuntimeError(
            f"Gemini API error: {e}"
        )


def generate_solution(prompt):

    response = ask_gemini(f"""
You are an expert Python programmer.

Solve the following programming task.

Requirements:
- Define the required function.
- Write clean and efficient Python.
- Handle reasonable edge cases.
- Generate ONLY the Python implementation.
- Do not generate tests.
- Do not use markdown.
- Do not explain the code.

Task:
{prompt}
""")

    return clean_code(response)


def generate_tests(prompt):

    response = ask_gemini(f"""
You are an expert software tester.

Create tests for the following programming task.

Requirements:
- Assume the required function has already been implemented.
- Generate exactly 8 assert-based tests.
- Include normal cases and edge cases.
- Use small and medium-sized inputs.
- Do not use extremely large inputs.
- Do not implement the function yourself.
- Generate ONLY Python assert statements.
- Do not use markdown.
- Do not explain anything.

Task:
{prompt}
""")

    return clean_code(response)


def fix_code(code, tests, error):

    response = ask_gemini(f"""
You are an expert Python debugger.

The following implementation failed its tests.

IMPLEMENTATION:
{code}

TESTS:
{tests}

ERROR:
{error}

Your job:
1. Identify the cause of the failure.
2. Fix ONLY the implementation.
3. Do not modify the tests.
4. Preserve the required functionality.
5. Make the implementation efficient.
6. Return ONLY the corrected Python implementation.
7. Do not use markdown.
8. Do not explain anything.

Return the complete corrected implementation.
""")

    return clean_code(response)