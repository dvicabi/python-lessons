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
    names = ["active","sizes","equipment_need","values","speaker","allowed_slots","caps","room_free","room_price","equipment_free","budget","speaker_bookings"]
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
    ("תיק פעילויות מיטבי", "", "result = \"OK\"\nselected = [[1, 0], [0, 0], [-1, -1]]\ntotal_value = 15\ntotal_cost = 8\nactive_after = [False, False, True]\nrooms_after = [[False, False], [True, True]]\nequipment_after = [1, 1]\nbudget_after = 1\nspeaker_after = [[1, 1], [1, 0]]"),
    ("תקציב גבוה", "budget = 10", "result = \"OK\"\nselected = [[0, 0], [-1, -1], [1, 1]]\ntotal_value = 18\ntotal_cost = 10\nactive_after = [False, True, False]\nrooms_after = [[False, True], [True, False]]\nequipment_after = [1, 0]\nbudget_after = 0\nspeaker_after = [[1, 0], [2, 1]]"),
    ("תקציב 6", "budget = 6", "result = \"OK\"\nselected = [[-1, -1], [-1, -1], [0, 1]]\ntotal_value = 10\ntotal_cost = 6\nactive_after = [True, True, False]\nrooms_after = [[True, True], [False, True]]\nequipment_after = [0, 3]\nbudget_after = 0\nspeaker_after = [[2, 0]]"),
    ("ציוד בחלון אחד", "equipment_free = [0, 3]", "result = \"OK\"\nselected = [[-1, -1], [-1, -1], [1, 1]]\ntotal_value = 10\ntotal_cost = 6\nactive_after = [True, True, False]\nrooms_after = [[True, True], [True, False]]\nequipment_after = [0, 0]\nbudget_after = 3\nspeaker_after = [[2, 1]]"),
    ("אין פעילויות", "active = [False, False, False]", "result = \"NONE\"\nselected = [[-1, -1], [-1, -1], [-1, -1]]\ntotal_value = 0\ntotal_cost = 0\nactive_after = [False, False, False]\nrooms_after = [[True, True], [True, True]]\nequipment_after = [3, 3]\nbudget_after = 9\nspeaker_after = []"),
    ("תקציב מדויק", "budget = 8", "result = \"OK\"\nselected = [[1, 0], [0, 0], [-1, -1]]\ntotal_value = 15\ntotal_cost = 8\nactive_after = [False, False, True]\nrooms_after = [[False, False], [True, True]]\nequipment_after = [1, 1]\nbudget_after = 0\nspeaker_after = [[1, 1], [1, 0]]"),
    ("מנחה כבר משובץ", "speaker_bookings = [[1, 0]]", "result = \"OK\"\nselected = [[-1, -1], [-1, -1], [0, 1]]\ntotal_value = 10\ntotal_cost = 6\nactive_after = [True, True, False]\nrooms_after = [[True, True], [False, True]]\nequipment_after = [0, 3]\nbudget_after = 3\nspeaker_after = [[1, 0], [2, 0]]"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nselected = [[-1, -1], [-1, -1], [0, 1]]\ntotal_value = 10\ntotal_cost = 6\nactive_after = [False, False, False]\nrooms_after = [[False, False], [False, True]]\nequipment_after = [0, 1]\nbudget_after = 0\nspeaker_after = [[1, 1], [1, 0], [2, 0]]", prior="active = active_after\nroom_free = rooms_after\nspeaker_bookings = speaker_after\nbudget = 6\nequipment_free = [3, 1]")
print("PASS: replay")
evaluate("budget = 8", "result = \"OK\"\nselected = [[1, 0], [0, 0], [-1, -1]]\ntotal_value = 15\ntotal_cost = 8\nbudget_after = 0")
print("PASS: regression")
faulty = code.replace("if cost_sum > budget:", "if cost_sum >= budget:", 1)
assert faulty != code
try:
    evaluate("budget = 8", "result = \"OK\"\nselected = [[1, 0], [0, 0], [-1, -1]]\ntotal_value = 15\ntotal_cost = 8\nbudget_after = 0", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
