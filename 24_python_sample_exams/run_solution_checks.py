"""Run trusted reference solutions and their tests from Markdown files.

Usage:
    python run_solution_checks.py
    python run_solution_checks.py 001 007
    python run_solution_checks.py --strict

This tool is not a security sandbox. Do not use it for untrusted submissions.
"""

import argparse
import ast
from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parent
BLOCK = re.compile(r"^" + chr(96) * 3 + r"python[ \t]*\n(.*?)^" + chr(96) * 3 + r"[ \t]*$", re.M | re.S)
SIGNATURE = re.compile(r"^def [A-Za-z_]\w*\([^\n]*\):[ \t]*$", re.M)


def read_blocks(path):
    return BLOCK.findall(path.read_text(encoding="utf-8"))


def signature_of(node):
    return node.name, ast.dump(node.args, include_attributes=False)


def verify_and_run(exam_id, timeout):
    exam_path = ROOT / f"exam_{exam_id}.md"
    solution_path = ROOT / f"solution_{exam_id}.md"

    if not exam_path.is_file():
        return False, 0, "exam file missing"
    if not solution_path.is_file():
        return False, 0, "solution file missing"

    try:
        expected = set()
        for block in read_blocks(exam_path):
            for header in SIGNATURE.findall(block):
                node = ast.parse(header.rstrip() + "\n    pass\n").body[0]
                expected.add(signature_of(node))

        blocks = read_blocks(solution_path)
        if not blocks:
            raise ValueError("no Python code blocks found")
        source = "\n\n".join(block.rstrip() for block in blocks)
        tree = ast.parse(source)
        functions = {
            signature_of(node)
            for node in tree.body
            if isinstance(node, ast.FunctionDef)
        }
        if not expected:
            raise ValueError("no expected signatures found in the exam")
        missing = sorted(name for name, args in expected
                         if (name, args) not in functions)
        if missing:
            raise ValueError("missing or mismatched signatures: " + ", ".join(missing))
        if not any(name == "main" for name, _ in functions):
            raise ValueError("missing main() test function")

        assertions = sum(isinstance(node, ast.Assert) for node in ast.walk(tree))
        if assertions == 0:
            raise ValueError("no assertion checks found")

        result = subprocess.run(
            [sys.executable, "-I", "-c", source + "\n\nmain()\n"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        if result.returncode:
            detail = result.stderr.strip() or result.stdout.strip()
            return False, assertions, detail or f"exit status {result.returncode}"
        return True, assertions, f"{len(expected)} signatures; {assertions} assertions"

    except (OSError, SyntaxError, ValueError, subprocess.TimeoutExpired) as error:
        return False, 0, str(error)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("exams", nargs="*", type=int, help="Exam numbers")
    parser.add_argument("--timeout", type=float, default=10.0, help="Seconds per exam")
    parser.add_argument("--strict", action="store_true",
                        help="Fail if any selected exam lacks a solution")
    args = parser.parse_args()
    if args.timeout <= 0:
        parser.error("timeout must be positive")

    all_ids = sorted(path.stem.split("_")[-1] for path in ROOT.glob("exam_[0-9][0-9][0-9].md"))
    if any(number < 1 or number > 999 for number in args.exams):
        parser.error("exam numbers must be between 1 and 999")
    requested = list(dict.fromkeys(f"{number:03d}" for number in args.exams)) if args.exams else all_ids

    passed = failed = skipped = assertion_total = 0
    for exam_id in requested:
        exam = ROOT / f"exam_{exam_id}.md"
        solution = ROOT / f"solution_{exam_id}.md"
        if exam.is_file() and not solution.is_file() and not args.exams and not args.strict:
            skipped += 1
            continue
        ok, assertions, detail = verify_and_run(exam_id, args.timeout)
        if ok:
            passed += 1
            assertion_total += assertions
            print(f"PASS {exam_id}: {detail}")
        else:
            failed += 1
            print(f"FAIL {exam_id}: {detail}")

    print(f"\nPassed: {passed}; Failed: {failed}; Without solutions: {skipped}")
    print(f"Passed assertions: {assertion_total}")
    return int(failed > 0 or passed == 0)


if __name__ == "__main__":
    sys.exit(main())
