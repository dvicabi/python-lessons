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
    names = ["pending","sizes","priority","capacity","rate","free","outputs"]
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
    ("סבב רגיל", "", "result = \"OK\"\nassignments = [[0, 0, 2], [1, 0, 1]]\nstatuses = [\"DONE\", \"MISMATCH\", \"WAIT\"]\nfree_after = [0, 0, 2]\npending_after = [False, True, True]"),
    ("אפס זמן", "free = [0, 0, 0]", "result = \"OK\"\nassignments = []\nstatuses = [\"WAIT\", \"WAIT\", \"WAIT\"]\nfree_after = [0, 0, 0]\npending_after = [True, True, True]"),
    ("זמן מדויק", "free = [2, 0, 2]", "result = \"OK\"\nassignments = [[0, 0, 2]]\nstatuses = [\"DONE\", \"WAIT\", \"WAIT\"]\nfree_after = [0, 0, 0]\npending_after = [False, True, True]"),
    ("עבודה שכבר הושלמה", "pending = [False, True, True]", "result = \"OK\"\nassignments = [[1, 0, 1], [2, 0, 2]]\nstatuses = [\"SKIP\", \"MISMATCH\", \"DONE\"]\nfree_after = [1, 0, 3]\npending_after = [False, True, False]"),
    ("כשל עובד", "outputs = [[7, 7, -1], [9, 8, 9], [4, -1, 4]]", "result = \"OK\"\nassignments = [[0, 0, 2], [1, 0, 1]]\nstatuses = [\"FAILED\", \"MISMATCH\", \"WAIT\"]\nfree_after = [0, 0, 2]\npending_after = [True, True, True]"),
    ("רק שני עובדים זמינים", "free = [5, 6, 0]", "result = \"OK\"\nassignments = [[0, 0, 1], [2, 0, 1]]\nstatuses = [\"DONE\", \"WAIT\", \"FAILED\"]\nfree_after = [2, 0, 0]\npending_after = [False, True, True]"),
    ("עבודה אחרונה בלבד", "pending = [False, False, True]", "result = \"OK\"\nassignments = [[2, 0, 2]]\nstatuses = [\"SKIP\", \"SKIP\", \"DONE\"]\nfree_after = [4, 6, 3]\npending_after = [False, False, False]"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nassignments = [[1, 0, 1], [2, 0, 2]]\nstatuses = [\"SKIP\", \"DONE\", \"DONE\"]\nfree_after = [0, 1, 2]\npending_after = [False, False, False]", prior="pending = pending_after\nfree = [4, 7, 3]\noutputs = [[7, 7, 7], [9, 9, 9], [4, -1, 4]]")
print("PASS: replay")
evaluate("", "result = \"OK\"\nstatuses = [\"DONE\", \"MISMATCH\", \"WAIT\"]\npending_after = [False, True, True]")
print("PASS: regression")
faulty = code.replace("elif result_a != result_b:", "elif result_a == result_b:", 1)
assert faulty != code
try:
    evaluate("", "result = \"OK\"\nstatuses = [\"DONE\", \"MISMATCH\", \"WAIT\"]\npending_after = [False, True, True]", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
