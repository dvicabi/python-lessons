"""Publication contracts: persistence, immutability, coverage and execution boundaries."""
import copy
import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from examgen.config import GenerationError
from examgen.engine import build_exam
from examgen.repository import (compile_authored, generate_repository,
                                normalize_request, process_requests)


def authored_document():
    q = {"family_id": "test_authored_line", "topic": "output", "concepts": ["output"],
         "kind": "trace", "difficulty": 1, "title": "שורה מדויקת", "prompt": "בנו טבלת מעקב וכתבו פלט.",
         "starter_code": "print(8)\n", "sample_input": "", "solution_code": "print(8)\n",
         "answer": "8\n", "expected_stdout": "8\n", "check_stdout": True,
         "explanation": "הפקודה מדפיסה מספר בשורה אחת.",
         "hints": ["קראו את הפקודה.", "בדקו מהו הארגומנט.", "בדקו את סיום השורה."],
         "mistakes": ["לא מוסיפים מרכאות למספר."], "alternatives": ["תארו את הפלט במילים."],
         "rubric": [{"criterion": "פלט", "weight": 70}, {"criterion": "מעקב", "weight": 30}],
         "tests": [], "estimated_minutes": 5, "choices": [], "correct_choice": -1}
    config = {"profile": "school_start", "provider": "import", "topics": ["output"],
              "kinds": ["trace"], "question_count": 1, "variants": 1, "seed": "fixture",
              "duration_minutes": 10, "total_points": 17, "avoid_history": False}
    return {"config": config, "variants": [{"label": "A", "questions": [q]}]}


PASSED = {"status": "passed", "checks": ["schema", "curriculum", "syntax", "stdout"], "warnings": []}


class AuthoredContracts(unittest.TestCase):
    def test_default_compilation_never_executes_and_does_not_claim_execution(self):
        source = authored_document()
        original = copy.deepcopy(source)
        with patch("examgen.repository.verify_trusted_question") as execute:
            exam, report = compile_authored(source)
        execute.assert_not_called()
        self.assertEqual(source, original)
        self.assertEqual(exam["variants"][0]["questions"][0]["validation"]["status"], "static_only")
        self.assertEqual(sum(r["points"] for r in exam["variants"][0]["questions"][0]["rubric"]), 17)
        self.assertEqual(report["source_hash"], exam["provenance"]["source_sha256"])

    def test_explicit_verification_and_cached_hash_bound_report(self):
        source = authored_document()
        exam, report = compile_authored(source, verify=True)
        self.assertEqual(report["questions"]["A01"]["status"], "passed")
        with patch("examgen.repository.verify_trusted_question") as execute:
            cached, _ = compile_authored(source, report)
        execute.assert_not_called()
        self.assertEqual(exam, cached)
        changed = copy.deepcopy(source)
        changed["variants"][0]["questions"][0]["explanation"] += " בדיקה נוספת."
        changed_exam, _ = compile_authored(changed, report)
        self.assertEqual(changed_exam["variants"][0]["questions"][0]["validation"]["status"], "static_only")

    def test_failed_or_missing_dependency_never_publishes_passed_status(self):
        for status in ("failed", "dependency_missing"):
            with self.subTest(status=status), patch("examgen.repository.verify_trusted_question", return_value={"status": status, "checks": [], "warnings": ["failure"]}):
                with self.assertRaises(GenerationError):
                    compile_authored(authored_document(), verify=True)

    def test_every_target_requires_a_question(self):
        doc = authored_document()
        doc["config"].update(topics=["output", "variables"], question_count=2)
        other = copy.deepcopy(doc["variants"][0]["questions"][0])
        other.update(starter_code="print(9)\n", solution_code="print(9)\n", answer="9\n", expected_stdout="9\n")
        doc["variants"][0]["questions"].append(other)
        with self.assertRaisesRegex(GenerationError, "נושאי היעד"):
            compile_authored(doc)

    def test_malformed_and_forged_source_fields_fail_before_execution(self):
        bad_sources = [None, [], {}, {**authored_document(), "validation": "passed"}]
        forged = authored_document()
        forged["variants"][0]["questions"][0]["validation"] = PASSED
        bad_sources.append(forged)
        with patch("examgen.repository.verify_trusted_question") as execute:
            for doc in bad_sources:
                with self.subTest(type=type(doc).__name__), self.assertRaises(GenerationError):
                    compile_authored(doc, verify=True)
        execute.assert_not_called()


class RepositoryContracts(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.output = Path(self.tmp.name) / "generated"
        self.request = {"id": "test-batch", "profile": "school_start", "seed": "repository-contract"}
        self.runner = patch("examgen.engine.verify_trusted_question", return_value=PASSED)
        self.runner.start()
        self.addCleanup(self.runner.stop)

    def test_traversal_unknown_fields_and_wrong_types_are_rejected(self):
        changes = [{"id": "../escape"}, {"id": "/tmp/test"}, {"id": "UPPER"}, {"id": ""},
                   {"profile": "unknown"}, {"count": True}, {"minutes": "30"}, {"variants": 3},
                   {"difficulty_min": 4, "difficulty_max": 2}, {"topics": "output"},
                   {"profile": "all", "topics": ["output"]}, {"provider": "import"}, {"typo": True}]
        for change in changes:
            with self.subTest(change=change), self.assertRaises(GenerationError):
                normalize_request({**self.request, **change})

    def test_all_profiles_create_readable_files_and_durable_history(self):
        result = generate_repository({**self.request, "profile": "all"}, output=self.output)
        self.assertEqual(result["profiles"], 11)
        manifest = json.loads((self.output / "test-batch/manifest.json").read_text())
        self.assertEqual(len(manifest["profiles"]), 11)
        self.assertIn("test-batch/README.md", (self.output / "README.md").read_text())
        for profile in manifest["profiles"]:
            folder = self.output / "test-batch" / profile["id"]
            for name in ["student_A.md", "teacher_A.md", "practice_A.md", "exam.json", "quality.md"]:
                self.assertTrue((folder / name).is_file(), name)
            student = (folder / "student_A.md").read_text()
            self.assertNotIn("### פתרון והסבר", student)
            self.assertNotIn("### רמזים מדורגים", student)
            exam = json.loads((folder / "exam.json").read_text())
            self.assertEqual(exam["provenance"]["request_id"], "test-batch")

    def test_repeated_request_is_idempotent_without_new_provider_calls(self):
        generate_repository(self.request, output=self.output)
        before = {str(p): p.read_bytes() for p in self.output.rglob("*") if p.is_file()}
        with patch("examgen.repository.build_exam") as generate:
            result = generate_repository(self.request, output=self.output)
        generate.assert_not_called()
        self.assertTrue(result["already_exists"])
        self.assertEqual(result["files"], 0)
        self.assertEqual(before, {str(p): p.read_bytes() for p in self.output.rglob("*") if p.is_file()})

    def test_changed_request_or_modified_output_is_not_overwritten(self):
        generate_repository(self.request, output=self.output)
        with self.assertRaises(GenerationError):
            generate_repository({**self.request, "seed": "changed"}, output=self.output)
        student = self.output / "test-batch/school_start/student_A.md"
        student.write_text("user edit", encoding="utf-8")
        with self.assertRaises(GenerationError):
            generate_repository(self.request, output=self.output)
        self.assertEqual(student.read_text(), "user edit")

    def test_mid_batch_failure_writes_no_partial_assessments(self):
        count = 0

        def fail_second(config, prior):
            nonlocal count
            count += 1
            if count == 2:
                raise GenerationError("simulated provider failure")
            return build_exam(config, prior)

        with patch("examgen.repository.build_exam", side_effect=fail_second), self.assertRaises(GenerationError):
            generate_repository({**self.request, "profile": "all"}, output=self.output)
        self.assertFalse(self.output.exists())

    def test_index_write_failure_rolls_back_new_batch(self):
        with patch("examgen.repository.os.replace", side_effect=OSError("read-only index")), self.assertRaises(OSError):
            generate_repository(self.request, output=self.output)
        self.assertFalse((self.output / "test-batch").exists())

    def test_duplicate_questions_against_git_history_fail(self):
        generate_repository(self.request, output=self.output)
        with self.assertRaisesRegex(GenerationError, "נוסח זהה"):
            generate_repository({**self.request, "id": "same-seed"}, output=self.output)
        self.assertFalse((self.output / "same-seed").exists())

    def test_api_mode_without_secret_fails_without_silent_local_fallback(self):
        with patch.dict(os.environ, {}, clear=True), patch("examgen.repository.build_exam") as build:
            with self.assertRaisesRegex(GenerationError, "OPENAI_API_KEY"):
                generate_repository({**self.request, "provider": "openai"}, output=self.output)
        build.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_model_mode_does_not_enter_authored_execution_path(self):
        from examgen.schema import QUESTION_SCHEMA
        source = build_exam({"profile": "school_start", "topics": ["output"], "kinds": ["trace"],
                             "question_count": 1, "difficulty_min": 1, "difficulty_max": 1, "seed": "provider-fixture"})
        q = {k: copy.deepcopy(source["variants"][0]["questions"][0][k]) for k in QUESTION_SCHEMA["properties"]}
        for row in q["rubric"]:
            row.pop("points", None)
        request = {**self.request, "provider": "openai", "topics": ["output"], "count": 1,
                   "difficulty_min": 1, "difficulty_max": 1}
        # The generated blueprint chooses a kind; give a genuine valid matching fixture.
        from examgen.engine import _blueprint
        from examgen.config import normalize_config
        import random
        cfg = normalize_config({"profile": "school_start", "topics": ["output"], "question_count": 1,
                                "seed": "repository-contract:school_start", "difficulty_min": 1, "difficulty_max": 1})
        q["kind"] = _blueprint(cfg, random.Random(cfg["seed"]))[0]["kind"]
        if q["kind"] == "mcq":
            q.update(choices=["first", "second", "third"], correct_choice=0)
        with patch.dict(os.environ, {"OPENAI_API_KEY": "test-only"}), \
             patch("examgen.engine.generate_model_questions", return_value=[q]), \
             patch("examgen.engine.verify_trusted_question") as execute, \
             patch("examgen.repository.verify_trusted_question") as authored_execute:
            generate_repository(request, output=self.output)
        execute.assert_not_called()
        authored_execute.assert_not_called()
        saved = json.loads((self.output / "test-batch/school_start/exam.json").read_text())
        self.assertEqual(saved["variants"][0]["questions"][0]["validation"]["status"], "static_only")

    def test_requests_are_path_bound_and_skipped_after_publication(self):
        requests = Path(self.tmp.name) / "requests"
        requests.mkdir()
        request_path = requests / "test-batch.json"
        request_path.write_text(json.dumps(self.request), encoding="utf-8")
        self.assertGreater(process_requests(request_dir=requests, output=self.output)["files"], 0)
        self.assertEqual(process_requests(request_dir=requests, output=self.output)["files"], 0)
        request_path.rename(requests / "wrong-name.json")
        with self.assertRaises(GenerationError):
            process_requests(request_dir=requests, output=self.output)

    def test_later_invalid_request_is_rejected_before_any_generation(self):
        requests = Path(self.tmp.name) / "requests"
        requests.mkdir()
        for identifier, topics in [("a-valid", []), ("z-invalid", ["not-a-topic"])]:
            (requests / f"{identifier}.json").write_text(json.dumps({**self.request, "id": identifier, "topics": topics}), encoding="utf-8")
        with patch("examgen.repository.build_exam") as generate, self.assertRaises(GenerationError):
            process_requests(request_dir=requests, output=self.output)
        generate.assert_not_called()
        self.assertFalse(self.output.exists())

    def test_corrupt_manifest_cannot_claim_empty_or_outside_files(self):
        generate_repository(self.request, output=self.output)
        path = self.output / "test-batch/manifest.json"
        original = json.loads(path.read_text())
        for checksums in [{}, {"../../outside": "a" * 64}, {"README.md": "invalid"}]:
            path.write_text(json.dumps({**original, "files_sha256": checksums}), encoding="utf-8")
            with self.subTest(checksums=checksums), self.assertRaises(GenerationError):
                generate_repository(self.request, output=self.output)


if __name__ == "__main__":
    unittest.main()
