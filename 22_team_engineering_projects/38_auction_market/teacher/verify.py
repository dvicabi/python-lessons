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
    names = ["inventory","reserve","balances","used","bids"]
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
    ("מכרז רגיל", "", "result = \"OK\"\nstatuses = [\"STOCK\", \"WON\", \"WON\", \"STOCK\", \"RESERVE\", \"DUPLICATE\", \"WON\"]\nranking = [1, 0, 2, 3, 6]\ninventory_after = [0, 0]\nbalances_after = [6, 3, 6]\nused_after = [90, 92, 93, 96]\nrevenue = 26"),
    ("מחיר מינימום מדויק", "bids = [[91, 0, 0, 1, 3]]", "result = \"OK\"\nstatuses = [\"WON\"]\nranking = [0]\ninventory_after = [2, 2]\nbalances_after = [17, 15, 6]\nused_after = [90, 91]\nrevenue = 3"),
    ("תקציב חסר", "bids = [[91, 2, 0, 2, 4], [92, 2, 0, 1, 3]]", "result = \"OK\"\nstatuses = [\"FUNDS\", \"WON\"]\nranking = [0, 1]\ninventory_after = [2, 2]\nbalances_after = [20, 15, 3]\nused_after = [90, 92]\nrevenue = 3"),
    ("שוויון מחיר", "inventory = [1, 2]\nbids = [[91, 0, 0, 1, 5], [92, 1, 0, 1, 5]]", "result = \"OK\"\nstatuses = [\"WON\", \"STOCK\"]\nranking = [0, 1]\ninventory_after = [0, 2]\nbalances_after = [15, 15, 6]\nused_after = [90, 91]\nrevenue = 5"),
    ("קלט פסול וכפול", "bids = [[91, -1, 0, 1, 4], [91, 0, 0, 1, 4], [91, 0, 0, 1, 5], [90, 0, 1, 1, 5]]", "result = \"OK\"\nstatuses = [\"INVALID\", \"WON\", \"DUPLICATE\", \"DUPLICATE\"]\nranking = [1]\ninventory_after = [2, 2]\nbalances_after = [16, 15, 6]\nused_after = [90, 91]\nrevenue = 4"),
    ("יתרה מדויקת", "bids = [[91, 2, 0, 2, 3]]", "result = \"OK\"\nstatuses = [\"WON\"]\nranking = [0]\ninventory_after = [1, 2]\nbalances_after = [20, 15, 0]\nused_after = [90, 91]\nrevenue = 6"),
    ("מזהה מתחת לסף חוזר", "bids = [[91, 0, 0, 1, 2], [91, 0, 0, 1, 5], [92, 0, 1, 1, 4]]", "result = \"OK\"\nstatuses = [\"RESERVE\", \"DUPLICATE\", \"WON\"]\nranking = [2]\ninventory_after = [3, 1]\nbalances_after = [16, 15, 6]\nused_after = [90, 92]\nrevenue = 4"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nstatuses = [\"WON\", \"DUPLICATE\", \"WON\"]\nranking = [2, 0]\ninventory_after = [0, 0]\nbalances_after = [2, 3, 1]\nused_after = [90, 92, 93, 96, 97, 91]\nrevenue = 9", prior="balances = balances_after\nused = used_after\ninventory = [2, 0]\nbids = [[91, 0, 0, 1, 4], [92, 1, 0, 1, 6], [97, 2, 0, 1, 5]]")
print("PASS: replay")
evaluate("bids = [[91, 0, 0, 1, 3]]", "statuses = [\"WON\"]\ninventory_after = [2, 2]\nrevenue = 3")
print("PASS: regression")
faulty = code.replace("if row[4] < reserve[row[2]]:", "if row[4] <= reserve[row[2]]:", 1)
assert faulty != code
try:
    evaluate("bids = [[91, 0, 0, 1, 3]]", "statuses = [\"WON\"]\ninventory_after = [2, 2]\nrevenue = 3", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
