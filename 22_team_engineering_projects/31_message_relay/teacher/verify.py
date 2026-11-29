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
    names = ["recipients","free","stored","confirmed","requests"]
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
    ("מסירה ואישור חוזר", "", "result = \"OK\"\nstatuses = [\"WAIT_ACK\", \"ACKED\", \"ACKED\", \"FULL\", \"CONFLICT\", \"ACKED\"]\nfree_after = [0, 0]\nstored_after = [[90, 0, 2], [91, 0, 3], [92, 1, 4], [94, 0, 2]]\nconfirmed_after = [90, 92, 91, 94]"),
    ("מקום מדויק", "requests = [[91, 10, 5, 1]]", "result = \"OK\"\nstatuses = [\"ACKED\"]\nfree_after = [0, 4]\nstored_after = [[90, 0, 2], [91, 0, 5]]\nconfirmed_after = [90, 91]"),
    ("אישור חסר", "requests = [[91, 20, 2, 0], [91, 20, 2, 0]]", "result = \"OK\"\nstatuses = [\"WAIT_ACK\", \"WAIT_ACK\"]\nfree_after = [5, 2]\nstored_after = [[90, 0, 2], [91, 1, 2]]\nconfirmed_after = [90]"),
    ("נתונים שגויים", "requests = [[0, 10, 1, 1], [91, 99, 1, 1], [92, 10, 0, 1], [93, 20, 1, 2]]", "result = \"OK\"\nstatuses = [\"INVALID\", \"UNKNOWN\", \"INVALID\", \"INVALID\"]\nfree_after = [5, 4]\nstored_after = [[90, 0, 2]]\nconfirmed_after = [90]"),
    ("התנגשות מזהה", "requests = [[90, 20, 2, 1], [90, 10, 3, 1], [90, 10, 2, 0]]", "result = \"OK\"\nstatuses = [\"CONFLICT\", \"CONFLICT\", \"ACKED\"]\nfree_after = [5, 4]\nstored_after = [[90, 0, 2]]\nconfirmed_after = [90]"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nstatuses = [\"ACKED\", \"FULL\", \"ACKED\"]\nfree_after = [0, 0]\nstored_after = [[90, 0, 2], [91, 0, 3], [92, 1, 4], [94, 0, 2]]\nconfirmed_after = [90, 92, 91, 94]", prior="free = free_after\nstored = stored_after\nconfirmed = confirmed_after\nrequests = [[91, 10, 3, 1], [93, 10, 3, 1], [92, 20, 4, 0]]")
print("PASS: replay")
evaluate("requests = [[91, 10, 5, 1]]", "statuses = [\"ACKED\"]\nfree_after = [0, 4]\nconfirmed_after = [90, 91]")
print("PASS: regression")
faulty = code.replace("elif free_plan[j] < row[2]:", "elif free_plan[j] <= row[2]:", 1)
assert faulty != code
try:
    evaluate("requests = [[91, 10, 5, 1]]", "statuses = [\"ACKED\"]\nfree_after = [0, 4]\nconfirmed_after = [90, 91]", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
