"""Teacher-only integration checks for the six student components."""
import ast
from pathlib import Path

HERE = Path(__file__).resolve().parent
reference = (HERE / "reference.py").read_text(encoding="utf-8")
base, code = reference.split("# TEAM_CODE\n", 1)
code = code.split("# FINAL_REPORT\n", 1)[0]
tree = ast.parse(code)
for node in ast.walk(tree):
    if isinstance(node, (ast.Break, ast.Continue, ast.Dict, ast.Set, ast.Tuple, ast.FunctionDef, ast.ClassDef, ast.Import, ast.ImportFrom)):
        raise AssertionError("Unexpected syntax in student-level reference: " + type(node).__name__)
cases = [
    ("הצלחה", "", "result = \"PASS\"\nchosen = 2\ncompleted_after = [True, False, True, False, False]\nminutes_after = 6\nused_after = [20, 21]"),
    ("כשל לימודי", "score = 69", "result = \"RETRY\"\nchosen = 2\ncompleted_after = [True, False, False, False, False]\nminutes_after = 6\nused_after = [20, 21]"),
    ("ציון פסול", "score = 101", "result = \"SCORE\"\nchosen = 2\ncompleted_after = [True, False, False, False, False]\nminutes_after = 9\nused_after = [20]"),
    ("אין זמן", "minutes_left = 2", "result = \"TIME\"\nchosen = -1\ncompleted_after = [True, False, False, False, False]\nminutes_after = 2\nused_after = [20]"),
    ("הכל הושלם", "completed = [True, True, True, True, True]", "result = \"PREREQ\"\nchosen = -1\ncompleted_after = [True, True, True, True, True]\nminutes_after = 9\nused_after = [20]"),
    ("סף מעבר", "score = 70", "result = \"PASS\"\nchosen = 2\ncompleted_after = [True, False, True, False, False]\nminutes_after = 6\nused_after = [20, 21]"),
]
for name, changes, expected_code in cases:
    ns = {}
    exec(base, ns)
    exec(changes, ns)
    exec(code, ns)
    expected = {}
    exec(expected_code, expected)
    for key, value in expected.items():
        if key != "__builtins__":
            assert ns[key] == value, (name, key, ns[key], value)
    print("PASS:", name)
print("PASS:", len(cases), "integration scenarios")

# Test the second request on the committed state of the first request.
ns = {}
exec(base, ns)
exec(code, ns)
exec("completed = completed_after\nminutes_left = minutes_after\nused = used_after\nattempt_id = 22", ns)
exec(code, ns)
expected = {}
exec("result = \"PASS\"\nchosen = 1\ncompleted_after = [True, True, True, False, False]\nminutes_after = 1\nused_after = [20, 21, 22]", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("second request", key, ns[key], value)
print("PASS: second request on committed state")

# A regression test must detect the intentionally injected fault.
ns = {}
exec(base, ns)
exec("score = 70", ns)
exec(code, ns)
expected = {}
exec("result = \"PASS\"\ncompleted_after = [True, False, True, False, False]\nminutes_after = 6", expected)
for key, value in expected.items():
    if key != "__builtins__":
        assert ns[key] == value, ("regression", key, ns[key], value)
faulty = code.replace("passed = score_ok and score >= 70", "passed = score_ok and score > 70", 1)
assert faulty != code
ns = {}
exec(base, ns)
exec("score = 70", ns)
exec(faulty, ns)
assert any(ns[key] != value for key, value in expected.items() if key != "__builtins__"), "Injected defect was not detected"
print("PASS: regression and injected defect detected")
