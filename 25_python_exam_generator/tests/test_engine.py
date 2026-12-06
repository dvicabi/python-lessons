import copy
import unittest
from unittest.mock import patch

from examgen.config import GenerationError
from examgen.engine import allocate_points, build_exam


def small_config(**overrides):
    return {"profile": "school_start", "topics": ["variables"], "kinds": ["trace"],
            "question_count": 1, "duration_minutes": 30, "seed": "contract-test",
            "avoid_history": False, **overrides}


class EngineTests(unittest.TestCase):
    def test_every_profile_default_is_feasible_without_relaxing_targets(self):
        from examgen.curriculum import load_curriculum
        for profile in load_curriculum()["profiles"]:
            with self.subTest(profile=profile["id"]):
                # Execution is exhaustively checked by catalog tests; here verify
                # default selection/coverage/duration contracts without re-running it.
                with patch("examgen.engine.verify_trusted_question", return_value={"status": "passed", "checks": [], "warnings": []}):
                    exam = build_exam({"profile": profile["id"], "seed": "preset-contract", "avoid_history": False})
                qs = exam["variants"][0]["questions"]
                self.assertTrue(set(profile["default_targets"]) <= {q["topic"] for q in qs})
                self.assertLessEqual(sum(q["estimated_minutes"] for q in qs), exam["config"]["duration_minutes"])

    def test_same_seed_replays_same_questions(self):
        first = build_exam(small_config())
        second = build_exam(small_config())
        self.assertEqual(first["variants"], second["variants"])
        self.assertNotEqual(first["id"], second["id"])

    def test_parallel_variants_have_matched_blueprint_and_distinct_instances(self):
        exam = build_exam(small_config(variants=2))
        a, b = [v["questions"][0] for v in exam["variants"]]
        for field in ["family_id", "topic", "kind", "difficulty", "points"]:
            self.assertEqual(a[field], b[field])
        self.assertNotEqual(a["fingerprint"], b["fingerprint"])
        self.assertEqual(a["validation"]["status"], "passed")

    def test_input_traces_distinguish_different_sample_inputs(self):
        exam = build_exam(small_config(topics=["input"], kinds=["trace"], variants=2))
        a, b = [v["questions"][0] for v in exam["variants"]]
        self.assertEqual(a["starter_code"], b["starter_code"])
        self.assertNotEqual(a["sample_input"], b["sample_input"])
        self.assertNotEqual(a["fingerprint"], b["fingerprint"])

    def test_same_trace_instructions_can_test_different_algorithms(self):
        from examgen.validation import too_similar
        a = {"prompt": "כתבו את הפלט המדויק", "starter_code": "print(2 + 3)"}
        b = {"prompt": "כתבו את הפלט המדויק", "starter_code": "print(2 * 3)"}
        self.assertFalse(too_similar(a, b))
        self.assertTrue(too_similar(a, {**a, "starter_code": "print(8 + 9)"}))

    def test_points_never_lose_remainder(self):
        for total in [1, 7, 99, 100, 101, 1000]:
            for weights in [[1, 1, 1], [7, 13, 29], [1]]:
                points = allocate_points(weights, total)
                self.assertEqual(sum(points), total)
                self.assertTrue(all(p >= 0 for p in points))

    def test_no_silent_relaxation_when_capacity_is_too_small(self):
        with self.assertRaises(GenerationError):
            build_exam(small_config(question_count=20))

    def test_target_coverage_and_exact_rubric_total(self):
        exam = build_exam({"profile": "school_start", "topics": ["output", "variables", "arithmetic", "input"],
                           "question_count": 4, "kinds": ["write", "trace"], "seed": "coverage",
                           "duration_minutes": 60, "total_points": 97, "avoid_history": False})
        qs = exam["variants"][0]["questions"]
        self.assertEqual({q["topic"] for q in qs}, {"output", "variables", "arithmetic", "input"})
        self.assertEqual(sum(q["points"] for q in qs), 97)
        for q in qs:
            self.assertEqual(sum(r["points"] for r in q["rubric"]), q["points"])

    def test_history_excludes_semantic_families(self):
        first = build_exam(small_config(avoid_history=True))
        old = first["variants"][0]["questions"]
        second = build_exam(small_config(avoid_history=True), old)
        self.assertNotEqual(old[0]["family_id"], second["variants"][0]["questions"][0]["family_id"])

    def test_model_code_is_never_executed(self):
        source = build_exam(small_config())["variants"][0]["questions"][0]
        from examgen.schema import QUESTION_SCHEMA
        q = {k: copy.deepcopy(source[k]) for k in QUESTION_SCHEMA["properties"]}
        for row in q["rubric"]:
            row.pop("points", None)
        config = small_config(provider="openai", difficulty_min=q["difficulty"], difficulty_max=q["difficulty"])
        with patch("examgen.engine.generate_model_questions", return_value=[q]), patch("examgen.engine.verify_trusted_question") as execute:
            exam = build_exam(config)
        execute.assert_not_called()
        self.assertEqual(exam["variants"][0]["questions"][0]["validation"]["status"], "static_only")

    def test_over_budget_fails(self):
        with self.assertRaises(GenerationError):
            build_exam(small_config(duration_minutes=5))


if __name__ == "__main__":
    unittest.main()
