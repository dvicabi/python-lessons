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
    ("אצווה רגילה", "", "result = \"OK\"\nranking = [1, 0, 3, 2]\nselected = [1, 3]\nwaiting = [0, 2]\nstock_after = [1, 1, 2]\nquota_after = 0\npending_after = [True, False, True, False]"),
    ("מכסה קטנה", "quota = 3", "result = \"OK\"\nranking = [1, 0, 3, 2]\nselected = [0]\nwaiting = [1, 3, 2]\nstock_after = [3, 2, 3]\nquota_after = 0\npending_after = [False, True, True, True]"),
    ("אין מלאי", "stock = [0, 0, 0]", "result = \"OK\"\nranking = [1, 0, 3, 2]\nselected = []\nwaiting = [1, 0, 3, 2]\nstock_after = [0, 0, 0]\nquota_after = 7\npending_after = [True, True, True, True]"),
    ("סל פסול", "carts = [[[0, 2], [1, 1]], [[0, -1]], [[2, 2]], [[1, 2], [2, 1]]]", "result = \"OK\"\nranking = [0, 3, 2]\nselected = [0, 3]\nwaiting = [2]\nstock_after = [3, 0, 2]\nquota_after = 1\npending_after = [False, True, True, False]"),
    ("מכסה אפס", "quota = 0", "result = \"OK\"\nranking = [1, 0, 3, 2]\nselected = []\nwaiting = [1, 0, 3, 2]\nstock_after = [5, 3, 3]\nquota_after = 0\npending_after = [True, True, True, True]"),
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
exec("pending = pending_after\nstock = stock_after\nquota = 3", ns)
exec(code, ns)
expected = {}
exec("result = \"OK\"\nranking = [0, 2]\nselected = [2]\nwaiting = [0]\nstock_after = [1, 1, 0]\nquota_after = 1\npending_after = [True, False, False, False]", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("second request", key, ns[key], value)
print("PASS: second request on committed state")

# A regression test must detect the intentionally injected fault.
ns = {}
exec(base, ns)
exec("quota = 3", ns)
exec(code, ns)
expected = {}
exec("selected = [0]\nstock_after = [3, 2, 3]\nquota_after = 0", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("regression", key, ns[key], value)
faulty = code.replace("ok = units[i] <= quota_plan", "ok = units[i] < quota_plan", 1)
assert faulty != code
ns = {}
exec(base, ns)
exec("quota = 3", ns)
exec(faulty, ns)
assert any(ns[key] != value for key, value in expected.items() if key != "__builtins__"), "Injected defect was not detected"
print("PASS: regression and injected defect detected")
