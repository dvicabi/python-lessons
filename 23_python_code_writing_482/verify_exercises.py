"""Verify the commented example solutions or student-written exercise files."""
import argparse
import ast
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
START = "# >>> EXAMPLE SOLUTION"
END = "# <<< END EXAMPLE SOLUTION"
FORBIDDEN = (ast.Break, ast.Continue, ast.Dict, ast.Set, ast.Tuple,
             ast.DictComp, ast.SetComp, ast.Import, ast.ImportFrom)


def extract_solution(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    if lines.count(START) != 1 or lines.count(END) != 1:
        raise ValueError("Missing or duplicate solution markers")
    first = lines.index(START)
    last = lines.index(END)
    if last <= first:
        raise ValueError("Invalid solution markers")
    result = []
    for line in lines[first + 1:last]:
        if line == "#":
            result.append("")
        elif line.startswith("# "):
            result.append(line[2:])
        else:
            raise ValueError("Example must remain commented")
    code = "\n".join(result) + "\n"
    if not code.strip():
        raise ValueError("Empty example solution")
    return code


def check_syntax(code, relative):
    tree = ast.parse(code, filename=relative)
    nodes = list(ast.walk(tree))
    for node in nodes:
        if isinstance(node, FORBIDDEN):
            raise ValueError("Disallowed syntax: " + type(node).__name__)
    topic = relative.split("/")[0]
    if topic in ("01_print_output", "02_variables_strings", "03_arithmetic",
                 "04_conditions", "05_while", "06_for",
                 "07_nested_loops_challenges", "08_nested_loops_no_break_continue"):
        blocked = (ast.List, ast.ListComp, ast.FunctionDef, ast.AsyncFunctionDef,
                   ast.ClassDef, ast.Lambda)
        if any(isinstance(node, blocked) for node in nodes):
            raise ValueError("Advanced syntax before lists/functions")
    if topic in ("01_print_output", "02_variables_strings", "03_arithmetic"):
        if any(isinstance(node, (ast.If, ast.IfExp, ast.For, ast.While)) for node in nodes):
            raise ValueError("Conditions or loops before their topic")
    if topic == "04_conditions":
        if any(isinstance(node, (ast.For, ast.While)) for node in nodes):
            raise ValueError("Loops in conditions topic")
    if topic == "05_while" and any(isinstance(node, ast.For) for node in nodes):
        raise ValueError("Use while in this topic")
    if topic == "06_for" and any(isinstance(node, ast.While) for node in nodes):
        raise ValueError("Use for in this topic")
    if topic == "09_loops_with_lists":
        if any(isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.Lambda)) for node in nodes):
            raise ValueError("Functions/classes before their topic")
    if topic == "10_functions_writing" and any(isinstance(node, ast.ClassDef) for node in nodes):
        raise ValueError("Classes before their topic")
    if topic == "01_print_output":
        for stmt in tree.body:
            if not (isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call)
                    and isinstance(stmt.value.func, ast.Name) and stmt.value.func.id == "print"):
                raise ValueError("Print-only exercise")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--student", action="store_true",
                        help="Run your own executable code, not the commented reference")
    parser.add_argument("target", nargs="?", default="",
                        help="Relative topic or exercise path")
    args = parser.parse_args()
    target = args.target.replace("\\", "/").strip("/")
    records = []
    for case_file in sorted(ROOT.rglob("cases.json")):
        records.extend(json.loads(case_file.read_text(encoding="utf-8")))
    names = [row["file"] for row in records]
    actual_files = sorted(p.relative_to(ROOT).as_posix()
                          for p in ROOT.rglob("exercise_*.py"))
    if sorted(names) != actual_files or len(names) != 482:
        raise SystemExit("Exercise files and cases.json are not in agreement")
    selected = [row for row in records
                if not target or row["file"] == target or row["file"].startswith(target + "/")]
    if not selected:
        raise SystemExit("No exercises match the requested target")
    passed = 0
    failed = 0
    for row in selected:
        path = ROOT / row["file"]
        try:
            code = path.read_text(encoding="utf-8") if args.student else extract_solution(path)
            check_syntax(code, row["file"])
            for number, case in enumerate(row["examples"], 1):
                run = subprocess.run([sys.executable, "-c", code],
                                     input=case["input"], text=True,
                                     encoding="utf-8", capture_output=True,
                                     cwd=ROOT, timeout=5)
                if run.returncode == 0 and run.stdout == case["output"]:
                    passed += 1
                else:
                    failed += 1
                    print("FAIL:", row["file"], "example", number)
                    print("Expected:", repr(case["output"]))
                    print("Actual:  ", repr(run.stdout))
                    if run.stderr:
                        print(run.stderr)
        except (OSError, ValueError, SyntaxError, subprocess.TimeoutExpired) as exc:
            failed += 1
            print("FAIL:", row["file"], str(exc))
    print("Exercises:", len(selected), "| Passed examples:", passed, "| Failures:", failed)
    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
