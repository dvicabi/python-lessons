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
    ("סבב רגיל", "", "result = \"OK\"\nranking = [2, 1, 3, 0, 4]\nassignments = [[2, 0], [1, 1], [3, 2]]\nwaiting = [0, 4]\nopen_after = [True, False, False, False, True]\nfree_after = [2, 0, 1]\nclosed = 3"),
    ("אפס זמן", "free = [0, 0, 0]", "result = \"OK\"\nranking = [2, 1, 3, 0, 4]\nassignments = []\nwaiting = [2, 1, 3, 0, 4]\nopen_after = [True, True, True, True, True]\nfree_after = [0, 0, 0]\nclosed = 0"),
    ("משך פסול", "duration = [4, 6, 0, 3, 2]", "result = \"OK\"\nranking = [1, 3, 0, 4]\nassignments = [[1, 1], [3, 2], [0, 0]]\nwaiting = [4]\nopen_after = [False, False, True, False, True]\nfree_after = [3, 0, 1]\nclosed = 3"),
    ("אין פתוחות", "open_flags = [False, False, False, False, False]", "result = \"OK\"\nranking = []\nassignments = []\nwaiting = []\nopen_after = [False, False, False, False, False]\nfree_after = [7, 6, 4]\nclosed = 0"),
    ("גבול זמן", "free = [5, 8, 4]", "result = \"OK\"\nranking = [2, 1, 3, 0, 4]\nassignments = [[2, 0], [1, 1], [3, 2], [4, 1]]\nwaiting = [0]\nopen_after = [True, False, False, False, False]\nfree_after = [0, 0, 1]\nclosed = 4"),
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
exec("open_flags = open_after\nfree = free_after\n", ns)
exec(code, ns)
expected = {}
exec("result = \"OK\"\nranking = [0, 4]\nassignments = []\nwaiting = [0, 4]\nclosed = 0\nfree_after = [2, 0, 1]", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("second request", key, ns[key], value)
print("PASS: second request on committed state")

# A regression test must detect the intentionally injected fault.
ns = {}
exec(base, ns)
exec("free = [5, 8, 4]", ns)
exec(code, ns)
expected = {}
exec("assignments = [[2, 0], [1, 1], [3, 2], [4, 1]]\nclosed = 4\nfree_after = [0, 0, 1]", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("regression", key, ns[key], value)
faulty = code.replace("proposed_free[j] >= duration[i]", "proposed_free[j] > duration[i]", 1)
assert faulty != code
ns = {}
exec(base, ns)
exec("free = [5, 8, 4]", ns)
exec(faulty, ns)
assert any(ns[key] != value for key, value in expected.items() if key != "__builtins__"), "Injected defect was not detected"
print("PASS: regression and injected defect detected")
