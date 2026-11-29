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
    names = ["sizes","occupied","used","requests"]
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
    ("הקצאה מעורבת", "", "result = \"OK\"\nstatuses = [\"OK\", \"OK\", \"OK\", \"FULL\", \"DUPLICATE\", \"INVALID\"]\nassigned = [1, 3, 0, -1, -1, -1]\noccupied_after = [83, 81, 80, 82]\nused_after = [80, 81, 82, 83]"),
    ("שוויון", "occupied = [0, 0, 0, 0]\nrequests = [[81, 2]]", "result = \"OK\"\nstatuses = [\"OK\"]\nassigned = [2]\noccupied_after = [0, 0, 81, 0]\nused_after = [80, 81]"),
    ("אין מקום", "occupied = [90, 91, 80, 92]\nrequests = [[81, 1]]\nused = [80, 90, 91, 92]", "result = \"OK\"\nstatuses = [\"FULL\"]\nassigned = [-1]\noccupied_after = [90, 91, 80, 92]\nused_after = [80, 90, 91, 92]"),
    ("כפילות", "requests = [[80, 1], [81, 1], [81, 2]]", "result = \"OK\"\nstatuses = [\"DUPLICATE\", \"OK\", \"DUPLICATE\"]\nassigned = [-1, 1, -1]\noccupied_after = [0, 81, 80, 0]\nused_after = [80, 81]"),
    ("חבילה גדולה", "requests = [[81, 3], [82, 3], [83, 2]]", "result = \"OK\"\nstatuses = [\"OK\", \"FULL\", \"OK\"]\nassigned = [0, -1, 3]\noccupied_after = [81, 0, 80, 83]\nused_after = [80, 81, 83]"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nstatuses = [\"DUPLICATE\", \"FULL\"]\nassigned = [-1, -1]\noccupied_after = [83, 81, 80, 82]\nused_after = [80, 81, 82, 83]", prior="occupied = occupied_after\nused = used_after\nrequests = [[81, 1], [86, 1]]")
print("PASS: replay")
evaluate("requests = [[81, 3]]", "statuses = [\"OK\"]\nassigned = [0]\noccupied_after = [81, 0, 80, 0]")
print("PASS: regression")
faulty = code.replace("if sizes[j] >= requests[i][1] and occupied[j] == 0:", "if sizes[j] > requests[i][1] and occupied[j] == 0:", 1)
assert faulty != code
try:
    evaluate("requests = [[81, 3]]", "statuses = [\"OK\"]\nassigned = [0]\noccupied_after = [81, 0, 80, 0]", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
