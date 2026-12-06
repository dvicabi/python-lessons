"""Independent boundary oracles for the reviewed, in-repository school sources.

Only known source solutions are executed in a temporary directory. No imported
or model-provided question is accepted here. Literal replacements let early
courses test top-level programs without introducing functions before they are taught.
"""
import ast
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]

INPUT_CASES = {'authored_school_conditions_exclusive_status': [['0\n1\n', 'INVALID\n'],
                                                 ['5000\n10\n', 'AUTO\n'],
                                                 ['100\n11\n', 'MANUAL\n'],
                                                 ['-2\n30\n', 'INVALID\n']],
 'authored_school_conditions_lexicographic_winner': [['2\n0\n7\n2\n0\n9\n', 'A\n20 20\n'],
                                                     ['2\n0\n9\n2\n0\n7\n', 'B\n20 20\n'],
                                                     ['2\n0\n7\n2\n0\n7\n', 'TIE\n20 20\n'],
                                                     ['0\n2\n1\n0\n1\n20\n', 'B\n-8 -4\n']],
 'authored_school_conditions_priority_counterexamples': [['-1\n', 'INVALID\n'],
                                                         ['0\n', 'NORMAL\n'],
                                                         ['79\n', 'NORMAL\n'],
                                                         ['80\n', 'ALERT\n'],
                                                         ['100\n', 'ALERT\n']],
 'authored_school_conditions_reservation_priority': [['yes\nno\n5\n', 'DENIED\n'],
                                                     ['no\nyes\n1\n', 'WALK_IN\n'],
                                                     ['no\nyes\n0\n', 'WAIT\n']],
 'authored_school_conditions_tiered_parking': [['15\n', '0\n'],
                                               ['16\n', '8\n'],
                                               ['60\n', '8\n'],
                                               ['61\n', '11\n'],
                                               ['90\n', '11\n'],
                                               ['91\n', '14\n'],
                                               ['1000\n', '23\n']],
 'authored_school_loops_atomic_load': [['10\n0\n', '0 0 10\n'],
                                       ['10\n1\n10\n', '1 0 0\n'],
                                       ['5\n2\n8\n3\n', '1 1 2\n']],
 'authored_school_loops_parenthesis_monitor': [['\n', 'VALID\n0\n'],
                                               [')(\n', 'INVALID\n'],
                                               ['((()))\n', 'VALID\n3\n'],
                                               ['(()\n', 'INVALID\n']],
 'authored_school_loops_rising_run': [['0\n', '0\n'],
                                      ['1\n-7\n', '1\n'],
                                      ['3\n9\n8\n7\n', '1\n'],
                                      ['2\n5\n5\n', '1\n']],
 'authored_school_loops_sentinel_accounting': [['-1\n', '0 0\n'],
                                               ['9\n-1\n', '1 9\n'],
                                               ['1\n1\n1\n-1\n', '3 3\n']],
 'authored_school_loops_weighted_identifier': [['0\n', '0\n'], ['12\n', '7\n'], ['012\n', '5\n']],
 'authored_school_start_calibration_inverse': [['200\n800\n200\n0\n', '0.0\n200.0\n'],
                                               ['200\n800\n800\n100\n', '100.0\n800.0\n'],
                                               ['200\n800\n50\n125\n', '-25.0\n950.0\n'],
                                               ['-100\n100\n0\n50\n', '50.0\n0.0\n']],
 'authored_school_start_identifier_and_units': [['TA\n0000\n0\n', 'TA/0000\n0 0\n'],
                                                ['B7\n07\n1000\n', 'B7/07\n1 0\n']],
 'authored_school_start_numeric_input': [['0\n0\n12\n', '0\n0\n'], ['0\n5\n12\n', '5\n60\n']],
 'authored_school_start_whole_ratio': [['0\n', '0 0 0\n'],
                                       ['3\n', '0 0 3\n'],
                                       ['5\n', '2 3 0\n'],
                                       ['25\n', '10 15 0\n']]}

class SchoolBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.questions = {}
        for path in sorted((ROOT / "authored").glob("school_*.json")):
            document = json.loads(path.read_text(encoding="utf-8"))
            for variant in document["variants"]:
                for question in variant["questions"]:
                    cls.questions[question["family_id"]] = question

    def run_case(self, family_id, expected, *, stdin="", replacements=None):
        source = self.questions[family_id]["solution_code"]
        if replacements:
            tree = ast.parse(source)
            remaining = set(replacements)
            for statement in tree.body:
                if (isinstance(statement, ast.Assign) and len(statement.targets) == 1
                        and isinstance(statement.targets[0], ast.Name)):
                    name = statement.targets[0].id
                    if name in remaining:
                        statement.value = ast.parse(repr(replacements[name]), mode="eval").body
                        remaining.remove(name)
            self.assertEqual(remaining, set(), "Every replacement must target a real top-level input")
            source = ast.unparse(ast.fix_missing_locations(tree))
        env = {name: value for name, value in os.environ.items()
               if name in {"PATH", "SYSTEMROOT", "WINDIR", "TMPDIR"}}
        env["PYTHONIOENCODING"] = "utf-8"
        with tempfile.TemporaryDirectory(prefix="school-boundary-") as temporary:
            result = subprocess.run([sys.executable, "-c", source], input=stdin,
                                    capture_output=True, text=True, cwd=temporary,
                                    env=env, timeout=5)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, expected)

    def test_input_boundaries(self):
        for family_id, cases in INPUT_CASES.items():
            for stdin, expected in cases:
                with self.subTest(family=family_id, stdin=stdin):
                    self.run_case(family_id, expected, stdin=stdin)

    def test_latest_report_preserves_last_occurrence_order(self):
        cases = [
            ([], [], "[]\n[]\n"),
            ([1, 1, 1], [2, 3, 4], "[1]\n[4]\n"),
            ([2, 1, 2, 3], [20, 10, 21, 30], "[1, 2, 3]\n[10, 21, 30]\n"),
            ([7], [-2], "[7]\n[-2]\n"),
        ]
        for ids, values, expected in cases:
            with self.subTest(ids=ids, values=values):
                self.run_case("authored_school_lists_latest_record", expected,
                              replacements={"ids": ids, "values": values})

    def test_gravity_empty_full_and_single_columns(self):
        cases = [
            ([[0], [0], [0]], "[[0], [0], [0]]\n"),
            ([[2], [3], [4]], "[[2], [3], [4]]\n"),
            ([[0], [6], [0], [9]], "[[0], [0], [6], [9]]\n"),
            ([[4, 0, 7]], "[[4, 0, 7]]\n"),
            ([[0, 2], [0, 0], [0, 3]], "[[0, 0], [0, 2], [0, 3]]\n"),
        ]
        for board, expected in cases:
            with self.subTest(board=board):
                self.run_case("authored_school_lists_column_gravity", expected,
                              replacements={"board": board})

    def test_perimeter_counts_degenerate_shapes_once(self):
        cases = [
            ([[5]], "5\n"),
            ([[1, 2, 3]], "6\n"),
            ([[1], [2], [3]], "6\n"),
            ([[1, 2], [3, 4]], "10\n"),
            ([[1, 2, 3], [4, 999, 5], [6, 7, 8]], "36\n"),
        ]
        for numbers, expected in cases:
            with self.subTest(numbers=numbers):
                self.run_case("authored_school_lists_perimeter_once", expected,
                              replacements={"numbers": numbers})

    def test_run_compression_is_not_global_deduplication(self):
        cases = [
            ([], "[]\n[]\n"),
            ([4], "[4]\n[1]\n"),
            ([4, 4, 4], "[4]\n[3]\n"),
            ([3, 3, 1, 3, 3, 3], "[3, 1, 3]\n[2, 1, 3]\n"),
            ([1, 2, 1, 2], "[1, 2, 1, 2]\n[1, 1, 1, 1]\n"),
        ]
        for values, expected in cases:
            with self.subTest(values=values):
                self.run_case("authored_school_lists_adjacent_runs", expected,
                              replacements={"values": values})

    def test_seating_selection_is_atomic_and_ordered(self):
        cases = [
            ([], 1, "-1 -1\n[]\n"),
            ([[], []], 1, "-1 -1\n[[], []]\n"),
            ([[0, 0], [0, 0]], 3, "-1 -1\n[[0, 0], [0, 0]]\n"),
            ([[1, 1], [1, 1]], 1, "-1 -1\n[[1, 1], [1, 1]]\n"),
            ([[0, 0, 1, 0, 0]], 2, "0 0\n[[1, 1, 1, 0, 0]]\n"),
            ([[1, 0, 0], [0, 0, 0]], 2, "0 1\n[[1, 1, 1], [0, 0, 0]]\n"),
            ([[0, 1, 0], [0, 0, 1]], 3, "-1 -1\n[[0, 1, 0], [0, 0, 1]]\n"),
        ]
        for seats, group_size, expected in cases:
            with self.subTest(seats=seats, group_size=group_size):
                self.run_case("authored_school_lists_contiguous_seats", expected,
                              replacements={"seats": seats, "group_size": group_size})


if __name__ == "__main__":
    unittest.main()
