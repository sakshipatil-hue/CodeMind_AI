from src.diagnosis import diagnose

def test_loop_diagnosis():
    evidence = [{"code": "POSSIBLE_LOOP_BOUNDARY_ERROR", "line": 2, "message": "warning"}]
    result = diagnose(evidence, {"passed": 1, "total": 2, "errors": []})
    assert result["category"] == "LOOP_BOUNDARY"
