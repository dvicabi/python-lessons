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
    names = ["members","plans","price","period","allowance","credits","expires","remaining","today","used","events"]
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
    ("חידוש ושימוש", "", "result = \"OK\"\nstatuses = [\"EXPIRED\", \"RENEWED\", \"USED\", \"DUPLICATE\", \"FUNDS\", \"USED\", \"QUOTA\"]\ncredits_after = [6, 8]\nexpires_after = [10, 9]\nremaining_after = [0, 0]\nused_after = [90, 92, 93, 95]\ncharged = 6\nconsumed = 7"),
    ("חידוש לפני תפוגה", "events = [[91, 10, 1, 0]]\ntoday = 3", "result = \"OK\"\nstatuses = [\"RENEWED\"]\ncredits_after = [6, 8]\nexpires_after = [10, 9]\nremaining_after = [4, 3]\nused_after = [90, 91]\ncharged = 6\nconsumed = 0"),
    ("שימוש בדיוק במכסה", "today = 4\nevents = [[91, 10, 2, 2]]", "result = \"OK\"\nstatuses = [\"USED\"]\ncredits_after = [12, 8]\nexpires_after = [5, 9]\nremaining_after = [0, 3]\nused_after = [90, 91]\ncharged = 0\nconsumed = 2"),
    ("קלט פסול", "events = [[91, 10, 1, 1], [92, 99, 2, 1], [90, 20, 2, 1]]", "result = \"OK\"\nstatuses = [\"INVALID\", \"UNKNOWN\", \"DUPLICATE\"]\ncredits_after = [12, 8]\nexpires_after = [5, 9]\nremaining_after = [2, 3]\nused_after = [90]\ncharged = 0\nconsumed = 0"),
    ("יתרה בדיוק", "credits = [6, 8]\nevents = [[91, 10, 1, 0]]", "result = \"OK\"\nstatuses = [\"RENEWED\"]\ncredits_after = [0, 8]\nexpires_after = [10, 9]\nremaining_after = [4, 3]\nused_after = [90, 91]\ncharged = 6\nconsumed = 0"),
    ("שימוש חוזר לאחר הצלחה", "today = 4\nevents = [[91, 10, 2, 1], [91, 10, 2, 1]]", "result = \"OK\"\nstatuses = [\"USED\", \"DUPLICATE\"]\ncredits_after = [12, 8]\nexpires_after = [5, 9]\nremaining_after = [1, 3]\nused_after = [90, 91]\ncharged = 0\nconsumed = 1"),
    ("חידוש לקוח אחר", "credits = [12, 9]\nevents = [[91, 20, 1, 0], [92, 20, 2, 7]]", "result = \"OK\"\nstatuses = [\"RENEWED\", \"USED\"]\ncredits_after = [12, 0]\nexpires_after = [5, 19]\nremaining_after = [2, 0]\nused_after = [90, 91, 92]\ncharged = 9\nconsumed = 7"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nstatuses = [\"RENEWED\", \"USED\", \"DUPLICATE\"]\ncredits_after = [0, 8]\nexpires_after = [15, 9]\nremaining_after = [2, 0]\nused_after = [90, 92, 93, 95, 97, 98]\ncharged = 6\nconsumed = 2", prior="credits = credits_after\nexpires = expires_after\nremaining = remaining_after\nused = used_after\ntoday = 10\nevents = [[97, 10, 1, 0], [98, 10, 2, 2], [95, 20, 2, 3]]")
print("PASS: replay")
evaluate("events = [[91, 10, 2, 1]]", "statuses = [\"EXPIRED\"]\nremaining_after = [2, 3]\nconsumed = 0")
print("PASS: regression")
faulty = code.replace("elif today >= expiry_plan[j]:", "elif today > expiry_plan[j]:", 1)
assert faulty != code
try:
    evaluate("events = [[91, 10, 2, 1]]", "statuses = [\"EXPIRED\"]\nremaining_after = [2, 3]\nconsumed = 0", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
