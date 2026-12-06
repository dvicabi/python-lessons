"""Contract tests for teaching boundaries and reference-answer integrity."""
import unittest

from examgen.config import GenerationError, normalize_config
from examgen.curriculum import load_curriculum, topic_closure
from examgen.schema import QUESTION_SCHEMA, schema_errors
from examgen.validation import inspect_code, validate_question, verify_trusted_question


def example_question(code="print(8)\n", kind="trace"):
    return {
        "family_id": "qa_output", "topic": "output", "concepts": ["output"],
        "kind": kind, "difficulty": 1, "title": "פלט יחיד", "prompt": "כתבו את הפלט המדויק.",
        "starter_code": code if kind == "trace" else "", "sample_input": "",
        "solution_code": code, "answer": "8\n", "expected_stdout": "8\n", "check_stdout": True,
        "explanation": "הפקודה מדפיסה את הערך ומסיימת את השורה.",
        "hints": ["זהו את הפקודה.", "זהו את הערך.", "בדקו את סוף השורה."],
        "mistakes": ["הוספת טקסט שאינו מופיע בתוכנית."],
        "alternatives": ["הסבירו את פעולת ההדפסה במילים."],
        "rubric": [{"criterion": "דיוק הפלט", "weight": 100}], "tests": [],
        "estimated_minutes": 3, "choices": [], "correct_choice": -1,
    }


class ValidationContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.curriculum = load_curriculum()

    def config(self, **overrides):
        config = normalize_config({"profile": "university_advanced", "topics": ["output"],
                                   "question_count": 1, "kinds": ["trace", "write", "debug", "complete"],
                                   "learned_topics": [t["id"] for t in self.curriculum["topics"]],
                                   "seed": "qa"})
        config.update(overrides)
        return config

    def errors(self, question, **overrides):
        return validate_question(question, self.config(**overrides), self.curriculum)[0]

    def test_minimal_output_contract_is_valid_without_dummy_asserts(self):
        self.assertEqual(self.errors(example_question()), [])

    def test_json_booleans_are_not_integers(self):
        for field in ("difficulty", "estimated_minutes", "correct_choice"):
            with self.subTest(field=field):
                q = example_question()
                q[field] = True
                self.assertTrue(schema_errors(q, QUESTION_SCHEMA))
        q = example_question()
        q["rubric"][0]["weight"] = True
        self.assertTrue(schema_errors(q, QUESTION_SCHEMA))

    def test_stdout_switch_requires_a_real_boolean(self):
        q = example_question()
        q["check_stdout"] = 1
        self.assertTrue(schema_errors(q, QUESTION_SCHEMA))

    def test_unknown_or_missing_wire_fields_are_rejected(self):
        q = example_question()
        q["unreviewed_html"] = "<script>anything</script>"
        self.assertTrue(schema_errors(q, QUESTION_SCHEMA))
        del q["unreviewed_html"]
        del q["expected_stdout"]
        self.assertTrue(schema_errors(q, QUESTION_SCHEMA))

    def test_new_topics_cannot_be_hidden_by_wrong_concepts_metadata(self):
        learned = sorted(topic_closure(["output", "variables", "arithmetic"], self.curriculum))
        for code, topic in [("for number in range(2):\n    print(number)\n", "for"),
                            ("def value():\n    return 8\nprint(value())\n", "functions"),
                            ("print(2 > 1)\n", "conditions")]:
            with self.subTest(topic=topic):
                self.assertTrue(any(topic in error for error in self.errors(example_question(code), learned_topics=learned)))

    def test_explicit_topic_block_applies_even_when_topic_was_learned(self):
        q = example_question("pair = (1, 2)\nprint(pair)\n")
        self.assertTrue(any("tuples" in error for error in self.errors(q, blocked_constructs=["tuples"])))

    def test_break_and_continue_are_enforced_independently(self):
        for command in ("break", "continue"):
            with self.subTest(command=command):
                code = "for number in range(3):\n    " + command + "\nprint(8)\n"
                self.assertTrue(any(command in error for error in self.errors(example_question(code), blocked_constructs=[command])))

    def test_nested_loops_and_comprehensions_respect_same_depth_limit(self):
        for code in ["for a in range(2):\n    for b in range(2):\n        print(a, b)\n",
                     "values = [a + b for a in range(2) for b in range(2)]\nprint(values)\n",
                     "values = [[b for b in range(2)] for a in range(2)]\nprint(values)\n"]:
            with self.subTest(code=code):
                self.assertTrue(any("קינון" in error for error in self.errors(example_question(code), max_loop_depth=1)))

    def test_sort_block_covers_builtin_and_method_forms(self):
        for code in ["print(sorted([2, 1]))\n", "values = [2, 1]\nvalues.sort()\nprint(values)\n"]:
            with self.subTest(code=code):
                self.assertTrue(any("sort" in error for error in self.errors(example_question(code), blocked_constructs=["sort"])))

    def test_file_write_block_covers_modes_and_write_methods(self):
        for code in ['open("data.txt", "w").write("hello")',
                     'open("data.txt", mode="a")',
                     'handle.writelines(["hello"])']:
            with self.subTest(code=code):
                self.assertTrue(any("file_write" in error for error in self.errors(example_question(code), blocked_constructs=["file_write"])))

    def test_printing_literal_text_does_not_require_string_algorithms(self):
        info = inspect_code('print("HELLO", sep="|", end="!")')
        self.assertNotIn("strings", info.topics)
        self.assertNotIn("arithmetic", info.topics)

    def test_obvious_numeric_and_matrix_operations_are_detected(self):
        self.assertIn("arithmetic", inspect_code("print(2 + 3)").topics)
        self.assertIn("matrices", inspect_code("values = [[1], [2]]").topics)
        self.assertIn("strings", inspect_code('print("A" + "B")').topics)

    def test_recursive_method_and_expanded_arguments_are_detected(self):
        code = "class Counter:\n    def count(self, n):\n        if n == 0:\n            return 0\n        return self.count(n - 1)\n"
        self.assertIn("recursion", inspect_code(code).topics)
        self.assertIn("advanced_arguments", inspect_code("result = task(*values)").topics)

    def test_syntax_error_cannot_hide_prohibited_starter(self):
        q = example_question(kind="debug")
        q["starter_code"] = "import os\nvalue = ???\n"
        self.assertTrue(self.errors(q, blocked_constructs=["imports"]))

    def test_completion_ellipsis_remains_supported(self):
        q = example_question(kind="complete")
        q["starter_code"] = "print(...)\n"
        self.assertEqual(self.errors(q), [])

    def test_trace_cannot_validate_a_different_program(self):
        q = example_question()
        q["starter_code"] = "print(9)\n"
        self.assertTrue(self.errors(q))

    def test_empty_guidance_is_not_accepted_as_three_hints(self):
        q = example_question()
        q["hints"] = ["", " ", "\n"]
        self.assertTrue(self.errors(q))

    def test_rubric_must_total_one_hundred_positive_points(self):
        for weights in [[50, 49], [100, 0], [101, -1]]:
            q = example_question()
            q["rubric"] = [{"criterion": "נימוק", "weight": w} for w in weights]
            self.assertTrue(self.errors(q))

    def test_stdout_checked_for_writing_questions_too(self):
        q = example_question("print(9)\n", kind="write")
        self.assertEqual(verify_trusted_question(q)["status"], "failed")
        q["solution_code"] = "print(8)\n"
        self.assertEqual(verify_trusted_question(q)["status"], "passed")

    def test_blank_lines_in_output_are_significant(self):
        q = example_question("print(8)\nprint()\n")
        self.assertEqual(verify_trusted_question(q)["status"], "failed")

    def test_reference_program_timeout_is_reported_as_failure(self):
        q = example_question("while True:\n    pass\n")
        self.assertEqual(verify_trusted_question(q, timeout=.05)["status"], "failed")


class ConfigurationContracts(unittest.TestCase):
    def test_import_provider_uses_same_validated_config(self):
        self.assertEqual(normalize_config({"provider": "import"})["provider"], "import")

    def test_all_shipped_profiles_have_accepted_defaults(self):
        for profile in load_curriculum()["profiles"]:
            with self.subTest(profile=profile["id"]):
                normalize_config({"profile": profile["id"]})

    def test_invalid_raw_types_and_bool_in_numeric_fields_fail_cleanly(self):
        for raw in [None, [], "school_loops", {"profile": []}, {"provider": {}},
                    {"question_count": True}, {"max_loop_depth": False},
                    {"seed": False}, {"avoid_history": 1}]:
            with self.subTest(raw=raw):
                with self.assertRaises(GenerationError):
                    normalize_config(raw)

    def test_unknown_and_unlearned_topics_are_not_silently_added(self):
        for raw in [{"topics": ["quantum_python"]},
                    {"topics": ["recursion"], "learned_topics": ["output"]},
                    {"learned_topics": ["for"]}]:
            with self.subTest(raw=raw):
                with self.assertRaises(GenerationError):
                    normalize_config(raw)

    def test_impossible_question_count_and_points_fail_cleanly(self):
        for raw in [{"question_count": 1}, {"total_points": 2},
                    {"difficulty_min": 5, "difficulty_max": 2}]:
            with self.subTest(raw=raw):
                with self.assertRaises(GenerationError):
                    normalize_config(raw)


if __name__ == "__main__":
    unittest.main()
