from src.analyzer import analyze_code

def test_loop_boundary_signal():
    code = "def f(a):\n    for i in range(len(a)-1):\n        print(a[i])"
    assert any(x["code"] == "POSSIBLE_LOOP_BOUNDARY_ERROR" for x in analyze_code(code))

def test_index_signal():
    code = "def f(a):\n    return a[len(a)]"
    assert any(x["code"] == "POSSIBLE_INDEXING_ERROR" for x in analyze_code(code))

def test_syntax_error():
    assert analyze_code("def broken(:")
