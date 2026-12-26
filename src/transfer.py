from src.evaluator import run_tests

def evaluate_transfer(code, task):
    result = run_tests(code, task)
    ratio = result["passed"] / result["total"] if result["total"] else 0
    if ratio == 1:
        interpretation = "Strong evidence of transfer on this small set of checks."
    elif ratio >= 0.5:
        interpretation = "Partial evidence of transfer. Review the failed cases and practise again."
    elif ratio > 0:
        interpretation = "Limited evidence of transfer so far."
    else:
        interpretation = "No successful transfer demonstrated on these checks yet."
    return {**result, "interpretation": interpretation}
