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
    names = ["accounts","balances","used","rows"]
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
    ("קובץ מעורב", "", "result = \"OK\"\nstatuses = [\"OK\", \"OK\", \"DUPLICATE\", \"FUNDS\", \"UNKNOWN\", \"DUPLICATE\", \"OK\"]\nbalances_after = [5, 7]\nused_after = [90, 91, 92, 95]\naccepted = 3"),
    ("אפס", "rows = [[91, 10, -8]]", "result = \"OK\"\nstatuses = [\"OK\"]\nbalances_after = [0, 4]\nused_after = [90, 91]\naccepted = 1"),
    ("שדות פסולים", "rows = [[0, 10, 5], [91, 10, 0], [92, 99, 2]]", "result = \"OK\"\nstatuses = [\"INVALID\", \"INVALID\", \"UNKNOWN\"]\nbalances_after = [8, 4]\nused_after = [90]\naccepted = 0"),
    ("ניסיון חוזר", "rows = [[91, 10, -9], [91, 10, 2], [91, 20, 4]]", "result = \"OK\"\nstatuses = [\"FUNDS\", \"OK\", \"DUPLICATE\"]\nbalances_after = [10, 4]\nused_after = [90, 91]\naccepted = 1"),
    ("קובץ ריק", "rows = []", "result = \"OK\"\nstatuses = []\nbalances_after = [8, 4]\nused_after = [90]\naccepted = 0"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nstatuses = [\"OK\", \"DUPLICATE\", \"OK\"]\nbalances_after = [1, 0]\nused_after = [90, 91, 92, 95, 93, 96]\naccepted = 2", prior="balances = balances_after\nused = used_after\nrows = [[93, 10, -4], [95, 20, 1], [96, 20, -7]]")
print("PASS: replay")
evaluate("rows = [[91, 10, -8]]", "statuses = [\"OK\"]\nbalances_after = [0, 4]\naccepted = 1")
print("PASS: regression")
faulty = code.replace("elif planned[j] + row[2] < 0:", "elif planned[j] + row[2] <= 0:", 1)
assert faulty != code
try:
    evaluate("rows = [[91, 10, -8]]", "statuses = [\"OK\"]\nbalances_after = [0, 4]\naccepted = 1", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
