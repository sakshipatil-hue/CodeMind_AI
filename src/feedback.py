import os
import json

def _fallback(diagnosis):
    category = diagnosis["category"].replace("_", " ").lower()
    hints = [
        "Trace the code with the smallest test input and write down what each variable contains.",
        "Compare the number of items you need to process with the number of loop iterations or valid indexes.",
        "Check the boundary condition carefully, then rerun the supplied examples."
    ]
    return {"source": "fallback", "explanation": f"The current evidence suggests: {category}. {diagnosis['summary']}",
            "hints": hints, "transfer_objective": f"Apply the idea behind {category} to a different problem."}

def generate_feedback(code, task, diagnosis, test_result, history):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return _fallback(diagnosis)
    try:
        from groq import Groq
        from src.schemas import AIFeedback
        model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
        client = Groq(api_key=api_key)
        prompt = f"""
You are a patient programming tutor. Return only valid JSON with keys:
explanation (string), hints (array of exactly 3 strings), transfer_objective (string), confidence (number 0 to 1).
Use only supplied evidence. Do not claim certainty from an AST warning alone. Do not reveal the complete solution in hints.
Problem: {task['title']}
Student code:
{code}
Diagnosis: {diagnosis}
Test result: {test_result}
Previous history: {history}
"""
        response = client.chat.completions.create(
            model=model, temperature=0.2, max_tokens=900,
            response_format={"type": "json_object"},
            messages=[{"role": "user", "content": prompt}],
        )
        raw = json.loads(response.choices[0].message.content)
        validated = AIFeedback.model_validate(raw)
        return {"source": "groq", **validated.model_dump()}
    except Exception as exc:
        result = _fallback(diagnosis)
        result["source"] = "fallback"
        result["explanation"] += f" (AI feedback unavailable: {type(exc).__name__}.)"
        return result
