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
    names = ["users","allowed","user","request_id","used","lines","versions","patch"]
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
    ("עריכה מלאה", "", "result = \"OK\"\nlines_after = [\"X\", \"Y\", \"C\"]\nversions_after = [3, 2, 3]\nused_after = [10, 11]\nchanged = 2"),
    ("גרסה ישנה", "patch = [[0, 2, \"X\"], [1, 0, \"Y\"]]", "result = \"CONFLICT\"\nlines_after = [\"A\", \"B\", \"C\"]\nversions_after = [2, 1, 3]\nused_after = [10]\nchanged = 0"),
    ("הרשאה חסרה", "patch = [[2, 3, \"Z\"]]", "result = \"PERMISSION\"\nlines_after = [\"A\", \"B\", \"C\"]\nversions_after = [2, 1, 3]\nused_after = [10]\nchanged = 0"),
    ("כפילות", "patch = [[0, 2, \"X\"], [0, 2, \"Y\"]]", "result = \"PATCH\"\nlines_after = [\"A\", \"B\", \"C\"]\nversions_after = [2, 1, 3]\nused_after = [10]\nchanged = 0"),
    ("מזהה חוזר", "request_id = 10", "result = \"REQUEST\"\nlines_after = [\"A\", \"B\", \"C\"]\nversions_after = [2, 1, 3]\nused_after = [10]\nchanged = 0"),
    ("משתמש שני", "user = 102\npatch = [[2, 3, \"Z\"]]", "result = \"OK\"\nlines_after = [\"A\", \"B\", \"Z\"]\nversions_after = [2, 1, 4]\nused_after = [10, 11]\nchanged = 1"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"CONFLICT\"\nlines_after = [\"X\", \"Y\", \"C\"]\nversions_after = [3, 2, 3]\nused_after = [10, 11]\nchanged = 0", prior="lines = lines_after\nversions = versions_after\nused = used_after\nuser = 102\nrequest_id = 12\npatch = [[1, 1, \"W\"], [2, 3, \"Z\"]]")
print("PASS: replay")
evaluate("patch = [[0, 1, \"OLD\"]]", "result = \"CONFLICT\"\nlines_after = [\"A\", \"B\", \"C\"]\nversions_after = [2, 1, 3]\nchanged = 0")
print("PASS: regression")
faulty = code.replace("if versions[row[0]] != row[1]:", "if versions[row[0]] < row[1]:", 1)
assert faulty != code
try:
    evaluate("patch = [[0, 1, \"OLD\"]]", "result = \"CONFLICT\"\nlines_after = [\"A\", \"B\", \"C\"]\nversions_after = [2, 1, 3]\nchanged = 0", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
