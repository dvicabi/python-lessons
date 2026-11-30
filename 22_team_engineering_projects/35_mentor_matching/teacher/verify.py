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
    names = ["pending","subject","priority","learner_slots","mentor_subject","mentor_slots","quota"]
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
    ("שיבוץ רגיל", "", "result = \"OK\"\nmatches = [[2, 2, 1], [0, 0, 0], [1, 1, 0], [3, 0, 1]]\nwaiting = []\npending_after = [False, False, False, False]\nslots_after = [[False, False], [False, False], [False, False]]\nquota_after = [0, 0, 0]"),
    ("מכסה חסרה", "quota = [1, 1, 1]", "result = \"OK\"\nmatches = [[2, 2, 1], [0, 0, 0], [1, 1, 0]]\nwaiting = [3]\npending_after = [False, False, False, True]\nslots_after = [[False, True], [False, False], [False, False]]\nquota_after = [0, 0, 0]"),
    ("העדפת זמן", "learner_slots = [[1, 0], [0], [1, 0], [0, 1]]", "result = \"OK\"\nmatches = [[2, 2, 1], [0, 0, 1], [1, 0, 0], [3, 1, 0]]\nwaiting = []\npending_after = [False, False, False, False]\nslots_after = [[False, False], [False, False], [False, False]]\nquota_after = [0, 0, 0]"),
    ("אין חונך במקצוע", "subject = [1, 1, 3, 1]", "result = \"OK\"\nmatches = [[0, 0, 0], [1, 1, 0], [3, 0, 1]]\nwaiting = [2]\npending_after = [False, False, True, False]\nslots_after = [[False, False], [False, False], [False, True]]\nquota_after = [0, 0, 1]"),
    ("ללא ממתינים", "pending = [False, False, False, False]", "result = \"OK\"\nmatches = []\nwaiting = []\npending_after = [False, False, False, False]\nslots_after = [[True, True], [True, False], [False, True]]\nquota_after = [2, 1, 1]"),
    ("אין מכסות", "quota = [0, 0, 0]", "result = \"OK\"\nmatches = []\nwaiting = [2, 0, 1, 3]\npending_after = [True, True, True, True]\nslots_after = [[True, True], [True, False], [False, True]]\nquota_after = [0, 0, 0]"),
    ("קדימות שווה", "priority = [1, 1, 1, 1]", "result = \"OK\"\nmatches = [[0, 0, 0], [1, 1, 0], [2, 2, 1], [3, 0, 1]]\nwaiting = []\npending_after = [False, False, False, False]\nslots_after = [[False, False], [False, False], [False, False]]\nquota_after = [0, 0, 0]"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nmatches = []\nwaiting = [0]\npending_after = [True, False, False, False]\nslots_after = [[False, False], [False, False], [False, False]]\nquota_after = [0, 0, 0]", prior="mentor_slots = slots_after\nquota = quota_after\npending = [True, False, False, False]")
print("PASS: replay")
evaluate("mentor_slots = [[False, True], [True, False], [False, True]]\nquota = [2, 1, 1]", "matches = [[2, 2, 1], [0, 1, 0], [3, 0, 1]]\nwaiting = [1]")
print("PASS: regression")
faulty = code.replace("elif slot == best_slot and quota_plan[j] > quota_plan[best_mentor]:", "elif quota_plan[j] > quota_plan[best_mentor]:", 1)
assert faulty != code
try:
    evaluate("mentor_slots = [[False, True], [True, False], [False, True]]\nquota = [2, 1, 1]", "matches = [[2, 2, 1], [0, 1, 0], [3, 0, 1]]\nwaiting = [1]", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
