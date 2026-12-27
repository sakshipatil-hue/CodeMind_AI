# CodeMind AI
### An Evidence-Driven Programming Learning Intelligence System

CodeMind AI is an AI-assisted programming learning system designed to help students understand their coding mistakes, identify recurring programming misconceptions, and improve their problem-solving approach through evidence-based feedback.

Instead of simply displaying an error message or providing a corrected solution, CodeMind AI analyzes submitted code, evaluates test-case results, identifies potential misconceptions, and maintains a record of recurring learning patterns.

Its central idea is simple: **finding a mistake is not the same as understanding it, and correcting a solution is not the same as learning the underlying concept.**

---

## Table of Contents

1. [Problem Statement](#-problem-statement)
2. [Proposed Solution](#-proposed-solution)
3. [Key Features](#-key-features)
4. [How It Works](#-how-it-works)
5. [System Architecture](#-system-architecture)
6. [Technology Stack](#-technology-stack)
7. [Project Structure](#-project-structure)
8. [Installation and Setup](#-installation-and-setup)
9. [Environment Configuration](#-environment-configuration)
10. [Testing](#-testing)
11. [Learning Analytics](#-learning-analytics)
12. [Example Workflow](#-example-workflow)
13. [Current Limitations](#-current-limitations)
14. [Future Enhancements](#-future-enhancements)
15. [Author](#-author)

---

## 1. Problem Statement

Traditional programming practice platforms primarily focus on whether a submitted solution passes or fails test cases.

However, a failed submission does not necessarily explain:

- Why the student made a particular mistake.
- Which programming concept they misunderstood.
- Whether the same misconception has appeared in previous attempts.
- Whether the student can apply the corrected concept to a different problem.
- Whether the student is becoming dependent on hints rather than developing independent problem-solving skills.

For example, a student may repeatedly make off-by-one errors when working with Python loops. Showing a corrected loop might solve the immediate problem, but it does not necessarily address the underlying misunderstanding.

CodeMind AI explores a more learning-oriented approach by connecting code analysis, test-case evidence, misconception tracking, and progressive feedback.

---

## 2. Proposed Solution

CodeMind AI introduces an evidence-driven learning workflow that combines:

- Static Python code analysis.
- Test-case evaluation.
- Rule-based misconception diagnosis.
- AI-assisted personalized feedback.
- Student learning history.
- Transfer assessments.
- Learning analytics.

The system attempts to identify not only what went wrong, but also the potential programming misconception behind the error.

It then provides progressive hints and an opportunity to solve a different problem involving a related concept.

### Core Differentiator: Transfer Verification

Most basic coding feedback systems focus on correcting the current submission.

CodeMind AI additionally explores whether a student can apply the underlying concept to a different problem after receiving feedback.

This provides evidence of conceptual transfer rather than treating a corrected submission as proof of learning.

---

## 3. Key Features

### 3.1 Static Code Analysis

Uses Python's Abstract Syntax Tree (AST) to inspect submitted code for selected programming patterns.

Current analysis includes:

- Potential off-by-one errors in loop boundaries.
- Suspicious use of `len()` in sequence indexing.
- Statically empty loop ranges.
- Line-aware code evidence for identified patterns.

The analyzer provides evidence that can be used by the diagnosis component.

### 3.2 Test-Case Evaluation

Evaluates submitted solutions against predefined programming tasks and test cases.

The evaluation workflow helps identify:

- Passing and failing test cases.
- Expected versus actual results.
- Runtime errors.
- Overall test performance.

Test-case results are used alongside static analysis to support misconception diagnosis.

### 3.3 Evidence-Based Misconception Diagnosis

Combines different sources of evidence, including:

- AST analysis results.
- Test-case failures.
- Runtime errors.
- Selected rule-based programming patterns.

The diagnosis module uses this information to identify potential misconceptions, such as:

| Misconception | Example |
|---|---|
| Off-by-one error | Incorrect loop boundary |
| Indexing error | Accessing an invalid sequence position |
| Conditional logic error | Incorrect condition or branching logic |
| Recursion base-case error | Missing or incorrect stopping condition |

The diagnosis is intended to be evidence-based rather than relying exclusively on an LLM-generated explanation.

### 3.4 Student Misconception Memory

Maintains student-level learning history across attempts within the application session.

It tracks recurring patterns and their occurrence frequency.

For example:

- First occurrence of an indexing error.
- A later attempt containing the same pattern.
- Repeated occurrences indicating a potentially persistent misconception.

This allows the system to distinguish between an isolated coding mistake and a recurring pattern.

### 3.5 AI-Assisted Personalized Feedback

Integrates Groq-powered LLM feedback generation to support personalized programming guidance.

The feedback structure includes:

- Explanation of the identified issue.
- Three progressive hints.
- A transfer-learning objective.
- A confidence value.

The goal is to encourage students to reason through their mistakes instead of immediately receiving a complete solution.

### 3.6 Progressive Hint System

Provides hints in increasing levels of specificity:

1. **Conceptual Hint:** Points toward the underlying programming concept.
2. **Guided Hint:** Helps the student identify the relevant part of the logic.
3. **Specific Hint:** Provides more focused guidance without making the learning process entirely passive.

This approach aims to balance assistance with independent problem-solving.

### 3.7 Transfer Assessment

After feedback, students can attempt a different problem involving a related programming concept.

The assessment evaluates whether the student can apply the concept beyond the original problem.

For example:

- Original problem: Identify an off-by-one error in a loop.
- Transfer problem: Count even numbers in a sequence.

The transfer result provides an additional learning signal.

### 3.8 Learning Analytics Dashboard

Provides an overview of student performance and learning patterns.

The dashboard includes:

- Total analyzed attempts.
- Test-case pass rate.
- Recurring misconception patterns.
- Transfer assessment performance.
- Misconception distribution.
- Performance trends across attempts.
- Attempt history.
- Transfer assessment progress.
- CSV export of available attempt history.

The dashboard helps make learning progress and recurring difficulties easier to inspect.

---

## 4. How It Works

The system follows a structured workflow:

1. A student selects a programming task and submits Python code.
2. The static analyzer inspects the code for selected programming patterns.
3. The evaluator runs the submission against predefined test cases.
4. The diagnosis engine combines available evidence to identify potential misconceptions.
5. Student learning history is updated with the detected patterns.
6. The feedback component generates an explanation and progressive hints.
7. The student attempts a related transfer problem.
8. The dashboard summarizes available attempts and learning patterns.

### Workflow Overview

```text
       Student Code Submission
                 |
                 v
        Static Code Analysis
             (Python AST)
                 |
                 v
          Test Evaluation
                 |
                 v
       Evidence-Based Diagnosis
                 |
                 v
       Student Learning Memory
                 |
                 v
        AI-Assisted Feedback
                 |
                 v
        Progressive Hints
                 |
                 v
         Transfer Assessment
                 |
                 v
         Learning Analytics
```

---

## 5. System Architecture

CodeMind AI follows a modular architecture to separate individual responsibilities.

| Module | Responsibility |
|---|---|
| `analyzer.py` | Static code analysis and AST-based evidence extraction |
| `evaluator.py` | Execution and evaluation against predefined test cases |
| `diagnosis.py` | Evidence-based misconception identification |
| `feedback.py` | AI-assisted explanations and progressive hints |
| `transfer.py` | Related-concept transfer assessments |
| `analytics.py` | Learning summaries and performance analytics |
| `database.py` | Data-access and persistence-related functionality |
| `schemas.py` | Structured data models and validation |

The Streamlit application provides the user interface and connects the individual components.

---

## 6. Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / Application | Streamlit |
| Static Code Analysis | Python AST |
| AI Integration | Groq API, LLMs |
| Data Validation | Pydantic |
| Data Processing | Pandas |
| Visualization | Streamlit charts |
| Testing | Pytest |
| Version Control | Git and GitHub |

---

## 7. Project Structure

```text
CodeMind_AI/
│
├── app.py
│
├── pages/
│   ├── 1_student_workspace.py
│   └── 2_learning_dashboard.py
│
├── src/
│   ├── __init__.py
│   ├── schemas.py
│   ├── analyzer.py
│   ├── evaluator.py
│   ├── diagnosis.py
│   ├── feedback.py
│   ├── transfer.py
│   ├── analytics.py
│   └── database.py
│
├── data/
│
├── notebooks/
│   └── Cynbit_CodeMind_AI_Development.ipynb
│
├── tests/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── pytest.ini
└── README.md
```

---

## 8. Installation and Setup

Follow these steps to run CodeMind AI locally.

### Prerequisites

- Python 3.10 or later.
- Git.
- A Groq API key for AI-assisted feedback.

### Step 1: Clone the Repository

```bash
git clone https://github.com/sakshipatil-hue/CodeMind_AI.git
```

Navigate into the project directory:

```bash
cd CodeMind_AI
```

### Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
```

For macOS or Linux:

```bash
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment Variables

Create a `.env` file in the project root directory.

Copy the structure from `.env.example` and add your own Groq API key.

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application should open in your default browser.

---

## 9. Environment Configuration

CodeMind AI uses environment variables to configure AI integration.

Example `.env.example`:

```env
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=llama-3.1-8b-instant
```

Replace the placeholder with your own API key in the local `.env` file.

**Security Note:** Never commit `.env` or expose API credentials in source code, notebooks, screenshots, or GitHub commits.

The actual `.env` file is excluded through `.gitignore`.

---

## 10. Testing

The project includes unit tests for selected application components.

Run the test suite using:

```bash
python -m pytest -v
```

Testing helps verify component behavior, expected outputs, and selected edge cases.

The development notebook also contains a small synthetic prototype used to explore the diagnosis and learning-feedback workflow.

Synthetic examples are useful for functional validation but should not be interpreted as evidence of real-world model accuracy or learning improvement.

---

## 11. Learning Analytics

CodeMind AI uses attempt-level information to generate learning insights.

Some of the indicators include:

| Metric | Purpose |
|---|---|
| Total Attempts | Tracks the number of analyzed submissions |
| Test Pass Rate | Summarizes test-case performance |
| Recurring Patterns | Identifies frequently observed misconceptions |
| Transfer Pass Rate | Summarizes performance on related transfer tasks |
| Attempt History | Shows the progression of recorded submissions |

These indicators help identify patterns in student performance.

They are intended as learning-support signals, not definitive measurements of programming mastery.

---

## 12. Example Workflow

Consider a student learning Python loops.

**Scenario:** The student writes a loop with an incorrect upper boundary.

```python
numbers = [10, 20, 30, 40]

for i in range(len(numbers) - 1):
    print(numbers[i])
```

The program executes, but the last element is not processed.

CodeMind AI can:

1. Inspect the loop using AST-based analysis.
2. Identify a potential loop-boundary issue.
3. Evaluate the submission against the task's test cases.
4. Combine the available evidence to diagnose the potential misconception.
5. Record the detected pattern in the student's learning history.
6. Generate an explanation and progressive hints.
7. Offer a different problem to assess whether the student can apply the related concept.

The important distinction is that the system aims to help the student understand why the boundary is incorrect, not simply display a replacement solution.

---

## 13. Current Limitations

CodeMind AI is a developing prototype. Some limitations are important to acknowledge:

- The misconception diagnosis currently covers selected programming patterns rather than every possible coding error.
- AI feedback depends on the availability and behavior of the configured Groq model.
- Learning history is session-based and is not yet a complete persistent multi-user learning database.
- Transfer assessments currently cover a limited set of predefined tasks.
- The system's current code execution implementation is intended for controlled development and demonstration, not as a secure environment for untrusted public submissions.
- The system has not yet undergone large-scale evaluation with real student populations.

**Security:** The current execution approach is not a production-grade sandbox. Public deployment that accepts arbitrary user-submitted code requires stronger isolation, resource limits, and security controls.

---

## 14. Future Enhancements

Potential improvements include:

- Persistent student profiles and learning history.
- Broader misconception coverage across Python concepts.
- More comprehensive transfer assessments.
- Adaptive hint selection based on student behavior.
- Improved diagnosis through additional execution evidence.
- Longitudinal learning analytics.
- Secure isolated code execution infrastructure.
- Evaluation with real student submissions and learning outcomes.

These enhancements would help evolve CodeMind AI into a more comprehensive programming-learning intelligence platform.

---

## 15. Author

**Sakshi Patil**

Third-Year B.Tech Computer Science and Engineering (AI & ML) Student

Interested in Artificial Intelligence, Machine Learning, Generative AI, and building practical AI-driven applications.

- GitHub: [sakshipatil-hue](https://github.com/sakshipatil-hue)
- LinkedIn: [Sakshi Patil](https://www.linkedin.com/in/sakshi-patil-58aa86327/)

---

## Project Status

**CodeMind AI — Working Prototype**

Built as an exploration of how static code analysis, AI-assisted feedback, misconception tracking, and transfer assessments can be combined to support more meaningful programming practice.

*Understanding the mistake is the first step. Applying the concept independently is the next.*
