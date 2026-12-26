def update_memory(history, diagnosis):
    # History is session-scoped and appended by the Streamlit app.
    return history

def get_student_history(history, student_id):
    return [x for x in history if x.get("student_id") == student_id and "category" in x]
