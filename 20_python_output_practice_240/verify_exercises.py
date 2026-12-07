#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Run all 740 exercises and compare stdout with their embedded final answer."""
from pathlib import Path
import subprocess
import sys
import io
import tokenize

ROOT = Path(__file__).resolve().parent
START = "# >>> EXPECTED OUTPUT"
END = "# <<< END EXPECTED OUTPUT"

def check(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    # Preserve the original exercises; enforce the restriction on all new loop exercises.
    new_multi_condition = (
        (path.parent.name in {'05_while', '06_for'} and path.stem.split('_')[-1].isdigit()
         and int(path.stem.split('_')[-1]) >= 41)
        or (path.parent.name == '07_nested_loops_challenges' and path.stem.split('_')[-1].isdigit()
            and int(path.stem.split('_')[-1]) >= 3)
    )
    if new_multi_condition or path.parent.name == '08_nested_loops_no_break_continue' or '09_loops_with_lists' in path.parts or '10_functions_output_tracing' in path.parts or '11_classes_output_tracing' in path.parts or '12_mixed_code_tracing' in path.parts:
        source = '\n'.join(lines) + '\n'
        tokens = tokenize.generate_tokens(io.StringIO(source).readline)
        if any(tok.type == tokenize.NAME and tok.string in {'break', 'continue'} for tok in tokens):
            return 'Forbidden break/continue statement'
    try:
        first = lines.index(START)
        last = lines.index(END, first + 1)
    except ValueError:
        return "Missing solution markers"

    target_lines = lines[first + 1:last]
    if not target_lines or any(not line.startswith("# ") for line in target_lines):
        return "Malformed solution comments"

    expected = "\n".join(line[2:] for line in target_lines)
    try:
        result = subprocess.run(
            [sys.executable, str(path)],
            capture_output=True,
            text=True,
            encoding="utf-8",
            timeout=5,
            check=False,
        )
    except subprocess.TimeoutExpired:
        return "Timeout (possible infinite loop)"

    if result.returncode:
        return "Python error: " + result.stderr[:500]
    # Python print(..., end="!") may legitimately omit the last newline.
    actual = result.stdout.rstrip("\n")
    if actual != expected:
        return f"Expected {expected!r}, got {actual!r}"
    return None

def main():
    exercises = sorted(ROOT.rglob("exercise_*.py"))
    failures = []
    for file in exercises:
        error = check(file)
        if error is not None:
            failures.append((file.relative_to(ROOT), error))
    for path, reason in failures:
        print(f"FAIL {path}: {reason}")
    print(f"Checked: {len(exercises)} | Passed: {len(exercises) - len(failures)} | Failed: {len(failures)}")
    if len(exercises) != 740 or failures:
        raise SystemExit(1)

if __name__ == "__main__":
    main()
