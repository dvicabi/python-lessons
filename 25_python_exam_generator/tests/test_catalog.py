"""Whole-catalog regression: coverage, contracts and executable reference cases.

Scientific execution is explicitly skipped when the corresponding optional
dependency is absent; CI installs requirements-data.txt so all families execute.
These tests only run freshly authored, trusted on-disk factory programs.
"""

import builtins
import copy
import random
import unittest
from unittest.mock import patch

from examgen.catalog import FAMILIES
from examgen.curriculum import KINDS, load_curriculum
from examgen.validation import validate_question, verify_trusted_question


SEEDS = (1, 19, 72)


class CatalogContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.curriculum = load_curriculum()
        topics = [topic["id"] for topic in cls.curriculum["topics"]]
        cls.config = {
            "learned_topics": topics,
            "topics": topics,
            "kinds": [kind["id"] for kind in KINDS],
            "difficulty_min": 1,
            "difficulty_max": 5,
            "blocked_constructs": [],
            "max_loop_depth": 3,
        }

    def test_every_curriculum_topic_and_question_kind_has_a_family(self):
        self.assertEqual(
            {family["topic"] for family in FAMILIES},
            {topic["id"] for topic in self.curriculum["topics"]},
        )
        self.assertEqual(
            {kind for family in FAMILIES for kind in family["kinds"]},
            {kind["id"] for kind in KINDS},
        )
        ids = [family["id"] for family in FAMILIES]
        self.assertEqual(len(ids), len(set(ids)), "Family IDs must be unique")
        self.assertTrue(any(family["difficulty"] == 5 for family in FAMILIES))

    def test_every_supported_kind_has_valid_schema_and_declared_syntax(self):
        for family in FAMILIES:
            for kind in family["kinds"]:
                for seed in SEEDS:
                    with self.subTest(family=family["id"], kind=kind, seed=seed):
                        question = family["build"](random.Random(seed), kind)
                        errors, warnings = validate_question(question, self.config, self.curriculum)
                        self.assertEqual(errors, [])
                        self.assertEqual(warnings, [], "Factory syntax must declare its concepts")
                        question["solution_code"].encode("ascii")
                        question["starter_code"].encode("ascii")
                        self.assertEqual(question["family_id"], family["id"])
                        self.assertEqual(question["kind"], kind)
                        self.assertEqual(question["difficulty"], family["difficulty"])

    def test_factories_are_reproducible_without_reading_question_files(self):
        # The curriculum is already loaded. A factory must construct its question
        # from its seed and source, without silently reading a historical exam.
        with patch.object(builtins, "open", side_effect=AssertionError("Factory attempted file access")):
            for family in FAMILIES:
                with self.subTest(family=family["id"]):
                    kind = family["kinds"][0]
                    first = family["build"](random.Random(19), kind)
                    second = family["build"](random.Random(19), kind)
                    self.assertEqual(first, second)

    def test_trace_does_not_include_the_answer_from_the_writing_contract(self):
        for family in FAMILIES:
            if "trace" not in family["kinds"]:
                continue
            with self.subTest(family=family["id"]):
                question = family["build"](random.Random(1), "trace")
                self.assertEqual(question["starter_code"], question["solution_code"])
                self.assertEqual(question["answer"], question["expected_stdout"])
                self.assertNotIn("כתבו תוכנית", question["prompt"])
                if family["id"] in {"output_badge", "output_ribbon"}:
                    self.assertNotIn(question["answer"].splitlines()[0], question["prompt"])

    def test_alternatives_are_methods_not_generic_verification_tips(self):
        for family in FAMILIES:
            with self.subTest(family=family["id"]):
                question = family["build"](random.Random(1), family["kinds"][0])
                self.assertTrue(question["alternatives"])
                self.assertNotIn(
                    "בדקו את מקרי הקצה בנפרד, ואז השוו לתוצאה עבור קלט רגיל.",
                    question["alternatives"],
                )

    def test_question_edits_cannot_mutate_defaults_or_later_questions(self):
        for family in FAMILIES:
            for kind in family["kinds"]:
                with self.subTest(family=family["id"], kind=kind):
                    baseline = copy.deepcopy(family["build"](random.Random(19), kind))
                    edited = family["build"](random.Random(19), kind)
                    edited["rubric"][0]["points"] = 999
                    edited["rubric"][0]["criterion"] = "changed"
                    edited["alternatives"].append("changed")
                    edited["hints"][0] = "changed"
                    edited["concepts"].append("unknown_topic")
                    fresh = family["build"](random.Random(19), kind)
                    self.assertEqual(fresh, baseline)
                    errors, warnings = validate_question(fresh, self.config, self.curriculum)
                    self.assertEqual(errors, [])
                    self.assertEqual(warnings, [])


class CatalogExecutionTests(unittest.TestCase):
    """One visible unittest per family; each checks three deterministic variants."""


def _reference_test(family):
    def test(self):
        kind = "trace" if "trace" in family["kinds"] else family["kinds"][0]
        for seed in SEEDS:
            with self.subTest(seed=seed, kind=kind):
                question = family["build"](random.Random(seed), kind)
                result = verify_trusted_question(question)
                if result["status"] == "dependency_missing":
                    self.skipTest("Optional scientific dependency missing: " + "; ".join(result["warnings"]))
                self.assertEqual(result["status"], "passed", result["warnings"])
                self.assertIn("stdout", result["checks"])
                if question["tests"]:
                    self.assertIn("reference_tests", result["checks"])
    test.__doc__ = "Execute solution, edge assertions and exact stdout for " + family["id"]
    return test


for _family in FAMILIES:
    setattr(CatalogExecutionTests, "test_reference_" + _family["id"], _reference_test(_family))


if __name__ == "__main__":
    unittest.main()
