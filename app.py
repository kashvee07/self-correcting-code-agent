import streamlit as st

from agent import (
    generate_solution,
    generate_tests,
    fix_code
)

from executor import execute_code


# -----------------------------
# Page configuration
# -----------------------------

st.set_page_config(
    page_title="AutoFix",
    page_icon="🤖",
    layout="wide"
)


# -----------------------------
# Header
# -----------------------------

st.title("🤖 AutoFix")
st.subheader("Self-Correcting AI Code Assistant")

st.write(
    "Generate Python code, test it automatically, "
    "detect failures, and let AI repair the implementation."
)


# -----------------------------
# User input
# -----------------------------

prompt = st.text_area(
    "Describe your coding task",
    placeholder=(
        "Example: Write a function that finds "
        "the second largest unique number in a list."
    ),
    height=120
)


generate_button = st.button(
    "🚀 Generate & Fix Code",
    use_container_width=True
)


# -----------------------------
# Main agent
# -----------------------------

if generate_button:

    if not prompt.strip():

        st.warning("Please enter a coding task.")

    else:

        try:

            with st.spinner("🧠 Generating solution..."):
                code = generate_solution(prompt)

            with st.spinner("🧪 Generating independent tests..."):
                tests = generate_tests(prompt)

        except RuntimeError as e:

            st.error(f"⚠️ {e}")

            st.stop()
        # Store iteration history
        history = []

        max_attempts = 5

        final_success = False


        # -----------------------------
        # Agent loop
        # -----------------------------

        for attempt in range(1, max_attempts + 1):

            code_to_execute = (
                code
                + "\n\n"
                + tests
            )


            result = execute_code(
                code_to_execute
            )


            if result["success"]:

                history.append({
                    "attempt": attempt,
                    "status": "✅ Passed",
                    "error": None
                })

                final_success = True

                break


            else:

                history.append({
                    "attempt": attempt,
                    "status": "❌ Failed",
                    "error": result["error"]
                })


                if attempt < max_attempts:

                    with st.spinner(
                        f"🔧 Fixing code (attempt {attempt})..."
                    ):

                        code = fix_code(
                            code,
                            tests,
                            result["error"]
                        )


        # -----------------------------
        # Statistics
        # -----------------------------

        st.divider()

        col1, col2, col3 = st.columns(3)


        with col1:

            st.metric(
                "Attempts",
                len(history)
            )


        with col2:

            st.metric(
                "Tests",
                "8"
            )


        with col3:

            if final_success:

                st.metric(
                    "Status",
                    "✅ Passed"
                )

            else:

                st.metric(
                    "Status",
                    "❌ Failed"
                )


        # -----------------------------
        # Test suite
        # -----------------------------

        st.divider()

        st.subheader("🧪 Generated Test Suite")

        st.code(
            tests,
            language="python"
        )


        # -----------------------------
        # Final solution
        # -----------------------------

        st.subheader("💻 Final Solution")

        if final_success:

            st.success(
                "All tests passed successfully!"
            )

        else:

            st.error(
                "The agent could not produce "
                "a passing solution."
            )


        st.code(
            code,
            language="python"
        )


        # -----------------------------
        # Iteration history
        # -----------------------------

        st.subheader("🔄 Iteration History")


        for item in history:

            if item["status"] == "✅ Passed":

                st.success(
                    f"Attempt {item['attempt']} — Tests passed"
                )

            else:

                with st.expander(
                    f"Attempt {item['attempt']} — Tests failed"
                ):

                    st.code(
                        item["error"]
                    )