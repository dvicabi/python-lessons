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
    ("גיליון רגיל", "", "result = \"OK\"\nranking = [2, 0, 3, 4]\nselected = [2, 3]\nskipped = [0, 4]\nactive_after = [True, True, False, False, True]\nspace_after = 0\nlimits_after = [0, 1]"),
    ("מקום קטן", "space = 2", "result = \"OK\"\nranking = [2, 0, 3, 4]\nselected = [4]\nskipped = [2, 0, 3]\nactive_after = [True, True, True, True, False]\nspace_after = 0\nlimits_after = [1, 1]"),
    ("כל העריכות נדחו", "approved = [False, False, False, False, False]", "result = \"OK\"\nranking = []\nselected = []\nskipped = []\nactive_after = [True, True, True, True, True]\nspace_after = 7\nlimits_after = [1, 2]"),
    ("מכסה ראשונה אפס", "limits = [0, 2]", "result = \"OK\"\nranking = [2, 0, 3, 4]\nselected = [3, 4]\nskipped = [2, 0]\nactive_after = [True, True, True, False, False]\nspace_after = 1\nlimits_after = [0, 0]"),
    ("אישור כתבה נוספת", "approved = [True, True, True, True, True]", "result = \"OK\"\nranking = [1, 2, 0, 3, 4]\nselected = [1, 2, 4]\nskipped = [0, 3]\nactive_after = [True, False, False, True, False]\nspace_after = 0\nlimits_after = [0, 0]"),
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
exec("active = active_after\nspace = 7\nlimits = [1, 2]\napproved = [True, True, True, True, True]", ns)
exec(code, ns)
expected = {}
exec("result = \"OK\"\nranking = [1, 0, 4]\nselected = [1, 0]\nskipped = [4]\nactive_after = [False, False, False, False, True]\nspace_after = 1\nlimits_after = [0, 1]", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("second request", key, ns[key], value)
print("PASS: second request on committed state")

# A regression test must detect the intentionally injected fault.
ns = {}
exec(base, ns)
exec("space = 10\nlimits = [1, 2]", ns)
exec(code, ns)
expected = {}
exec("result = \"OK\"\nselected = [2, 3, 4]\nspace_after = 1\nlimits_after = [0, 0]", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("regression", key, ns[key], value)
faulty = code.replace("and limits_plan[cat] > 0", "and limits_plan[cat] >= 0", 1)
assert faulty != code
ns = {}
exec(base, ns)
exec("space = 10\nlimits = [1, 2]", ns)
exec(faulty, ns)
assert any(ns[key] != value for key, value in expected.items() if key != "__builtins__"), "Injected defect was not detected"
print("PASS: regression and injected defect detected")
