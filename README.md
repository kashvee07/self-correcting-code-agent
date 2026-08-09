````markdown
# 🤖 AutoFix — Self-Correcting AI Code Assistant

AutoFix is an AI-powered coding assistant that generates Python solutions, creates independent test cases, executes the generated code, and automatically fixes the implementation when tests fail.

Instead of simply generating code once, AutoFix uses an iterative execution-feedback loop to improve the generated solution.

---

## 🚀 How It Works

```text
                    User Prompt
                         │
                         ▼
                ┌─────────────────┐
                │ Generate Python │
                │    Solution     │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Generate Tests  │
                │   Independently │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │ Execute Code +  │
                │      Tests      │
                └────────┬────────┘
                         │
                    Tests Pass?
                    /          \
                  YES           NO
                   │             │
                   ▼             ▼
                Success      Analyze Error
                                 │
                                 ▼
                         ┌─────────────────┐
                         │   Fix Code      │
                         │     using AI    │
                         └────────┬────────┘
                                  │
                                  └──────► Execute Again
````

The agent continues for a maximum of 5 attempts.

---

## ✨ Features

* 🤖 AI-powered Python code generation
* 🧪 Independent test-case generation
* 🔄 Automatic code correction
* ⚙️ Automated code execution
* 🐛 Detection of syntax, runtime, and assertion failures
* ⏱️ Execution timeout handling
* 🔐 Basic AST-based code validation
* 🚫 Blocking of selected dangerous imports and functions
* 🗑️ Temporary-file cleanup after execution
* 🔁 Maximum retry limit to prevent endless correction loops
* 🖥️ Interactive Streamlit interface

---

## 🛠️ Tech Stack

| Technology        | Purpose                                         |
| ----------------- | ----------------------------------------------- |
| Python            | Core application logic                          |
| Google Gemini API | Code generation, test generation, and debugging |
| Streamlit         | Web interface                                   |
| Python AST        | Basic code validation                           |
| subprocess        | Controlled code execution                       |
| python-dotenv     | Environment variable management                 |
| Git & GitHub      | Version control                                 |

---

## 📁 Project Structure

```text
self-correcting-code-agent/
│
├── app.py
├── agent.py
├── executor.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

### `app.py`

Handles the Streamlit interface and orchestrates the self-correction loop.

### `agent.py`

Contains the Gemini-powered functions:

* `generate_solution()` — generates the initial implementation
* `generate_tests()` — generates independent test cases
* `fix_code()` — analyzes failures and generates a corrected implementation

### `executor.py`

Responsible for:

* validating generated code
* creating temporary Python files
* executing the code
* capturing output and errors
* enforcing execution timeouts
* cleaning up temporary files

---

## 🔄 Self-Correction Process

For example, the user may enter:

```text
Write a function that finds the second largest unique number in a list.
```

The system first generates an implementation and an independent test suite.

If the implementation fails:

```text
Attempt 1
❌ AssertionError
```

the code, tests, and error message are sent back to Gemini.

Gemini generates a corrected implementation:

```text
Attempt 2
✅ All tests passed
```

The process stops once the tests pass or the maximum number of attempts is reached.

---

## 🔐 Restricted Code Execution

Because the application executes AI-generated Python code, basic validation is performed before execution.

The executor currently blocks selected modules and functions such as:

```python
os
subprocess
shutil
socket
eval()
exec()
open()
```

It also applies a 5-second execution timeout and removes temporary files after execution.

> **Note:** This is a restricted execution mechanism and is not intended to be a complete security sandbox. A production implementation would use stronger isolation such as containerized or dedicated sandbox execution.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/kashvee07/self-correcting-code-agent.git
cd self-correcting-code-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

Activate it on macOS/Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API

Create a `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
GEMINI_MODEL=gemini-2.5-flash
```

Do not commit `.env` to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

The application will open at:

```text
http://localhost:8501
```

---

## 🧪 Example

### Input

```text
Write a function that checks whether a number is prime.
```

### Generated Solution

```python
def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True
```

### Generated Tests

```python
assert is_prime(2) == True
assert is_prime(7) == True
assert is_prime(10) == False
assert is_prime(1) == False
```

### Result

```text
✅ All tests passed
```

If the implementation fails:

```text
Attempt 1
❌ Tests failed
        ↓
AI analyzes error
        ↓
Code corrected
        ↓
Attempt 2
✅ Tests passed
```

---

## 🧠 Why This Project?

Large language models can generate code quickly, but generated code may contain syntax errors, runtime errors, logical errors, or incorrect handling of edge cases.

AutoFix addresses this by introducing an execution-feedback loop:

```text
Generate → Execute → Evaluate → Correct → Execute Again
```

This allows the system to validate and iteratively improve generated code rather than blindly accepting the first AI response.

---

## ⚠️ Limitations

* Test quality depends on the generated test cases.
* The correction quality depends on the underlying LLM.
* The current execution mechanism is not a complete security sandbox.
* Gemini API quotas and rate limits may affect usage.
* The system currently focuses on Python code.

---

## 🔮 Future Improvements

* [ ] Stronger sandboxed execution using Docker or another isolation mechanism
* [ ] More advanced test generation
* [ ] Execution-time and performance metrics
* [ ] Persistent iteration history
* [ ] Support for additional programming languages
* [ ] FastAPI backend
* [ ] Database for storing previous coding sessions
* [ ] Public deployment
* [ ] Automated tests for the application itself

---

## 👩‍💻 Author

**Kashvee Singh**

B.Tech — Electronics and Computer Engineering
Thapar Institute of Engineering and Technology

n **what you've actually implemented**, so you won't get stuck in an interview claiming features you haven't built yet.
