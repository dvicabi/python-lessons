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
    ("סבב מלא", "", "result = \"OK\"\nranking = [1, 0, 2, 3, 4]\npairs = [[1, 2], [0, 3]]\nscheduled = [[1, 2, 0], [0, 3, 2]]\nwaiting_pairs = []\nplayed_after = [4, 3, 3, 4, 2]\ncourt_after = [False, False, False]"),
    ("מגרש יחיד", "court_free = [True, False, False]", "result = \"OK\"\nranking = [1, 0, 2, 3, 4]\npairs = [[1, 2], [0, 3]]\nscheduled = [[1, 2, 0]]\nwaiting_pairs = [[0, 3]]\nplayed_after = [3, 3, 3, 3, 2]\ncourt_after = [False, False, False]"),
    ("אין מגרש", "court_free = [False, False, False]", "result = \"OK\"\nranking = [1, 0, 2, 3, 4]\npairs = [[1, 2], [0, 3]]\nscheduled = []\nwaiting_pairs = [[1, 2], [0, 3]]\nplayed_after = [3, 2, 2, 3, 2]\ncourt_after = [False, False, False]"),
    ("קבוצה לא פעילה", "active = [True, False, True, True, True]", "result = \"OK\"\nranking = [0, 2, 3, 4]\npairs = [[0, 2], [3, 4]]\nscheduled = [[0, 2, 0], [3, 4, 2]]\nwaiting_pairs = []\nplayed_after = [4, 2, 3, 4, 3]\ncourt_after = [False, False, False]"),
    ("קבוצה יחידה", "active = [True, False, False, False, False]", "result = \"OK\"\nranking = [0]\npairs = []\nscheduled = []\nwaiting_pairs = []\nplayed_after = [3, 2, 2, 3, 2]\ncourt_after = [True, False, True]"),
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
exec("met = met_after\nplayed = played_after\ncourt_free = [True, False, True]", ns)
exec(code, ns)
expected = {}
exec("result = \"OK\"\nranking = [1, 0, 2, 3, 4]\npairs = [[1, 3], [0, 2]]\nscheduled = [[1, 3, 0], [0, 2, 2]]\nplayed_after = [5, 4, 4, 5, 2]\ncourt_after = [False, False, False]", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("second request", key, ns[key], value)
print("PASS: second request on committed state")

# A regression test must detect the intentionally injected fault.
ns = {}
exec(base, ns)
exec("court_free = [False, True, True]", ns)
exec(code, ns)
expected = {}
exec("result = \"OK\"\nscheduled = [[1, 2, 1], [0, 3, 2]]\ncourt_after = [False, False, False]", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("regression", key, ns[key], value)
faulty = code.replace("court_free[i] and i not in used_courts", "i not in used_courts", 1)
assert faulty != code
ns = {}
exec(base, ns)
exec("court_free = [False, True, True]", ns)
exec(faulty, ns)
assert any(ns[key] != value for key, value in expected.items() if key != "__builtins__"), "Injected defect was not detected"
print("PASS: regression and injected defect detected")
