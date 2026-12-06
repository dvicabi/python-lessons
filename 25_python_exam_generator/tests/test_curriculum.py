"""The authored curriculum must remain internally consistent and source-backed."""
from pathlib import Path
import unittest

from examgen.curriculum import ROOT, load_curriculum, topic_closure


class CurriculumContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.curriculum = load_curriculum()

    def test_topic_ids_unique_and_prerequisites_acyclic(self):
        ids = [t["id"] for t in self.curriculum["topics"]]
        self.assertEqual(len(ids), len(set(ids)))
        for topic in ids:
            with self.subTest(topic=topic):
                self.assertIn(topic, topic_closure([topic], self.curriculum))

    def test_missing_and_cyclic_prerequisites_are_detected(self):
        for data in [{"topics": [{"id": "a", "prerequisites": ["missing"]}]},
                     {"topics": [{"id": "a", "prerequisites": ["b"]}, {"id": "b", "prerequisites": ["a"]}]}]:
            with self.assertRaises(ValueError):
                topic_closure(["a"], data)

    def test_each_profile_contains_full_prerequisite_closure(self):
        for profile in self.curriculum["profiles"]:
            with self.subTest(profile=profile["id"]):
                learned = set(profile["default_topics"])
                self.assertEqual(topic_closure(learned, self.curriculum), learned)
                self.assertTrue(set(profile["default_targets"]) <= learned)
                self.assertFalse(learned & set(profile["blocked_constructs"]))

    def test_references_point_to_real_repo_content(self):
        repo = ROOT.parent
        # The repository test includes original course files. A standalone package
        # cannot verify paths outside itself, so report an explicit skip there.
        if not (repo / "01_basics").is_dir():
            self.skipTest("Source-path audit requires the full python-lessons repository")
        for topic in self.curriculum["topics"]:
            self.assertTrue(topic["sources"], topic["id"])
            for source in topic["sources"]:
                with self.subTest(topic=topic["id"], source=source):
                    self.assertFalse(Path(source).is_absolute())
                    self.assertNotIn("..", Path(source).parts)
                    self.assertTrue((repo / source).is_file())

    def test_school_and_data_tracks_keep_intended_boundaries(self):
        profiles = {p["id"]: p for p in self.curriculum["profiles"]}
        school = profiles["school_lists"]
        self.assertNotIn("builtins", school["default_topics"])
        self.assertNotIn("dicts", school["default_topics"])
        self.assertTrue({"break", "continue"} <= set(school["blocked_constructs"]))
        self.assertFalse({"recursion", "inheritance", "advanced_oop"} & set(profiles["data_analysis"]["default_topics"]))
        self.assertIn("builtins", profiles["university_core"]["default_topics"])


if __name__ == "__main__":
    unittest.main()
