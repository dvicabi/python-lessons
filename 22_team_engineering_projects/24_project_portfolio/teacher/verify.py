"""Teacher-only integration checks for the six student components."""
import ast
from pathlib import Path

HERE = Path(__file__).resolve().parent
reference = (HERE / "reference.py").read_text(encoding="utf-8")
base, code = reference.split("# TEAM_CODE\n", 1)
code = code.split("# FINAL_REPORT\n", 1)[0]
tree = ast.parse(code)
for node in ast.walk(tree):
    if isinstance(node, (ast.Break, ast.Continue, ast.Dict, ast.Set, ast.Tuple, ast.FunctionDef, ast.ClassDef, ast.Import, ast.ImportFrom)):
        raise AssertionError("Unexpected syntax in student-level reference: " + type(node).__name__)
cases = [
    ("בחירה מיטבית", "", "result = \"OK\"\nselected = [0, 1]\nchosen_cost = 7\nchosen_hours = 5\nchosen_value = 15\ndone_after = [True, True, False, False]\nbudget_after = 1\ntime_after = 1"),
    ("תקציב נמוך", "budget = 5", "result = \"OK\"\nselected = [2]\nchosen_cost = 5\nchosen_hours = 4\nchosen_value = 12\ndone_after = [False, False, True, False]\nbudget_after = 0\ntime_after = 2"),
    ("שעות מעטות", "time_budget = 2", "result = \"OK\"\nselected = [3]\nchosen_cost = 2\nchosen_hours = 2\nchosen_value = 4\ndone_after = [False, False, False, True]\nbudget_after = 6\ntime_after = 0"),
    ("אין תקציב", "budget = 0", "result = \"NONE\"\nselected = []\nchosen_cost = 0\nchosen_hours = 0\nchosen_value = 0\ndone_after = [False, False, False, False]\nbudget_after = 0\ntime_after = 6"),
    ("תקציב מדויק", "budget = 7", "result = \"OK\"\nselected = [0, 1]\nchosen_cost = 7\nchosen_hours = 5\nchosen_value = 15\ndone_after = [True, True, False, False]\nbudget_after = 0\ntime_after = 1"),
    ("התנגשות עם פרויקט קודם", "done = [True, False, False, True]", "result = \"OK\"\nselected = [1]\nchosen_cost = 3\nchosen_hours = 2\nchosen_value = 7\ndone_after = [True, True, False, True]\nbudget_after = 5\ntime_after = 4"),
]
for name, changes, expected_code in cases:
    ns = {}
    exec(base, ns)
    exec(changes, ns)
    exec(code, ns)
    expected = {}
    exec(expected_code, expected)
    for key, value in expected.items():
        if key != "__builtins__":
            assert ns[key] == value, (name, key, ns[key], value)
    print("PASS:", name)
print("PASS:", len(cases), "integration scenarios")

# Test the second request on the committed state of the first request.
ns = {}
exec(base, ns)
exec(code, ns)
exec("done = done_after\nbudget = 5\ntime_budget = 4", ns)
exec(code, ns)
expected = {}
exec("result = \"OK\"\nselected = [2]\nchosen_cost = 5\nchosen_hours = 4\nchosen_value = 12\ndone_after = [True, True, True, False]\nbudget_after = 0\ntime_after = 0", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("second request", key, ns[key], value)
print("PASS: second request on committed state")

# A regression test must detect the intentionally injected fault.
ns = {}
exec(base, ns)
exec("budget = 7", ns)
exec(code, ns)
expected = {}
exec("result = \"OK\"\nselected = [0, 1]\nchosen_value = 15\nbudget_after = 0", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("regression", key, ns[key], value)
faulty = code.replace("if cost <= budget and effort <= time_budget:", "if cost < budget and effort <= time_budget:", 1)
assert faulty != code
ns = {}
exec(base, ns)
exec("budget = 7", ns)
exec(faulty, ns)
assert any(ns[key] != value for key, value in expected.items() if key != "__builtins__"), "Injected defect was not detected"
print("PASS: regression and injected defect detected")
