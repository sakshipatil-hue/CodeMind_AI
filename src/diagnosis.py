def diagnose(ast_evidence, test_result, code=""):
    signals = {x["code"] for x in ast_evidence}
    errors = " ".join(test_result.get("errors", [])).lower()
    tests_failed = test_result.get("passed", 0) < test_result.get("total", 0)

    if "POSSIBLE_LOOP_BOUNDARY_ERROR" in signals:
        category, confidence = "LOOP_BOUNDARY", 0.85
        summary = "The loop may be skipping the final list element. The AST signal and test outcomes should be reviewed together."
    elif "POSSIBLE_INDEXING_ERROR" in signals or "indexerror" in errors:
        category, confidence = "INDEXING_ERROR", 0.9
        summary = "The code appears to access an index outside the valid list positions."
    elif "recursionerror" in errors:
        category, confidence = "RECURSION_BASE_CASE", 0.85
        summary = "The recursive function may be missing a stopping condition for an input such as zero."
    elif tests_failed and "if" in code and "%" in code:
        category, confidence = "CONDITIONAL_LOGIC", 0.65
        summary = "The condition may map an input to the wrong branch. Check the remainder test and the label returned by each branch."
    elif not tests_failed and not signals:
        category, confidence = "NO_ISSUE_DETECTED", 0.95
        summary = "All curated tests passed and no known AST warning was detected."
    else:
        category, confidence = "UNKNOWN", 0.35
        summary = "The available evidence is not sufficient to identify one specific misconception."
    return {"category": category, "confidence": confidence, "summary": summary,
            "evidence": ast_evidence, "tests_passed": test_result["passed"], "tests_total": test_result["total"]}
