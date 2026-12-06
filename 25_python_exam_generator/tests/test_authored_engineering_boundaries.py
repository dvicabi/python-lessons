"""Independent input cases for the six reviewed, list-only engineering programs."""
import ast
import contextlib
import copy
import io
import itertools
import json
from pathlib import Path
import unittest


SOURCE = Path(__file__).resolve().parents[1] / "authored" / "engineering_projects.json"


class EngineeringBoundaryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        document = json.loads(SOURCE.read_text(encoding="utf-8"))
        cls.questions = {q["family_id"].removeprefix("authored_engineering_"): q
                         for q in document["variants"][0]["questions"]}

    def run_program(self, name, **inputs):
        # Replace only named fixture assignments, then execute the reviewed
        # repository reference. Imported/model output never enters this path.
        tree = ast.parse(self.questions[name]["solution_code"])
        replaced = set()
        for index, statement in enumerate(tree.body):
            if (isinstance(statement, ast.Assign) and len(statement.targets) == 1
                    and isinstance(statement.targets[0], ast.Name)
                    and statement.targets[0].id in inputs):
                variable = statement.targets[0].id
                tree.body[index] = ast.parse(f"{variable} = {inputs[variable]!r}").body[0]
                replaced.add(variable)
        self.assertEqual(replaced, set(inputs), "Every boundary input must replace an actual fixture")
        environment = {}
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(ast.fix_missing_locations(tree), str(SOURCE), "exec"), environment)
        return environment

    def test_alarm_requires_unbroken_confirmations_at_inclusive_thresholds(self):
        cases = [
            ([], [], False, 0),
            ([80, 80], [[1, "ON"]], True, 0),
            ([80, 80, 70, 70], [[1, "ON"], [3, "OFF"]], False, 0),
            ([81, 75, 82, 82], [[3, "ON"]], True, 0),
            ([80, -1, 80], [], False, 1),
            ([80, 80, 70, 101, 70, 70], [[1, "ON"], [5, "OFF"]], False, 1),
            ([80, 80, 70, 75, 70], [[1, "ON"]], True, 0),
            ([0, 100, 100, 0, 0], [[2, "ON"], [4, "OFF"]], False, 0),
        ]
        for measurements, expected_changes, alarm, invalid in cases:
            with self.subTest(measurements=measurements):
                state = self.run_program("confirmed_alarm", measurements=measurements)
                self.assertEqual(state["changes"], expected_changes)
                self.assertIs(state["alarm"], alarm)
                self.assertEqual(state["invalid_count"], invalid)

    def test_reservation_failure_never_changes_any_resource(self):
        cases = [
            ([3, 0], [0, 0], [1, 2], True, [0, 0]),
            ([3, 0], [0, 0], [2, 2], False, [3, 0]),
            ([2, 3], [-1], [1], False, [2, 3]),
            ([2, 3], [2], [1], False, [2, 3]),
            ([2, 3], [0], [0], False, [2, 3]),
            ([2, 3], [0], [-1], False, [2, 3]),
            ([], [], [], True, []),
            ([5], [], [], True, [5]),
            ([5, 0], [0, 1], [3, 1], False, [5, 0]),
        ]
        for available, ids, quantities, committed, expected in cases:
            with self.subTest(available=available, ids=ids, quantities=quantities):
                state = self.run_program("atomic_reservation", available=available,
                                         resource_ids=ids, quantities=quantities)
                self.assertIs(state["committed"], committed)
                self.assertEqual(state["available"], expected)
                self.assertEqual(state["resource_ids"], ids)
                self.assertEqual(state["quantities"], quantities)

    def test_scans_match_distinct_occurrences_and_preserve_original_indices(self):
        cases = [
            ([], [], [], [], []),
            (["A"], [], [], [], [0]),
            ([], ["A"], [], [0], []),
            (["A", "A"], ["A", "A", "A"], [[0, 0], [1, 1]], [2], []),
            (["B", "A", "B"], ["B", "B", "A"], [[0, 0], [1, 2], [2, 1]], [], []),
            (["A", "B"], ["X"], [], [0], [0, 1]),
            (["A", "B", "A"], ["A"], [[0, 0]], [], [1, 2]),
        ]
        for expected, scanned, matches, unexpected, missing in cases:
            with self.subTest(expected=expected, scanned=scanned):
                state = self.run_program("scan_reconciliation", expected=expected, scanned=scanned)
                self.assertEqual(state["matches"], matches)
                self.assertEqual(state["unexpected"], unexpected)
                self.assertEqual(state["missing"], missing)
                self.assertEqual(state["expected"], expected)
                self.assertEqual(state["scanned"], scanned)

    def test_data_validity_precedes_veto_and_veto_precedes_majority(self):
        votes = [[-1, -1, -1], [0, 0, 0], [1, 0, 0], [0, 1, 1],
                 [1, 1, -1], [1, -1, 1], [-1, 1, 1], [-1, 2, 1],
                 [2, 0, 0], [1, 1, 0], [1, 1, 2]]
        expected = ["REJECT", "REVIEW", "REVIEW", "APPROVE", "APPROVE", "APPROVE",
                    "REJECT", "INVALID", "INVALID", "APPROVE", "INVALID"]
        self.assertEqual(self.run_program("quorum_veto", votes=votes)["decisions"], expected)
        self.assertEqual(self.run_program("quorum_veto", votes=[])["decisions"], [])

    def test_version_selection_uses_numeric_precedence_compatibility_and_stable_ties(self):
        cases = [
            ([2, 4, 1], [[2, 3, 99], [2, 4, 1], [3, 0, 0]], [True] * 3, -1),
            ([2, 4, 1], [[2, 4, 2], [2, 10, 0], [2, 4, 99]], [True] * 3, 1),
            ([2, 4, 1], [[2, 10, 0], [2, 10, 0]], [True, True], 0),
            ([2, 4, 1], [[2, 20, 0], [2, 4, 2]], [False, True], 1),
            ([0, 0, 0], [[0, 0, 1], [0, 1, 0], [1, 0, 0]], [True] * 3, 1),
            ([2, 4, 1], [], [], -1),
            ([2, 4, 1], [[2, 4, 2]], [False], -1),
            ([2, 4, 1], [[1, 99, 99], [2, 0, 99]], [True, True], -1),
        ]
        for installed, versions, enabled, selected in cases:
            with self.subTest(installed=installed, versions=versions, enabled=enabled):
                state = self.run_program("compatible_versions", installed=installed,
                                         versions=versions, enabled=enabled)
                self.assertEqual(state["best_index"], selected)
                self.assertEqual(state["installed"], installed)
                self.assertEqual(state["versions"], versions)
                self.assertEqual(state["enabled"], enabled)

    def test_coverage_selection_obeys_marginal_gain_ties_and_budget_boundaries(self):
        cases = [
            (3, [[1, 1, 0], [0, 1, 1]], [3, 2], 3, [1], 2, [0]),
            (2, [[1, 0], [0, 1]], [2, 2], 2, [0], 2, [1]),
            (2, [[1, 0], [1, 0], [0, 1]], [1, 1, 1], 3, [0, 2], 2, []),
            (3, [[1, 1, 0], [1, 0, 1], [0, 0, 1]], [1, 2, 1], 2, [0, 2], 2, []),
            (0, [[], []], [1, 1], 5, [], 0, []),
            (3, [], [], 5, [], 0, [0, 1, 2]),
            (2, [[1, 1]], [1], 0, [], 0, [0, 1]),
            (1, [[0]], [1], 5, [], 0, [0]),
            (2, [[1, 0], [0, 1]], [3, 3], 3, [0], 3, [1]),
        ]
        for count, coverage, durations, budget, chosen, spent, uncovered in cases:
            with self.subTest(coverage=coverage, durations=durations, budget=budget):
                before = copy.deepcopy(coverage)
                state = self.run_program("budgeted_test_coverage", requirement_count=count,
                                         coverage=coverage, durations=durations, budget=budget)
                self.assertEqual(state["selected_indexes"], chosen)
                self.assertEqual(state["spent"], spent)
                self.assertEqual(state["uncovered"], uncovered)
                self.assertLessEqual(state["spent"], budget)
                self.assertEqual(state["coverage"], before)
                self.assertEqual(state["durations"], durations)

    def test_claimed_greedy_counterexample_has_a_strictly_better_feasible_subset(self):
        state = self.run_program("budgeted_test_coverage")
        coverage, durations, budget = state["coverage"], state["durations"], state["budget"]
        best = 0
        for subset in itertools.product([False, True], repeat=len(coverage)):
            if sum(d for d, selected in zip(durations, subset) if selected) <= budget:
                covered = {column for row, selected in zip(coverage, subset) if selected
                           for column, value in enumerate(row) if value}
                best = max(best, len(covered))
        achieved = state["requirement_count"] - len(state["uncovered"])
        self.assertEqual((achieved, best), (4, 6))
        self.assertEqual(durations[1] + durations[2], budget)


if __name__ == "__main__":
    unittest.main()
