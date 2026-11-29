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
    names = ["jobs","used","paper","color_cap","rate","time_free","ink"]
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
    ("תור מעורב", "", "result = \"OK\"\nstatuses = [\"OK\", \"OK\", \"PAPER\", \"OK\"]\nassigned = [2, 0, -1, 0]\npaper_after = 1\ntime_after = [3, 14, 4]\nink_after = [3, 12, 2]\nused_after = [21, 22, 24]"),
    ("נייר בדיוק", "paper = 2", "result = \"OK\"\nstatuses = [\"OK\", \"PAPER\", \"PAPER\", \"PAPER\"]\nassigned = [2, -1, -1, -1]\npaper_after = 0\ntime_after = [10, 14, 4]\nink_after = [10, 12, 2]\nused_after = [21]"),
    ("אין צבע", "color_cap = [False, False, False]\njobs = [[21, 4, 1, 1], [22, 5, 0, 0]]", "result = \"OK\"\nstatuses = [\"PRINTER\", \"OK\"]\nassigned = [-1, 0]\npaper_after = 4\ntime_after = [5, 14, 8]\nink_after = [5, 12, 10]\nused_after = [22]"),
    ("דיו בדיוק", "jobs = [[21, 5, 1, 1]]", "result = \"OK\"\nstatuses = [\"OK\"]\nassigned = [2]\npaper_after = 6\ntime_after = [10, 14, 3]\nink_after = [10, 12, 0]\nused_after = [21]"),
    ("מזהה חוזר וקלט פסול", "used = [21]\njobs = [[21, 4, 1, 1], [22, 0, 0, 0], [23, 3, 2, 0]]", "result = \"OK\"\nstatuses = [\"DUPLICATE\", \"INVALID\", \"INVALID\"]\nassigned = [-1, -1, -1]\npaper_after = 9\ntime_after = [10, 14, 8]\nink_after = [10, 12, 10]\nused_after = [21]"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nstatuses = [\"PAPER\", \"OK\"]\nassigned = [-1, 0]\npaper_after = 0\ntime_after = [1, 14, 4]\nink_after = [1, 12, 2]\nused_after = [21, 22, 24, 25]", prior="paper = paper_after\ntime_free = time_after\nink = ink_after\nused = used_after\njobs = [[23, 3, 1, 1], [25, 2, 0, 1]]")
print("PASS: replay")
evaluate("paper = 2", "statuses = [\"OK\", \"PAPER\", \"PAPER\", \"PAPER\"]\npaper_after = 0")
print("PASS: regression")
faulty = code.replace("elif sheets[i] > paper_plan:", "elif sheets[i] >= paper_plan:", 1)
assert faulty != code
try:
    evaluate("paper = 2", "statuses = [\"OK\", \"PAPER\", \"PAPER\", \"PAPER\"]\npaper_after = 0", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
