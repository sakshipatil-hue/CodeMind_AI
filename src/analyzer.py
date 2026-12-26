import ast

def analyze_code(code: str, function_name: str | None = None) -> list[dict]:
    findings = []
    try:
        tree = ast.parse(code)
    except SyntaxError as exc:
        return [{"line": exc.lineno or 1, "code": "SYNTAX_ERROR", "message": f"Syntax error: {exc.msg}"}]

    for node in ast.walk(tree):
        if isinstance(node, ast.For) and isinstance(node.iter, ast.Call):
            if isinstance(node.iter.func, ast.Name) and node.iter.func.id == "range":
                args = node.iter.args
                for arg in args:
                    if (isinstance(arg, ast.BinOp) and isinstance(arg.op, ast.Sub)
                        and isinstance(arg.right, ast.Constant) and arg.right.value == 1
                        and isinstance(arg.left, ast.Call)
                        and isinstance(arg.left.func, ast.Name) and arg.left.func.id == "len"):
                        findings.append({"line": node.lineno, "code": "POSSIBLE_LOOP_BOUNDARY_ERROR",
                                         "message": "Loop upper bound uses len(...) - 1; range already excludes its stop value."})
        if isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Call):
            call = node.slice
            if isinstance(call.func, ast.Name) and call.func.id == "len":
                findings.append({"line": node.lineno, "code": "POSSIBLE_INDEXING_ERROR",
                                 "message": "Indexing with len(sequence) is usually one position beyond the final valid index."})
    return findings
