"""Independent contract oracles for the harder, locally authored question families.

Only trusted catalog code is executed. These checks deliberately do not reuse
the assertions or expected answers embedded in a generated question.
"""
import ast
from collections import deque
from contextlib import redirect_stdout
import copy
import importlib.util
import io
import itertools
import math
import random
import unittest

from examgen.catalog import FAMILIES


FAMILIES_BY_ID = {family["id"]: family for family in FAMILIES}


def question(family_id, seed=731):
    family = FAMILIES_BY_ID[family_id]
    kind = "write" if "write" in family["kinds"] else family["kinds"][0]
    return family["build"](random.Random(seed), kind)


def reference_namespace(family_id, replacements=None, definitions_only=False):
    """Replace only explicitly named top-level input values, never the algorithm."""
    tree = ast.parse(question(family_id)["solution_code"])
    replacements = replacements or {}
    replaced = set()
    if definitions_only:
        tree.body = [node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.ClassDef, ast.Import, ast.ImportFrom))]
    for node in tree.body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1 or not isinstance(node.targets[0], ast.Name):
            continue
        name = node.targets[0].id
        if name not in replacements:
            continue
        value = ast.parse(repr(replacements[name]), mode="eval").body
        if isinstance(node.value, ast.Call) and isinstance(node.value.func, ast.Attribute) and node.value.func.attr in {"DataFrame", "array"}:
            node.value.args[0] = value
        else:
            node.value = value
        replaced.add(name)
    if replaced != set(replacements):
        raise AssertionError(f"Input assignments changed: {set(replacements) - replaced}")
    ast.fix_missing_locations(tree)
    namespace = {}
    with redirect_stdout(io.StringIO()):
        exec(compile(tree, "<trusted-catalog-reference>", "exec"), namespace)
    return namespace


def exhaustive_shortest_paths(graph, start, target):
    if start == target:
        return 1
    lengths = []
    def enumerate_paths(current, path):
        for neighbor in graph[current]:
            if neighbor in path:
                continue
            if neighbor == target:
                lengths.append(len(path))
            else:
                enumerate_paths(neighbor, path + [neighbor])
    enumerate_paths(start, [start])
    return lengths.count(min(lengths)) if lengths else 0


class HardFamilyContracts(unittest.TestCase):
    def test_bfs_counts_against_exhaustive_simple_path_oracle(self):
        solve = reference_namespace("algorithms_shortest_route_count", definitions_only=True)["shortest_route_count"]
        rng = random.Random(9231)
        for graph_number in range(45):
            vertices = [f"v{i}" for i in range(rng.randint(1, 6))]
            graph = {v: [w for w in vertices if rng.random() < .34] for v in vertices}
            before = copy.deepcopy(graph)
            for start in vertices:
                for target in vertices:
                    with self.subTest(graph=graph_number, start=start, target=target):
                        self.assertEqual(solve(graph, start, target), exhaustive_shortest_paths(graph, start, target))
            self.assertEqual(graph, before)

    def test_recursive_route_count_against_binomial_composition_count(self):
        solve = reference_namespace("recursion_step_routes", definitions_only=True)["count_routes"]
        for distance in range(-4, 19):
            expected = 0
            for threes in range(max(0, distance // 3 + 1)):
                remainder = distance - 3 * threes
                if remainder >= 0 and remainder % 2 == 0:
                    twos = remainder // 2
                    expected += math.comb(twos + threes, threes)
            with self.subTest(distance=distance):
                self.assertEqual(solve(distance), expected)

    def test_recursive_palindrome_handles_valid_subranges_and_empty_interval(self):
        solve = reference_namespace("recursion_palindrome_interval", definitions_only=True)["is_mirror"]
        self.assertIs(solve("", 0, -1), True)
        for length in range(1, 6):
            for letters in itertools.product("ab", repeat=length):
                text = "".join(letters)
                for left in range(length):
                    for right in range(left - 1, length):
                        selected = text[left:right + 1]
                        self.assertEqual(solve(text, left, right), selected == selected[::-1])

    def test_merge_preserves_duplicate_objects_and_does_not_mutate_inputs(self):
        solve = reference_namespace("algorithms_linear_merge", definitions_only=True)["merge_sorted"]
        left_equal = int("10000")
        right_equal = int("10000")
        self.assertIsNot(left_equal, right_equal)
        result = solve([left_equal], [right_equal])
        self.assertIs(result[0], left_equal)
        self.assertIs(result[1], right_equal)
        rng = random.Random(27)
        for _ in range(35):
            left = sorted(rng.randint(-5, 5) for _ in range(rng.randint(0, 12)))
            right = sorted(rng.randint(-5, 5) for _ in range(rng.randint(0, 12)))
            before_left, before_right = left.copy(), right.copy()
            self.assertEqual(solve(left, right), sorted(left + right))
            self.assertEqual(left, before_left)
            self.assertEqual(right, before_right)

    def test_prefix_columns_handles_empty_rows_rectangles_and_independent_rows(self):
        solve = reference_namespace("matrices_prefix_columns", definitions_only=True)["column_prefix"]
        cases = [[], [[], [], []], [[7]], [[-2, 3], [2, -5], [4, 1]], [[1, 2, 3, 4]]]
        for matrix in cases:
            before = copy.deepcopy(matrix)
            expected = [[sum(row[column] for row in matrix[:i + 1]) for column in range(len(matrix[i]))]
                        for i in range(len(matrix))]
            actual = solve(matrix)
            with self.subTest(matrix=matrix):
                self.assertEqual(actual, expected)
                self.assertEqual(matrix, before)
                self.assertEqual(len({id(row) for row in actual}), len(actual))
                self.assertFalse({id(row) for row in actual} & {id(row) for row in matrix})

    def test_high_school_matrix_scan_handles_all_negative_and_ragged_nonempty_rows(self):
        for matrix in [[], [[-9, -4, -12]], [[5], [9, -2, 9, -2], [0, 0]]]:
            ns = reference_namespace("matrices_row_spread", {"matrix": matrix})
            self.assertEqual(ns["spreads"], [max(row) - min(row) for row in matrix])
            self.assertEqual(ns["matrix"], matrix)

    def test_iterator_is_not_reset_by_iter_and_stays_exhausted(self):
        cls = reference_namespace("iterators_bounded_steps", definitions_only=True)["StepIterator"]
        iterator = cls(-3, 5, 2)
        self.assertIs(iter(iterator), iterator)
        self.assertEqual(next(iterator), -3)
        self.assertIs(iter(iterator), iterator)
        self.assertEqual(list(iterator), [-1, 1, 3])
        for _ in range(3):
            with self.assertRaises(StopIteration):
                next(iterator)
        self.assertEqual(list(cls(9, 2, 1)), [])

    def test_property_and_capacity_objects_preserve_state_after_rejected_changes(self):
        stock_class = reference_namespace("advanced_oop_nonnegative_descriptor", definitions_only=True)["Stock"]
        with self.assertRaises(ValueError):
            stock_class(-1)
        first, second = stock_class(7), stock_class(2)
        with self.assertRaises(ValueError):
            first.quantity = -4
        self.assertEqual(first.quantity, 7)
        self.assertEqual(second.quantity, 2)
        first.quantity = 0
        self.assertEqual(first.quantity, 0)
        meter_class = reference_namespace("oop_capacity_meter", definitions_only=True)["CapacityMeter"]
        meter = meter_class(3)
        self.assertTrue(meter.reserve(3))
        for invalid_amount in [1, 0, -1]:
            self.assertFalse(meter.reserve(invalid_amount))
            self.assertEqual(meter.used, 3)
        self.assertFalse(meter_class(0).reserve(1))

    def test_service_project_matches_individual_customer_queue_oracle(self):
        rng = random.Random(842)
        for case in range(30):
            capacity = rng.randint(0, 10)
            arrivals = [rng.randint(0, 10) for _ in range(5)]
            service = [rng.randint(0, 10) for _ in range(5)]
            waiting, rejected, completed = deque(), 0, []
            for day in range(5):
                for customer in range(arrivals[day]):
                    if len(waiting) < capacity:
                        waiting.append((day, customer))
                    else:
                        rejected += 1
                served = 0
                for _ in range(service[day]):
                    if waiting:
                        waiting.popleft()
                        served += 1
                completed.append(served)
            ns = reference_namespace("projects_service_queue", {"capacity": capacity, "arrivals": arrivals, "service": service})
            with self.subTest(case=case):
                self.assertEqual(ns["completed"], completed)
                self.assertEqual(ns["rejected"], rejected)
                self.assertEqual(ns["waiting"], len(waiting))
                self.assertEqual(sum(arrivals), sum(completed) + rejected + len(waiting))


@unittest.skipUnless(importlib.util.find_spec("numpy") and importlib.util.find_spec("pandas"), "Optional NumPy/pandas packages not installed")
class DataFamilyContracts(unittest.TestCase):
    def test_left_join_preserves_repeated_orders_and_rejects_duplicate_lookup_keys(self):
        import pandas as pd
        orders = {"product": ["p2", "p2", "absent", "p1"], "units": [1, 2, 3, 4]}
        catalog = {"product": ["p1", "p2"], "category": ["office", "lab"]}
        ns = reference_namespace("pandas_merge_missing_category", {"orders": orders, "catalog": catalog})
        self.assertEqual(ns["joined"]["product"].tolist(), orders["product"])
        self.assertEqual(ns["joined"]["category"].tolist(), ["lab", "lab", "unknown", "office"])
        self.assertEqual(ns["joined"]["units"].tolist(), orders["units"])
        with self.assertRaises(pd.errors.MergeError):
            reference_namespace("pandas_merge_missing_category", {"orders": orders,
                "catalog": {"product": ["p2", "p2"], "category": ["lab", "office"]}})

    def test_masked_division_has_defined_zero_values_even_under_strict_numpy_errors(self):
        import numpy as np
        with np.errstate(all="raise"):
            ns = reference_namespace("numpy_ufunc_guarded_divide", {"counts": [4, -6, 0, 9], "seconds": [0, 3, 0, -3]})
        self.assertEqual(ns["rates"].tolist(), [0.0, -2.0, 0.0, -3.0])

    def test_generator_reproducibility_does_not_change_global_rng_state(self):
        import numpy as np
        before = np.random.get_state()
        ns = reference_namespace("numpy_random_repeatable_trials")
        after = np.random.get_state()
        self.assertEqual(before[0], after[0])
        self.assertTrue(np.array_equal(before[1], after[1]))
        self.assertEqual(before[2:], after[2:])
        self.assertTrue(np.array_equal(ns["samples"], ns["repeated"]))
        self.assertTrue(set(ns["samples"].tolist()) <= {0, 1})


class PedagogicalRegressionContracts(unittest.TestCase):
    def test_questions_do_not_share_mutable_rubric_rows(self):
        first = FAMILIES_BY_ID["output_badge"]["build"](random.Random(1), "trace")
        second = FAMILIES_BY_ID["output_ribbon"]["build"](random.Random(2), "trace")
        self.assertIsNot(first["rubric"], second["rubric"])
        for left, right in zip(first["rubric"], second["rubric"]):
            self.assertIsNot(left, right)

    def test_parallel_allocation_does_not_corrupt_future_factory_outputs(self):
        from examgen.engine import build_exam
        from examgen.schema import QUESTION_SCHEMA, schema_errors
        settings = {"profile": "school_start", "topics": ["output", "variables"], "kinds": ["trace"],
                    "question_count": 2, "variants": 2, "total_points": 101, "duration_minutes": 60,
                    "seed": "rubric-alias-regression", "avoid_history": False}
        exam = build_exam(settings)
        for variant in exam["variants"]:
            for q in variant["questions"]:
                self.assertEqual(sum(row["points"] for row in q["rubric"]), q["points"])
        fresh = FAMILIES_BY_ID["output_badge"]["build"](random.Random(5), "trace")
        self.assertEqual(schema_errors(fresh, QUESTION_SCHEMA), [])
        repeated = build_exam({**settings, "variants": 1})
        self.assertEqual(len(repeated["variants"]), 1)

    @unittest.skipUnless(importlib.util.find_spec("matplotlib"), "Optional Matplotlib package not installed")
    def test_comparison_plot_maps_equal_values_to_equal_visual_heights(self):
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        ns = reference_namespace("matplotlib_compare_panels")
        try:
            ns["fig"].canvas.draw()
            left, right = ns["axes"]
            for value in [0, 3, 8, 12]:
                self.assertAlmostEqual(left.transData.transform((0, value))[1],
                                       right.transData.transform((0, value))[1])
        finally:
            plt.close(ns["fig"])

    def test_trace_prompt_does_not_repeat_output_ribbon_answer(self):
        family = FAMILIES_BY_ID["output_ribbon"]
        q = family["build"](random.Random(17), "trace")
        first_line = q["expected_stdout"].splitlines()[0]
        self.assertNotIn(first_line, q["prompt"])

    def test_every_family_has_specific_alternative_guidance(self):
        fallback = "בדקו את מקרי הקצה בנפרד, ואז השוו לתוצאה עבור קלט רגיל."
        for family in FAMILIES:
            with self.subTest(family=family["id"]):
                q = family["build"](random.Random(17), family["kinds"][0])
                self.assertTrue(q["alternatives"])
                self.assertNotIn(fallback, q["alternatives"])


if __name__ == "__main__":
    unittest.main()
