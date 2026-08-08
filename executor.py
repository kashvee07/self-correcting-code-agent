import subprocess
import tempfile
import os
import ast


# Modules that generated code should not be allowed to import
BLOCKED_MODULES = {
    "os",
    "subprocess",
    "shutil",
    "socket",
    "requests",
    "urllib",
    "http",
    "ftplib",
    "pathlib",
    "ctypes",
    "multiprocessing",
}


def validate_code(code):

    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return False, f"SyntaxError: {e}"

    for node in ast.walk(tree):

        # Check imports
        if isinstance(node, ast.Import):

            for alias in node.names:

                module = alias.name.split(".")[0]

                if module in BLOCKED_MODULES:
                    return False, f"Blocked import: {module}"

        elif isinstance(node, ast.ImportFrom):

            if node.module:

                module = node.module.split(".")[0]

                if module in BLOCKED_MODULES:
                    return False, f"Blocked import: {module}"

        # Block dangerous built-ins
        elif isinstance(node, ast.Call):

            if isinstance(node.func, ast.Name):

                dangerous_functions = {
                    "eval",
                    "exec",
                    "compile",
                    "__import__",
                    "open",
                }

                if node.func.id in dangerous_functions:
                    return False, (
                        f"Blocked function: {node.func.id}"
                    )

    return True, ""


def execute_code(code):

    # -------------------------
    # Validate code
    # -------------------------

    safe, error = validate_code(code)

    if not safe:

        return {
            "success": False,
            "output": "",
            "error": f"Security check failed: {error}"
        }


    # -------------------------
    # Create temporary file
    # -------------------------

    with tempfile.NamedTemporaryFile(
        mode="w",
        suffix=".py",
        delete=False
    ) as file:

        file.write(code)
        file_path = file.name


    try:

        # -------------------------
        # Execute with timeout
        # -------------------------

        result = subprocess.run(
            ["python3", file_path],
            capture_output=True,
            text=True,
            timeout=5
        )


        return {
            "success": result.returncode == 0,
            "output": result.stdout,
            "error": result.stderr
        }


    except subprocess.TimeoutExpired:

        return {
            "success": False,
            "output": "",
            "error": "Execution timed out after 5 seconds."
        }


    except Exception as e:

        return {
            "success": False,
            "output": "",
            "error": str(e)
        }


    finally:

        # -------------------------
        # Always remove temp file
        # -------------------------

        if os.path.exists(file_path):
            os.remove(file_path)