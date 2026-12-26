
import streamlit as st
import pandas as pd
from dotenv import load_dotenv

from src.tasks import TASKS, TRANSFER_TASKS
from src.analyzer import analyze_code
from src.evaluator import evaluate_code
from src.diagnosis import diagnose
from src.feedback import generate_feedback
from src.memory import update_memory, get_student_history
from src.transfer import evaluate_transfer
from src.analytics import build_progress_summary

load_dotenv()

st.set_page_config(
    page_title="CodeMind AI",
    page_icon="🧠",
    layout="wide"
)

# ---------------- SESSION STATE ----------------

if "student_id" not in st.session_state:
    st.session_state.student_id = "S001"

if "attempt_history" not in st.session_state:
    st.session_state.attempt_history = []

if "last_diagnosis" not in st.session_state:
    st.session_state.last_diagnosis = None

# ---------------- HEADER ----------------

st.title("🧠 CodeMind AI")
st.caption("Evidence-driven programming learning intelligence system")

st.info(
    "Local prototype: Only run code you trust. "
    "This application is not a secure public code-execution sandbox."
)

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("CodeMind AI")
    st.caption("Student Learning Workspace")

    st.divider()

    st.session_state.student_id = st.text_input(
        "Student ID",
        st.session_state.student_id
    )

    st.divider()

    st.markdown("### Navigation")
    st.caption("Use the tabs to explore your coding performance and learning progress.")

    st.divider()

    st.markdown("**Learning workflow**")
    st.write("1. Solve a programming problem")
    st.write("2. Analyze your code")
    st.write("3. Understand your mistakes")
    st.write("4. Complete a transfer challenge")
    st.write("5. Track your progress")

# ---------------- MAIN TABS ----------------

tab1, tab2, tab3 = st.tabs([
    "🧑‍💻 Student Workspace",
    "📊 Learning Dashboard",
    "ℹ️ About CodeMind"
])

# =====================================================
# TAB 1: STUDENT WORKSPACE
# =====================================================

with tab1:

    st.header("Programming Practice")
    st.caption("Write your solution and receive evidence-based feedback.")

    left, right = st.columns([1, 1])

    with left:

        task_id = st.selectbox(
            "Select a programming challenge",
            list(TASKS.keys()),
            format_func=lambda k: f"{k} — {TASKS[k]['title']}"
        )

        task = TASKS[task_id]

        st.subheader(task["title"])
        st.write(task["description"])

        st.markdown("**Starter code**")
        st.code(task["starter"], language="python")

    with right:

        code = st.text_area(
            "Write your Python solution",
            value=task["starter"],
            height=300
        )

        run_clicked = st.button(
            "🔍 Analyze My Code",
            type="primary",
            use_container_width=True
        )

    if run_clicked:

        with st.spinner("Analyzing your submission..."):

            evidence = analyze_code(
                code,
                task["function_name"]
            )

            test_result = evaluate_code(
                code,
                task
            )

            diagnosis = diagnose(
                evidence,
                test_result,
                code
            )

            diagnosis["task_id"] = task_id
            diagnosis["student_id"] = st.session_state.student_id

            st.session_state.last_diagnosis = diagnosis
            st.session_state.last_code = code
            st.session_state.last_task_id = task_id

            update_memory(
                st.session_state.attempt_history,
                diagnosis
            )

            st.session_state.attempt_history.append(diagnosis)

        st.divider()

        st.header("Analysis Results")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Detected Concept",
            diagnosis["category"].replace("_", " ").title()
        )

        col2.metric(
            "Diagnosis Confidence",
            f"{diagnosis['confidence']:.0%}"
        )

        col3.metric(
            "Tests Passed",
            f"{test_result['passed']}/{test_result['total']}"
        )

        st.markdown("### Diagnosis")

        st.write(diagnosis["summary"])

        if evidence:

            st.markdown("### Code Evidence")

            for item in evidence:

                st.warning(
                    f"Line {item['line']}: {item['message']}"
                )

        else:

            st.success(
                "No recognized AST warning was detected."
            )

        if test_result["errors"]:

            st.markdown("### Test Feedback")

            for error in test_result["errors"]:
                st.error(error)

        else:

            st.success("All curated test cases passed!")

        # AI FEEDBACK

        st.divider()

        st.header("🤖 AI Learning Feedback")

        with st.spinner("Generating personalized feedback..."):

            feedback = generate_feedback(
                code=code,
                task=task,
                diagnosis=diagnosis,
                test_result=test_result,
                history=get_student_history(
                    st.session_state.attempt_history,
                    st.session_state.student_id
                )
            )

        if feedback.get("source") == "fallback":

            st.caption(
                "Rule-based feedback is being used. "
                "Configure Groq in your .env file for AI-generated feedback."
            )

        st.markdown("#### Explanation")
        st.write(feedback["explanation"])

        st.markdown("#### Progressive Hints")

        for i, hint in enumerate(feedback["hints"], 1):

            with st.expander(f"Hint {i}"):

                st.write(hint)

        st.markdown("#### Transfer Learning Objective")

        st.info(feedback["transfer_objective"])

        st.session_state.last_feedback = feedback
        st.session_state.last_test_result = test_result

    # ---------------- TRANSFER CHALLENGE ----------------

    if st.session_state.last_diagnosis:

        st.divider()

        st.header("🎯 Transfer Assessment")

        diagnosis = st.session_state.last_diagnosis

        transfer = TRANSFER_TASKS.get(
            diagnosis["category"]
        )

        if transfer:

            st.write(transfer["description"])

            st.code(
                transfer["starter"],
                language="python"
            )

            transfer_code = st.text_area(
                "Write your solution to the new problem",
                value=transfer["starter"],
                height=180,
                key="transfer_code"
            )

            if st.button(
                "Evaluate Transfer Attempt",
                type="primary"
            ):

                result = evaluate_transfer(
                    transfer_code,
                    transfer
                )

                st.subheader("Transfer Results")

                a, b = st.columns(2)

                a.metric(
                    "Tests Passed",
                    f"{result['passed']}/{result['total']}"
                )

                b.metric(
                    "Transfer Performance",
                    f"{result['passed'] / result['total'] * 100:.0f}%"
                    if result["total"] else "—"
                )

                st.progress(
                    result["passed"] / result["total"]
                    if result["total"] else 0
                )

                st.info(result["interpretation"])

                st.session_state.attempt_history.append({
                    "student_id": st.session_state.student_id,
                    "task_id": "TRANSFER-" + transfer["id"],
                    "category": diagnosis["category"],
                    "confidence": 1.0,
                    "transfer_passed": result["passed"],
                    "transfer_total": result["total"]
                })

        else:

            st.info(
                "No transfer challenge is currently configured "
                "for this diagnosis. Try a loop-boundary or indexing problem."
            )


# =====================================================
# TAB 2: LEARNING DASHBOARD
# =====================================================

with tab2:

    st.header("📊 Learning Analytics Dashboard")

    st.caption(
        "Monitor your coding performance, recurring misconceptions "
        "and ability to apply concepts to new problems."
    )

    history = get_student_history(
        st.session_state.attempt_history,
        st.session_state.student_id
    )

    diagnosis_history = [
        x for x in history
        if "tests_passed" in x and "tests_total" in x
    ]

    transfer_history = [
        x for x in history
        if "transfer_passed" in x and "transfer_total" in x
    ]

    summary = build_progress_summary(history)

    total_attempts = len(diagnosis_history)

    total_passed = sum(
        x.get("tests_passed", 0)
        for x in diagnosis_history
    )

    total_tests = sum(
        x.get("tests_total", 0)
        for x in diagnosis_history
    )

    overall_rate = (
        total_passed / total_tests * 100
        if total_tests else 0
    )

    transfer_passed = sum(
        x["transfer_passed"]
        for x in transfer_history
    )

    transfer_total = sum(
        x["transfer_total"]
        for x in transfer_history
    )

    transfer_rate = (
        transfer_passed / transfer_total * 100
        if transfer_total else 0
    )

    # ---------------- KPI CARDS ----------------

    st.markdown("### Your Learning Overview")

    m1, m2, m3, m4 = st.columns(4)

    m1.metric(
        "Analyzed Attempts",
        total_attempts
    )

    m2.metric(
        "Test Pass Rate",
        f"{overall_rate:.0f}%",
        f"{total_passed}/{total_tests} tests" if total_tests else None
    )

    m3.metric(
        "Recurring Patterns",
        summary["recurring_count"]
    )

    m4.metric(
        "Transfer Pass Rate",
        f"{transfer_rate:.0f}%" if transfer_total else "—",
        f"{transfer_passed}/{transfer_total} tests"
        if transfer_total else "No transfer checks yet"
    )

    st.divider()

    if not diagnosis_history and not transfer_history:

        st.info(
            "Your dashboard is currently empty. "
            "Analyze a programming solution to start tracking your progress."
        )

    else:

        # ---------------- CHARTS ----------------

        left_col, right_col = st.columns(2)

        with left_col:

            st.subheader("Misconception Breakdown")

            category_counts = summary["categories"]

            if category_counts:

                category_df = pd.DataFrame([
                    {
                        "Misconception": k.replace("_", " ").title(),
                        "Occurrences": v
                    }
                    for k, v in category_counts.items()
                ]).sort_values(
                    "Occurrences",
                    ascending=False
                )

                st.bar_chart(
                    category_df.set_index("Misconception")
                )

            else:

                st.success(
                    "No known misconception patterns recorded."
                )

        with right_col:

            st.subheader("Performance by Attempt")

            if diagnosis_history:

                trend_df = pd.DataFrame([
                    {
                        "Attempt": f"Attempt {i + 1}",
                        "Tests Passed (%)": round(
                            x.get("tests_passed", 0)
                            / max(x.get("tests_total", 1), 1)
                            * 100,
                            1
                        )
                    }
                    for i, x in enumerate(diagnosis_history)
                ]).set_index("Attempt")

                st.line_chart(trend_df)

            else:

                st.caption(
                    "Complete a coding attempt to see performance trends."
                )

        st.divider()

        # ---------------- ATTEMPT HISTORY ----------------

        st.subheader("📝 Attempt History")

        if diagnosis_history:

            rows = []

            for i, item in enumerate(diagnosis_history, 1):

                rows.append({
                    "Attempt": i,
                    "Problem": item.get("task_id", "—"),
                    "Diagnosis": item.get(
                        "category", "UNKNOWN"
                    ).replace("_", " ").title(),
                    "Confidence": f"{item.get('confidence', 0):.0%}",
                    "Tests": (
                        f"{item.get('tests_passed', 0)}/"
                        f"{item.get('tests_total', 0)}"
                    )
                })

            attempts_df = pd.DataFrame(rows)

            st.dataframe(
                attempts_df,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "⬇️ Download Attempt History (CSV)",
                data=attempts_df.to_csv(
                    index=False
                ).encode("utf-8"),
                file_name="codemind_attempt_history.csv",
                mime="text/csv"
            )

        # ---------------- TRANSFER PERFORMANCE ----------------

        st.divider()

        st.subheader("🎯 Transfer Assessment Performance")

        if transfer_history:

            for i, item in enumerate(transfer_history, 1):

                passed = item["transfer_passed"]
                total = item["transfer_total"]

                st.write(
                    f"Transfer Challenge {i}: "
                    f"**{passed}/{total} tests passed**"
                )

                st.progress(
                    passed / total if total else 0
                )

        else:

            st.caption(
                "Transfer assessment results will appear here "
                "after you complete a transfer challenge."
            )

        st.divider()

        # ---------------- INSIGHTS ----------------

        st.subheader("💡 Learning Insights")

        if summary["categories"]:

            most_common = max(
                summary["categories"],
                key=summary["categories"].get
            )

            st.info(
                f"Your most frequently detected pattern is "
                f"**{most_common.replace('_', ' ').title()}**. "
                "Consider practising this concept with additional problems."
            )

        if transfer_total:

            if transfer_rate == 100:

                st.success(
                    "You passed all recorded transfer checks. "
                    "This is encouraging evidence of applying the concept to new tasks."
                )

            elif transfer_rate >= 50:

                st.warning(
                    "You have demonstrated partial transfer. "
                    "Review failed cases and continue practising."
                )

            else:

                st.warning(
                    "More transfer practice is recommended. "
                    "Review the hints and try a different example."
                )

    st.caption(
        "Note: These metrics reflect curated test cases and the current session. "
        "They are not a validated measure of programming mastery. "
        "Session history resets when the application restarts."
    )


# =====================================================
# TAB 3: ABOUT
# =====================================================

with tab3:

    st.header("About CodeMind AI")

    st.write(
        "CodeMind AI is an evidence-driven programming learning "
        "intelligence system designed to help students understand "
        "their coding misconceptions and improve through guided practice."
    )

    st.subheader("Core Features")

    features = [
        (
            "AST-Based Code Analysis",
            "Identifies suspicious programming patterns through Python AST."
        ),
        (
            "Evidence-Based Diagnosis",
            "Combines code signals and curated test outcomes."
        ),
        (
            "AI-Powered Feedback",
            "Generates explanations and progressive learning hints."
        ),
        (
            "Misconception Memory",
            "Tracks recurring programming difficulties during a session."
        ),
        (
            "Transfer Assessment",
            "Checks whether students can apply concepts to a different problem."
        ),
        (
            "Learning Analytics",
            "Visualizes test performance, diagnosis history and transfer results."
        )
    ]

    for title, description in features:

        with st.expander(title):

            st.write(description)

    st.divider()

    st.subheader("Technology Stack")

    st.write(
        "Python · Streamlit · Abstract Syntax Tree · "
        "Groq API · Pydantic · Pandas"
    )

    st.caption(
        "CodeMind AI is an educational prototype. "
        "Its diagnosis rules and small curated task bank require "
        "further validation before use as a formal assessment system."
    )
