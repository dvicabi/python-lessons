"""Teacher integration and regression tests."""
import ast
from pathlib import Path
from copy import deepcopy

reference = (Path(__file__).resolve().parent / "reference.py").read_text(encoding="utf-8")
base, code = reference.split("# TEAM_CODE\n", 1)
code = code.split("# FINAL_REPORT\n", 1)[0]
for node in ast.walk(ast.parse(code)):
    assert not isinstance(node, (ast.Break, ast.Continue, ast.Dict, ast.Set, ast.Tuple, ast.DictComp, ast.SetComp, ast.FunctionDef, ast.ClassDef, ast.Import, ast.ImportFrom)), type(node).__name__

def evaluate(changes, expected, body=code, prior=None):
    ns = {}
    exec(base, ns)
    if prior is not None:
        exec(code, ns)
        exec(prior, ns)
    exec(changes, ns)
    names = ["grid","start","goal","budget"]
    original = {key: deepcopy(ns[key]) for key in names}
    exec(body, ns)
    for key in names:
        assert ns[key] == original[key], ("Unexpected input mutation", key)
    wanted = {}
    exec(expected, wanted)
    for key, value in wanted.items():
        if key != "__builtins__":
            assert ns[key] == value, (key, ns[key], value)

cases = [
    ("מסלול עוקף", "", "result = \"OK\"\npath = [[0, 0], [0, 1], [1, 1], [2, 1], [2, 2], [2, 3], [1, 3], [0, 3]]\ndistance = 7\nposition_after = [0, 3]\nbudget_after = 1"),
    ("תקציב חסר", "budget = 6", "result = \"BUDGET\"\npath = [[0, 0], [0, 1], [1, 1], [2, 1], [2, 2], [2, 3], [1, 3], [0, 3]]\ndistance = 7\nposition_after = [0, 0]\nbudget_after = 6"),
    ("יעד בקיר", "goal = [0, 2]", "result = \"INVALID\"\npath = []\ndistance = -1\nposition_after = [0, 0]\nbudget_after = 8"),
    ("אין מסלול", "grid = [[0, 0, 1, 0], [1, 0, 1, 0], [0, 0, 1, 0]]", "result = \"NO_PATH\"\npath = []\ndistance = -1\nposition_after = [0, 0]\nbudget_after = 8"),
    ("כבר ביעד", "goal = [0, 0]\nbudget = 0", "result = \"OK\"\npath = [[0, 0]]\ndistance = 0\nposition_after = [0, 0]\nbudget_after = 0"),
    ("מסלול באורך התקציב", "budget = 7", "result = \"OK\"\npath = [[0, 0], [0, 1], [1, 1], [2, 1], [2, 2], [2, 3], [1, 3], [0, 3]]\ndistance = 7\nposition_after = [0, 3]\nbudget_after = 0"),
    ("שני מסלולים קצרים", "grid = [[0, 0], [0, 0]]\nstart = [0, 0]\ngoal = [1, 1]\nbudget = 2", "result = \"OK\"\npath = [[0, 0], [0, 1], [1, 1]]\ndistance = 2\nposition_after = [1, 1]\nbudget_after = 0"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\npath = [[0, 3], [1, 3]]\ndistance = 1\nposition_after = [1, 3]\nbudget_after = 0", prior="start = position_after\nbudget = budget_after\ngoal = [1, 3]")
print("PASS: replay")
evaluate("budget = 7", "result = \"OK\"\nposition_after = [0, 3]\nbudget_after = 0")
print("PASS: regression")
faulty = code.replace("elif distance > budget:", "elif distance >= budget:", 1)
assert faulty != code
try:
    evaluate("budget = 7", "result = \"OK\"\nposition_after = [0, 3]\nbudget_after = 0", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
