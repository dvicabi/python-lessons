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
    names = ["bikes","target","caps","cost","budget","limit"]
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
    ("איזון מלא", "", "result = \"OK\"\nmoves = [[3, 2, 1], [0, 1, 2], [3, 2, 1], [0, 1, 2]]\nbikes_after = [3, 3, 2, 2]\nbudget_after = 1\ndeficits = [0, 0, 0, 0]"),
    ("תקציב 2", "budget = 2", "result = \"OK\"\nmoves = [[3, 2, 1], [3, 2, 1]]\nbikes_after = [5, 1, 2, 2]\nbudget_after = 0\ndeficits = [0, 2, 0, 0]"),
    ("העברה אחת", "limit = 1", "result = \"OK\"\nmoves = [[3, 2, 1]]\nbikes_after = [5, 1, 1, 3]\nbudget_after = 6\ndeficits = [0, 2, 1, 0]"),
    ("ללא חוסר", "target = [2, 1, 0, 2]", "result = \"OK\"\nmoves = []\nbikes_after = [5, 1, 0, 4]\nbudget_after = 7\ndeficits = [0, 0, 0, 0]"),
    ("אין תורם", "bikes = [2, 1, 0, 2]", "result = \"OK\"\nmoves = []\nbikes_after = [2, 1, 0, 2]\nbudget_after = 7\ndeficits = [0, 2, 2, 0]"),
    ("תקציב אפס", "budget = 0", "result = \"OK\"\nmoves = []\nbikes_after = [5, 1, 0, 4]\nbudget_after = 0\ndeficits = [0, 2, 2, 0]"),
    ("יעד יחיד", "target = [2, 1, 2, 2]\nbudget = 2", "result = \"OK\"\nmoves = [[3, 2, 1], [3, 2, 1]]\nbikes_after = [5, 1, 2, 2]\nbudget_after = 0\ndeficits = [0, 0, 0, 0]"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nmoves = [[0, 1, 2]]\nbikes_after = [2, 4, 2, 2]\nbudget_after = 0\ndeficits = [0, 0, 0, 0]", prior="bikes = bikes_after\ntarget = [2, 4, 2, 2]\nbudget = 2\nlimit = 2")
print("PASS: replay")
evaluate("budget = 2", "moves = [[3, 2, 1], [3, 2, 1]]\nbudget_after = 0")
print("PASS: regression")
faulty = code.replace("price <= left:", "price < left:", 1)
assert faulty != code
try:
    evaluate("budget = 2", "moves = [[3, 2, 1], [3, 2, 1]]\nbudget_after = 0", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
