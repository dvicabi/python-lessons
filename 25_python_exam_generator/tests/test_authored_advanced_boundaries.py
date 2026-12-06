"""Independent boundary oracles for reviewed, on-disk authored assessments.

These tests deliberately execute repository source, like the trusted catalog
suite. They are not an execution path for model responses or uploaded JSON.
"""
import itertools
import importlib.util
import json
from pathlib import Path
import unittest


SOURCE_ROOT = Path(__file__).resolve().parents[1] / "authored"


def reference(profile, suffix):
    document = json.loads((SOURCE_ROOT / f"{profile}.json").read_text(encoding="utf-8"))
    question = next(q for q in document["variants"][0]["questions"]
                    if q["family_id"].endswith("_" + suffix))
    namespace = {}
    exec(compile(question["solution_code"], f"authored/{profile}/{suffix}", "exec"), namespace)
    return namespace


class AuthoredAdvancedBoundaries(unittest.TestCase):
    def test_field_parser_round_trip_all_short_special_fields(self):
        parse = reference("university_core", "escaped_fields")["split_fields"]
        fields = [""]
        for length in (1, 2):
            fields.extend("".join(parts) for parts in itertools.product("a|\\", repeat=length))
        for left, right in itertools.product(fields, repeat=2):
            encoded = "|".join(value.replace("\\", "\\\\").replace("|", "\\|")
                               for value in [left, right])
            self.assertEqual(parse(encoded), [left, right], encoded)

    def test_failed_notebook_edit_preserves_existing_undo(self):
        notebook = reference("university_core", "notebook_undo")["Notebook"](["first"])
        notebook.append("second")
        with self.assertRaises(IndexError):
            notebook.replace(2, "outside")
        self.assertTrue(notebook.undo())
        self.assertEqual(notebook.pages(), ["first"])
        self.assertFalse(notebook.undo())

    def test_context_override_restores_identity_not_deep_contents(self):
        manager = reference("university_advanced", "temporary_override")["TemporaryOverride"]
        original = [1]
        mapping = {"selected": original, "other": 9, "none": None}
        with self.assertRaisesRegex(RuntimeError, "body"):
            with manager(mapping, {"selected": [2], "new": 3, "none": 4}):
                original.append(5)
                del mapping["other"]
                raise RuntimeError("body")
        self.assertIs(mapping["selected"], original)
        self.assertEqual(mapping["selected"], [1, 5])
        self.assertNotIn("new", mapping)
        self.assertNotIn("other", mapping)
        self.assertIsNone(mapping["none"])

    def test_dependency_order_against_all_permutations_on_three_nodes(self):
        order_for = reference("university_advanced", "dependency_order")["build_order"]
        nodes = ["A", "B", "C"]
        possible_edges = [(node, prerequisite) for node in nodes for prerequisite in nodes
                          if node != prerequisite]
        for flags in itertools.product([False, True], repeat=len(possible_edges)):
            graph = {node: [] for node in nodes}
            edges = [edge for edge, selected in zip(possible_edges, flags) if selected]
            for node, prerequisite in edges:
                graph[node].append(prerequisite)
            possible_orders = []
            for order in itertools.permutations(nodes):
                if all(order.index(prerequisite) < order.index(node)
                       for node, prerequisite in edges):
                    possible_orders.append(order)
            if possible_orders:
                actual = order_for(graph, nodes)
                self.assertIn(tuple(actual), possible_orders, graph)
            else:
                with self.assertRaisesRegex(ValueError, "^cycle:"):
                    order_for(graph, nodes)

    @unittest.skipUnless(importlib.util.find_spec("pandas"), "optional pandas dependency")
    def test_candidate_cutoff_means_places_not_distinct_scores(self):
        namespace = reference("data_analysis", "rank_with_cutoff_ties")
        pd = namespace["pd"]
        top_candidates = namespace["top_candidates"]
        for scores in itertools.product([1.0, 2.0, 3.0], repeat=3):
            frame = pd.DataFrame({"region": ["R"] * 6,
                                  "candidate": ["A", "A", "B", "B", "C", "C"],
                                  "score": [score for score in scores for _ in range(2)]})
            cutoff = sorted(scores, reverse=True)[1]
            expected = sorted([name for name, score in zip("ABC", scores) if score >= cutoff],
                              key=lambda name: (-scores["ABC".index(name)], name))
            self.assertEqual(top_candidates(frame, 2)["candidate"].tolist(), expected)


if __name__ == "__main__":
    unittest.main()
