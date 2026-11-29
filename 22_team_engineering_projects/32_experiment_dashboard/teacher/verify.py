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
    names = ["variants","impressions","clicks","conversions","costs","seen","minimum","rows"]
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
    ("דוחות מעורבים", "", "result = \"OK\"\nstatuses = [\"OK\", \"OK\", \"OK\", \"DUPLICATE\", \"UNKNOWN\", \"INVALID\"]\nselected = 1\nrates = [200, 250, -1]\nimpressions_after = [20, 20, 5]\nclicks_after = [9, 8, 3]\nconversions_after = [4, 5, 2]\ncosts_after = [20, 17, 4]\nseen_after = [90, 91, 92, 93]"),
    ("בלי דוחות", "rows = []", "result = \"OK\"\nstatuses = []\nselected = -1\nrates = [-1, -1, -1]\nimpressions_after = [10, 8, 0]\nclicks_after = [4, 3, 0]\nconversions_after = [2, 1, 0]\ncosts_after = [10, 5, 0]\nseen_after = [90]"),
    ("סף מדויק", "minimum = 20", "result = \"OK\"\nstatuses = [\"OK\", \"OK\", \"OK\", \"DUPLICATE\", \"UNKNOWN\", \"INVALID\"]\nselected = 1\nrates = [200, 250, -1]\nimpressions_after = [20, 20, 5]\nclicks_after = [9, 8, 3]\nconversions_after = [4, 5, 2]\ncosts_after = [20, 17, 4]\nseen_after = [90, 91, 92, 93]"),
    ("סף גבוה", "minimum = 21", "result = \"OK\"\nstatuses = [\"OK\", \"OK\", \"OK\", \"DUPLICATE\", \"UNKNOWN\", \"INVALID\"]\nselected = -1\nrates = [-1, -1, -1]\nimpressions_after = [20, 20, 5]\nclicks_after = [9, 8, 3]\nconversions_after = [4, 5, 2]\ncosts_after = [20, 17, 4]\nseen_after = [90, 91, 92, 93]"),
    ("שובר שוויון בעלות", "rows = [[91, 10, 10, 4, 2, 10], [92, 20, 12, 5, 3, 10]]", "result = \"OK\"\nstatuses = [\"OK\", \"OK\"]\nselected = 1\nrates = [200, 200, -1]\nimpressions_after = [20, 20, 0]\nclicks_after = [8, 8, 0]\nconversions_after = [4, 4, 0]\ncosts_after = [20, 15, 0]\nseen_after = [90, 91, 92]"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nstatuses = [\"DUPLICATE\", \"OK\"]\nselected = 2\nrates = [200, 250, 350]\nimpressions_after = [20, 20, 20]\nclicks_after = [9, 8, 11]\nconversions_after = [4, 5, 7]\ncosts_after = [20, 17, 12]\nseen_after = [90, 91, 92, 93, 96]", prior="impressions = impressions_after\nclicks = clicks_after\nconversions = conversions_after\ncosts = costs_after\nseen = seen_after\nrows = [[91, 10, 10, 5, 2, 10], [96, 30, 15, 8, 5, 8]]")
print("PASS: replay")
evaluate("minimum = 20", "selected = 1\nrates = [200, 250, -1]")
print("PASS: regression")
faulty = code.replace("if impressions_plan[i] >= minimum and conversions_plan[i] > 0 and audit_ok:", "if impressions_plan[i] > minimum and conversions_plan[i] > 0 and audit_ok:", 1)
assert faulty != code
try:
    evaluate("minimum = 20", "selected = 1\nrates = [200, 250, -1]", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
