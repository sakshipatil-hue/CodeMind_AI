# CodeMind AI

An evidence-driven Python learning prototype that combines AST signals, curated tests, misconception diagnosis, progressive hints, session memory, and transfer practice.

## 1. Setup

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```

Windows:
```bash
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

## 2. Configure Groq (optional)

Copy `.env.example` to `.env` and add your Groq API key. Never commit `.env` to GitHub.

If no API key is configured, the app uses rule-based fallback feedback. If the configured model is unavailable, it also falls back and shows that AI feedback could not be reached.

## 3. Run

```bash
streamlit run app.py
```

## Important safety limitation

This is a **local demonstration prototype**. The evaluator runs submitted code in a separate Python process with a timeout and a restricted built-ins dictionary, but this is **not a security sandbox**. A subprocess and restricted built-ins do not prevent all malicious code, resource exhaustion, or operating-system access. Run only code you trust. Do not deploy this app publicly or accept untrusted submissions until a genuine sandbox (for example, a properly configured isolated container/worker with resource and network restrictions) has been implemented and independently tested.

## Current scope and limitations

- Learning history is stored only in Streamlit session state and resets when the session ends.
- The task bank is small and curated.
- AST warnings are heuristic signals, not proof of a misconception.
- Transfer scores are evidence on a few test cases, not proof of permanent mastery.
- This is a functional prototype, not a validated educational measurement system.
