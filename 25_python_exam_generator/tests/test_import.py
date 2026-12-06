"""Import untrusted authoring JSON without executing it or relaxing its brief."""
import copy
import unittest
from unittest.mock import patch

from examgen.config import GenerationError
from examgen.engine import build_exam, prepare_authoring_request


def import_config(**changes):
    return {"profile": "school_start", "provider": "import", "topics": ["output"],
            "kinds": ["trace"], "question_count": 1, "difficulty_min": 1,
            "difficulty_max": 1, "duration_minutes": 30, "seed": "independent-import-qa",
            "avoid_history": False, **changes}


def raw_question():
    return {"family_id": "external_output_contract", "topic": "output", "concepts": ["output"],
            "kind": "trace", "difficulty": 1, "title": "שורה אחת", "prompt": "כתבו את הפלט המדויק.",
            "starter_code": "print(8)\n", "sample_input": "", "solution_code": "print(8)\n",
            "answer": "8\n", "expected_stdout": "8\n", "check_stdout": True,
            "explanation": "הערך מודפס בשורה יחידה.",
            "hints": ["קראו את הפקודה.", "בדקו איזה ערך נמסר.", "בדקו את סיום השורה."],
            "mistakes": ["אין להוסיף מלל לפלט."], "alternatives": ["תארו את הפלט במילים לפני הכתיבה."],
            "rubric": [{"criterion": "פלט מדויק", "weight": 100}], "tests": [],
            "estimated_minutes": 3, "choices": [], "correct_choice": -1}


class ImportContracts(unittest.TestCase):
    def test_authoring_request_is_complete_replayable_and_offline(self):
        with patch("urllib.request.urlopen") as request:
            brief = prepare_authoring_request(import_config(seed=""))
        request.assert_not_called()
        config = brief["request"]["config"]
        self.assertTrue(config["seed"])
        replay = prepare_authoring_request(config)
        self.assertEqual(brief["request"]["blueprint"], replay["request"]["blueprint"])
        self.assertIn("response_schema", brief["request"])
        self.assertIn("learned_topics", brief["request"])
        self.assertIn(config["seed"], brief["text"])

    def test_authoring_request_rejects_non_object_configs_cleanly(self):
        for raw in [None, [], "settings", 1, True]:
            with self.subTest(raw=raw):
                with self.assertRaises(GenerationError):
                    prepare_authoring_request(raw)

    def test_difficulty_spread_includes_both_endpoints(self):
        brief = prepare_authoring_request(import_config(question_count=4, difficulty_min=1, difficulty_max=5))
        values = [slot["difficulty"] for slot in brief["request"]["blueprint"]]
        self.assertEqual(min(values), 1)
        self.assertEqual(max(values), 5)
        self.assertEqual(len(values), 4)

    def test_valid_import_never_calls_provider_or_runs_python(self):
        supplied = [{"label": "A", "questions": [raw_question()]}]
        original = copy.deepcopy(supplied)
        with patch("examgen.engine.verify_trusted_question") as execute, patch("examgen.engine.generate_model_questions") as provider:
            exam = build_exam(import_config(), supplied_variants=supplied)
        execute.assert_not_called()
        provider.assert_not_called()
        self.assertEqual(supplied, original)
        self.assertEqual(exam["variants"][0]["questions"][0]["validation"]["status"], "static_only")
        self.assertEqual(exam["quality"]["originality"], "imported_draft")
        self.assertEqual(exam["quality"]["review_status"], "draft")

    def test_import_cannot_claim_local_execution_by_using_a_catalog_family_id(self):
        q = raw_question()
        q["family_id"] = "output_badge"
        with patch("examgen.engine.verify_trusted_question") as execute:
            exam = build_exam(import_config(), supplied_variants=[{"label": "A", "questions": [q]}])
        execute.assert_not_called()
        self.assertEqual(exam["variants"][0]["questions"][0]["validation"]["status"], "static_only")

    def test_supplied_questions_cannot_bypass_local_or_api_generation(self):
        for provider in ["local", "openai"]:
            with self.subTest(provider=provider), patch("examgen.engine.verify_trusted_question") as execute, patch("examgen.engine.generate_model_questions") as api:
                with self.assertRaises(GenerationError):
                    build_exam(import_config(provider=provider), supplied_variants=[{"label": "A", "questions": [raw_question()]}])
                execute.assert_not_called()
                api.assert_not_called()

    def test_malformed_envelopes_fail_closed(self):
        bad = [None, {}, [], [None], [{"label": "B", "questions": [raw_question()]}],
               [{"label": "A", "questions": None}], [{"label": "A", "questions": []}],
               [{"label": "A", "questions": [raw_question()], "validation": "passed"}],
               [{"label": "A", "questions": [raw_question()]}, {"label": "B", "questions": [raw_question()]}]]
        for supplied in bad:
            with self.subTest(supplied_type=type(supplied).__name__):
                with self.assertRaises(GenerationError):
                    build_exam(import_config(), supplied_variants=supplied)

    def test_malformed_question_values_raise_domain_error_not_runtime_error(self):
        for question in [None, [], "question", 5, True, {}, {"difficulty": True}]:
            with self.subTest(question=question):
                with self.assertRaises(GenerationError):
                    build_exam(import_config(), supplied_variants=[{"label": "A", "questions": [question]}])

    def test_mismatched_topic_kind_or_difficulty_cannot_rewrite_blueprint(self):
        for field, value in [("topic", "variables"), ("kind", "write"), ("difficulty", 2), ("difficulty", True)]:
            q = raw_question()
            q[field] = value
            with self.subTest(field=field, value=value):
                with self.assertRaises(GenerationError):
                    build_exam(import_config(), supplied_variants=[{"label": "A", "questions": [q]}])

    def test_forged_validation_or_solution_fields_are_rejected(self):
        for field, value in [("validation", {"status": "passed"}), ("points", 100), ("check_stdout", 1)]:
            q = raw_question()
            q[field] = value
            with self.subTest(field=field):
                with self.assertRaises(GenerationError):
                    build_exam(import_config(), supplied_variants=[{"label": "A", "questions": [q]}])

    def test_undeclared_forbidden_code_is_rejected_without_execution(self):
        q = raw_question()
        q["starter_code"] = q["solution_code"] = "import os\nos.system('echo rejected')\n"
        with patch("examgen.engine.verify_trusted_question") as execute:
            with self.assertRaises(GenerationError):
                build_exam(import_config(), supplied_variants=[{"label": "A", "questions": [q]}])
        execute.assert_not_called()

    def test_history_similarity_and_cross_variant_duplication_are_enforced(self):
        q = raw_question()
        with self.assertRaises(GenerationError):
            build_exam(import_config(avoid_history=True), [copy.deepcopy(q)],
                       supplied_variants=[{"label": "A", "questions": [q]}])
        with self.assertRaises(GenerationError):
            build_exam(import_config(variants=2), supplied_variants=[
                {"label": "A", "questions": [q]}, {"label": "B", "questions": [copy.deepcopy(q)]}])


if __name__ == "__main__":
    unittest.main()
