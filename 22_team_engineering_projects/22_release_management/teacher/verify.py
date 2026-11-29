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
    ("תוכנית רגילה", "", "result = \"OK\"\norder = [1, 2, 3]\nunresolved = []\nselected = [1, 3]\ndeferred = [2]\nreleased_after = [True, True, False, True, False]\ntime_after = 0\nrisk_after = 0"),
    ("תלות נכשלה", "tests_ok = [True, False, True, True, False]", "result = \"OK\"\norder = [3]\nunresolved = [2]\nselected = [3]\ndeferred = []\nreleased_after = [True, False, False, True, False]\ntime_after = 4\nrisk_after = 2"),
    ("סיכון מוגבל", "risk_budget = 1", "result = \"OK\"\norder = [1, 2, 3]\nunresolved = []\nselected = [3]\ndeferred = [1, 2]\nreleased_after = [True, False, False, True, False]\ntime_after = 4\nrisk_after = 0"),
    ("זמן קצר", "time_budget = 3", "result = \"OK\"\norder = [1, 2, 3]\nunresolved = []\nselected = [3]\ndeferred = [1, 2]\nreleased_after = [True, False, False, True, False]\ntime_after = 1\nrisk_after = 2"),
    ("כל הבדיקות עברו", "tests_ok = [True, True, True, True, True]\ntime_budget = 8\nrisk_budget = 4", "result = \"OK\"\norder = [1, 2, 3, 4]\nunresolved = []\nselected = [1, 2]\ndeferred = [3, 4]\nreleased_after = [True, True, True, False, False]\ntime_after = 1\nrisk_after = 0"),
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
exec("released = released_after\ntests_ok = [True, True, True, True, True]\ntime_budget = 3\nrisk_budget = 2", ns)
exec(code, ns)
expected = {}
exec("result = \"OK\"\norder = [2, 4]\nunresolved = []\nselected = [2]\ndeferred = [4]\nreleased_after = [True, True, True, True, False]\ntime_after = 0\nrisk_after = 0", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("second request", key, ns[key], value)
print("PASS: second request on committed state")

# A regression test must detect the intentionally injected fault.
ns = {}
exec(base, ns)
exec("time_budget = 3", ns)
exec(code, ns)
expected = {}
exec("result = \"OK\"\nselected = [3]\nreleased_after = [True, False, False, True, False]\ntime_after = 1\nrisk_after = 2", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("regression", key, ns[key], value)
faulty = code.replace("if ready and times[i] <= time_plan and risks[i] <= risk_plan:", "if times[i] <= time_plan and risks[i] <= risk_plan:", 1)
assert faulty != code
ns = {}
exec(base, ns)
exec("time_budget = 3", ns)
exec(faulty, ns)
assert any(ns[key] != value for key, value in expected.items() if key != "__builtins__"), "Injected defect was not detected"
print("PASS: regression and injected defect detected")
