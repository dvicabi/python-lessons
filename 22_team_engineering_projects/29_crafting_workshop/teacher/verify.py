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
    names = ["inventory","recipes","output_item","yields","energy_cost","energy","used","requests"]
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
    ("שרשרת ייצור", "", "result = \"OK\"\nstatuses = [\"MATERIAL\", \"OK\", \"OK\", \"OK\", \"ENERGY\", \"DUPLICATE\"]\ninventory_after = [1, 3, 1, 0]\nenergy_after = 1\nused_after = [12, 13, 14]"),
    ("אנרגיה בדיוק", "energy = 4\nrequests = [[11, 0, 2]]", "result = \"OK\"\nstatuses = [\"OK\"]\ninventory_after = [2, 2, 2, 0]\nenergy_after = 0\nused_after = [11]"),
    ("חומר חסר", "requests = [[11, 0, 4], [12, 1, 1]]", "result = \"OK\"\nstatuses = [\"MATERIAL\", \"MATERIAL\"]\ninventory_after = [6, 2, 0, 0]\nenergy_after = 12\nused_after = []"),
    ("מזהה חוזר", "used = [12]\nrequests = [[12, 0, 1], [13, 0, 0], [14, 3, 1]]", "result = \"OK\"\nstatuses = [\"DUPLICATE\", \"INVALID\", \"INVALID\"]\ninventory_after = [6, 2, 0, 0]\nenergy_after = 12\nused_after = [12]"),
    ("סדר שונה", "requests = [[11, 0, 1], [12, 1, 1]]", "result = \"OK\"\nstatuses = [\"OK\", \"OK\"]\ninventory_after = [4, 1, 0, 1]\nenergy_after = 7\nused_after = [11, 12]"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nstatuses = [\"OK\", \"DUPLICATE\", \"MATERIAL\"]\ninventory_after = [1, 2, 0, 1]\nenergy_after = 1\nused_after = [12, 13, 14, 11]", prior="inventory = inventory_after\nused = used_after\nenergy = 4\nrequests = [[11, 1, 1], [12, 0, 1], [16, 0, 1]]")
print("PASS: replay")
evaluate("energy = 4\nrequests = [[11, 0, 2]]", "statuses = [\"OK\"]\ninventory_after = [2, 2, 2, 0]\nenergy_after = 0")
print("PASS: regression")
faulty = code.replace("elif energy_need[i] > energy_plan:", "elif energy_need[i] >= energy_plan:", 1)
assert faulty != code
try:
    evaluate("energy = 4\nrequests = [[11, 0, 2]]", "statuses = [\"OK\"]\ninventory_after = [2, 2, 2, 0]\nenergy_after = 0", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
