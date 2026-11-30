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
    names = ["last_time","moisture","temp","readings","water","power"]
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
    ("סבב מעורב", "", "result = \"OK\"\nreading_status = [\"ACCEPT\", \"ACCEPT\", \"OLD\", \"INVALID\"]\nactions = [\"OK\", \"WATER\", \"NO_DATA\"]\nlast_after = [2, 3, -1]\nmoisture_after = [20, 25, 0]\ntemp_after = [40, 30, 0]\nwater_after = 1\npower_after = 1"),
    ("גבולות מדידה", "readings = [[0, 1, 30, 35], [2, 1, 100, 0]]", "result = \"OK\"\nreading_status = [\"ACCEPT\", \"ACCEPT\"]\nactions = [\"IDLE\", \"IDLE\", \"IDLE\"]\nlast_after = [1, 0, 1]\nmoisture_after = [30, 40, 100]\ntemp_after = [35, 30, 0]\nwater_after = 3\npower_after = 4"),
    ("כשל אנרגיה", "power = 2", "result = \"OK\"\nreading_status = [\"ACCEPT\", \"ACCEPT\", \"OLD\", \"INVALID\"]\nactions = [\"POWER\", \"OK\", \"NO_DATA\"]\nlast_after = [2, 3, -1]\nmoisture_after = [20, 25, 0]\ntemp_after = [40, 30, 0]\nwater_after = 1\npower_after = 1"),
    ("אין מדידות", "readings = []", "result = \"OK\"\nreading_status = []\nactions = [\"IDLE\", \"IDLE\", \"NO_DATA\"]\nlast_after = [0, 0, -1]\nmoisture_after = [40, 40, 0]\ntemp_after = [30, 30, 0]\nwater_after = 3\npower_after = 4"),
    ("מדידה ישנה", "readings = [[0, 0, 1, 50], [1, -1, 20, 20]]", "result = \"OK\"\nreading_status = [\"OLD\", \"INVALID\"]\nactions = [\"IDLE\", \"IDLE\", \"NO_DATA\"]\nlast_after = [0, 0, -1]\nmoisture_after = [40, 40, 0]\ntemp_after = [30, 30, 0]\nwater_after = 3\npower_after = 4"),
    ("מילוי משאב מדויק", "water = 2\npower = 3", "result = \"OK\"\nreading_status = [\"ACCEPT\", \"ACCEPT\", \"OLD\", \"INVALID\"]\nactions = [\"OK\", \"WATER\", \"NO_DATA\"]\nlast_after = [2, 3, -1]\nmoisture_after = [20, 25, 0]\ntemp_after = [40, 30, 0]\nwater_after = 0\npower_after = 0"),
    ("אזור חדש", "readings = [[2, 0, 10, 20]]", "result = \"OK\"\nreading_status = [\"ACCEPT\"]\nactions = [\"IDLE\", \"IDLE\", \"OK\"]\nlast_after = [0, 0, 0]\nmoisture_after = [40, 40, 10]\ntemp_after = [30, 30, 20]\nwater_after = 1\npower_after = 3"),
]
for title, changes, expected in cases:
    evaluate(changes, expected)
    print("PASS:", title)
evaluate("", "result = \"OK\"\nreading_status = [\"ACCEPT\", \"ACCEPT\"]\nactions = [\"IDLE\", \"WATER\", \"POWER\"]\nlast_after = [5, 3, 6]\nmoisture_after = [50, 25, 40]\ntemp_after = [30, 30, 40]\nwater_after = 1\npower_after = 1", prior="last_time = last_after\nmoisture = moisture_after\ntemp = temp_after\nwater = water_after\npower = power_after\nreadings = [[0, 5, 50, 30], [2, 6, 40, 40]]")
print("PASS: replay")
evaluate("readings = [[0, 0, 1, 50]]", "reading_status = [\"OLD\"]\nlast_after = [0, 0, -1]\nwater_after = 3")
print("PASS: regression")
faulty = code.replace("elif row[1] <= time_plan[zone]:", "elif row[1] < time_plan[zone]:", 1)
assert faulty != code
try:
    evaluate("readings = [[0, 0, 1, 50]]", "reading_status = [\"OLD\"]\nlast_after = [0, 0, -1]\nwater_after = 3", body=faulty)
except AssertionError:
    print("PASS: defect detected")
else:
    raise AssertionError("Defect was not detected")
print("PASS:", len(cases) + 2, "normal scenarios and one mutation check")
