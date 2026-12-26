"""Local prototype evaluator. Executes only code entered by the local user.
Do not expose this app publicly or treat subprocess execution as a security sandbox.
"""
import multiprocessing as mp
import traceback

def _worker(code, function_name, args_list, queue):
    try:
        namespace = {"__builtins__": {"range": range, "len": len, "sum": sum, "min": min,
            "max": max, "abs": abs, "int": int, "float": float, "str": str, "bool": bool,
            "list": list, "tuple": tuple, "enumerate": enumerate, "zip": zip, "print": print,
            "Exception": Exception, "ValueError": ValueError, "IndexError": IndexError}}
        exec(compile(code, "<student_submission>", "exec"), namespace, namespace)
        fn = namespace.get(function_name)
        if not callable(fn):
            queue.put({"error": f"Function '{function_name}' was not found."})
            return
        results = []
        for args in args_list:
            if not isinstance(args, tuple):
                args = (args,)
            try:
                results.append({"actual": fn(*args), "error": None})
            except Exception as exc:
                results.append({"actual": None, "error": f"{type(exc).__name__}: {exc}"})
        queue.put({"results": results})
    except Exception as exc:
        queue.put({"error": f"{type(exc).__name__}: {exc}"})

def run_tests(code, task, timeout=2):
    tests = task["tests"]
    ctx = mp.get_context("spawn")
    queue = ctx.Queue()
    process = ctx.Process(target=_worker, args=(code, task["function_name"], [t[0] if isinstance(t[0], tuple) else (t[0],) for t in tests], queue))
    process.start()
    process.join(timeout)
    if process.is_alive():
        process.terminate()
        process.join()
        return {"passed": 0, "total": len(tests), "errors": ["Execution timed out."], "results": []}
    if queue.empty():
        return {"passed": 0, "total": len(tests), "errors": ["The runner stopped without returning a result."], "results": []}
    output = queue.get()
    if "error" in output:
        return {"passed": 0, "total": len(tests), "errors": [output["error"]], "results": []}
    results = output["results"]
    passed = 0
    errors = []
    for i, (result, test) in enumerate(zip(results, tests), 1):
        expected = test[1]
        if result["error"]:
            errors.append(f"Test {i}: {result['error']}")
        elif result["actual"] == expected:
            passed += 1
        else:
            errors.append(f"Test {i}: expected {expected!r}, received {result['actual']!r}.")
    return {"passed": passed, "total": len(tests), "errors": errors, "results": results}

def evaluate_code(code, task):
    return run_tests(code, task)
