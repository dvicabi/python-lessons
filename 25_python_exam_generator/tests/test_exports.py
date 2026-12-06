import io
import json
import unittest
import zipfile

from examgen.engine import build_exam
from examgen.export import export_bytes, export_html, public_exam


class ExportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.exam = build_exam({"profile": "school_start", "topics": ["variables"], "kinds": ["trace"],
                              "question_count": 1, "duration_minutes": 30, "seed": "redaction", "avoid_history": False})
        q = cls.exam["variants"][0]["questions"][0]
        for field in ["answer", "explanation", "solution_code"]:
            q[field] = "TEACHER_SECRET_" + field
        for field in ["hints", "alternatives", "mistakes"]:
            q[field] = ["TEACHER_SECRET_" + field]
        q["tests"] = [{"name": "TEACHER_SECRET_test", "code": "assert 42 == 42"}]
        q["rubric"] = [{"criterion": "TEACHER_SECRET_rubric", "weight": 100, "points": 100}]
        cls.exam["config"]["context"] = "TEACHER_SECRET_context"
        cls.exam["warnings"] = ["TEACHER_SECRET_warning"]

    def test_student_exports_have_no_teacher_payload(self):
        for fmt in ["html", "md", "json"]:
            with self.subTest(fmt=fmt):
                data, _ = export_bytes(self.exam, fmt, "student")
                self.assertNotIn(b"TEACHER_SECRET", data)
        obj = public_exam(self.exam)
        self.assertNotIn("solution_code", obj["questions"][0])
        self.assertNotIn("correct_choice", obj["questions"][0])
        self.assertNotIn("config", obj)

    def test_student_zip_only_contains_student_exports(self):
        data, _ = export_bytes(self.exam, "zip", "student")
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            self.assertEqual(set(z.namelist()), {"student_A.html", "student_A.md", "student_A.json"})
            for name in z.namelist():
                self.assertNotIn(b"TEACHER_SECRET", z.read(name))

    def test_teacher_exports_include_explanations_and_tests(self):
        for fmt in ["html", "md", "json"]:
            self.assertIn(b"TEACHER_SECRET", export_bytes(self.exam, fmt, "teacher")[0])

    def test_question_html_is_escaped(self):
        import copy
        exam = copy.deepcopy(self.exam)
        exam["variants"][0]["questions"][0]["prompt"] = '<script>alert("no")</script><img src=x onerror=alert(1)>'
        rendered = export_html(exam)
        self.assertNotIn("<script>", rendered)
        self.assertNotIn("<img src=x", rendered)
        self.assertIn("&lt;script&gt;", rendered)

    def test_invalid_audience_or_variant_fails_closed(self):
        from examgen.config import GenerationError
        for fmt, audience, variant in [("json", "admin", "A"), ("json", "student", "C"), ("../data", "student", "A")]:
            with self.assertRaises(GenerationError):
                export_bytes(self.exam, fmt, audience, variant)


if __name__ == "__main__":
    unittest.main()
