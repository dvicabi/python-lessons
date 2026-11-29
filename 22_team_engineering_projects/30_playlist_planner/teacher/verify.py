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
    names = ["artists","durations","scores","enabled","played","last_artist","budget","limit"]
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
    ("רצף רגיל", "", "result = \"OK\"\nselected = [2, 1]\nminutes_after = 1\nplayed_after = [4, 2, 1]\nlast_artist_after = 1"),
    ("ללא יוצר קודם", "last_artist = -1", "result = \"OK\"\nselected = [1, 2]\nminutes_after = 1\nplayed_after = [4, 1, 2]\nlast_artist_after = 2"),
    ("זמן קצר", "budget = 2", "result = \"OK\"\nselected = [3]\nminutes_after = 0\nplayed_after = [4, 3]\nlast_artist_after = 3"),
    ("כל הקטעים נבחרו בעבר", "played = [0, 1, 2, 3, 4]", "result = \"OK\"\nselected = []\nminutes_after = 9\nplayed_after = [0, 1, 2, 3, 4]\nlast_artist_after = 1"),
    ("הגבלת אורך", "limit = 1", "result = \"OK\"\nselected = [2]\nminutes_after = 4\nplayed_after = [4, 2]\nlast_artist_after = 2"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nselected = [3, 0]\nminutes_after = 0\nplayed_after = [4, 2, 1, 3, 0]\nlast_artist_after = 1", prior="played = played_after\nlast_artist = last_artist_after\nbudget = 6")
print("PASS: replay")
evaluate("", "result = \"OK\"\nselected = [2, 1]\nminutes_after = 1")
print("PASS: regression")
faulty = code.replace("durations[i] <= time_plan and artists[i] != artist_plan", "durations[i] <= time_plan", 1)
assert faulty != code
try:
    evaluate("", "result = \"OK\"\nselected = [2, 1]\nminutes_after = 1", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
