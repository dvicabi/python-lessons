"""Contracts for trusted GitHub inputs and append-only repository publishing."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("github_workflow", ROOT / "scripts" / "github_workflow.py")
workflow = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(workflow)
PROFILES = [p["id"] for p in json.loads((ROOT / "curriculum.json").read_text(encoding="utf-8"))["profiles"]]


class GitHubInputContractTests(unittest.TestCase):
    def command(self, inputs, event="workflow_dispatch"):
        return workflow.generation_command(event, {"inputs": inputs}, "123", PROFILES)

    def test_default_request_is_whole_curriculum_and_deterministic(self):
        command = self.command({})
        self.assertEqual(command[3], "generate")
        self.assertEqual(command[command.index("--profile") + 1], "all")
        self.assertEqual(command[command.index("--request-id") + 1], "github-123")
        self.assertIn("--seed=github-123", command)
        self.assertEqual(command[-1], "materials/generated")

    def test_every_curriculum_profile_is_accepted(self):
        for profile in PROFILES:
            with self.subTest(profile=profile):
                command = self.command({"profile": profile})
                self.assertEqual(command[command.index("--profile") + 1], profile)

    def test_free_text_cannot_become_shell_or_command_options(self):
        seed = '--provider=openai; $(touch /tmp/do-not-execute) " `uname`'
        command = self.command({"profile": "school_loops", "seed": seed, "topics": "for,while"})
        self.assertIn(f"--seed={seed}", command)
        self.assertIn("--topics=for,while", command)
        self.assertEqual(command.count("--provider"), 1)
        self.assertEqual(command[command.index("--provider") + 1], "local")

    def test_push_uses_saved_requests_and_ignores_arbitrary_event_input(self):
        command = self.command({"provider": "untrusted", "seed": "not-used"}, event="push")
        self.assertEqual(command[3:], ["process-requests"])

    def test_untrusted_event_is_rejected(self):
        for event in ["issues", "issue_comment", "pull_request", "pull_request_target"]:
            with self.subTest(event=event), self.assertRaises(workflow.WorkflowError):
                self.command({}, event=event)

    def test_invalid_inputs_fail_before_generation(self):
        inputs = [
            {"profile": "unknown"}, {"profile": []}, {"provider": "import"},
            {"count": True}, {"count": "1; echo leaked"}, {"count": 21},
            {"minutes": 3}, {"variants": 3}, {"difficulty": "5-1"},
            {"difficulty": "0-5"}, {"seed": "a" * 101}, {"seed": "a\x00b"},
            {"topics": ["for"]}, {"profile": "all", "topics": "for"},
        ]
        for values in inputs:
            with self.subTest(values=values), self.assertRaises(workflow.WorkflowError):
                self.command(values)

    def test_generation_workflow_never_interpolates_user_data_into_shell(self):
        source = (ROOT.parent / ".github" / "workflows" / "create-python-exams.yml").read_text(encoding="utf-8")
        run_lines = [line for line in source.splitlines() if line.strip().startswith("run:")]
        self.assertTrue(run_lines)
        self.assertTrue(all("${{" not in line for line in run_lines))
        self.assertIn("if: github.ref == 'refs/heads/main'", source)
        self.assertIn("persist-credentials: false", source)
        self.assertIn("queue: max", source)
        self.assertNotIn("pull_request_target:", source)
        self.assertNotIn("issue_comment:", source)

    def test_provider_and_publish_credentials_have_separate_steps(self):
        source = (ROOT.parent / ".github" / "workflows" / "create-python-exams.yml").read_text(encoding="utf-8")
        steps = source.split("\n      - ")
        model_steps = [step for step in steps if "secrets.OPENAI_API_KEY" in step]
        publish_steps = [step for step in steps if "GH_TOKEN:" in step]
        self.assertEqual(len(model_steps), 1)
        self.assertEqual(len(publish_steps), 1)
        self.assertIn("github_workflow.py generate", model_steps[0])
        self.assertNotIn("GH_TOKEN:", model_steps[0])
        self.assertIn("github_workflow.py publish", publish_steps[0])
        self.assertNotIn("OPENAI_API_KEY", publish_steps[0])

    def test_git_credentials_are_ephemeral_and_logs_are_disabled(self):
        env = workflow.authenticated_git_environment("private-token", {
            "GH_TOKEN": "private-token", "OPENAI_API_KEY": "other-private-token",
            "GIT_TRACE_CURL": "1", "GIT_CURL_VERBOSE": "1", "GIT_CONFIG_COUNT": "7",
            "PATH": "/usr/bin",
        })
        self.assertNotIn("GH_TOKEN", env)
        self.assertNotIn("OPENAI_API_KEY", env)
        self.assertNotIn("GIT_TRACE_CURL", env)
        self.assertNotIn("GIT_CURL_VERBOSE", env)
        self.assertEqual(env["GIT_CONFIG_COUNT"], "1")
        self.assertEqual(env["GIT_CONFIG_KEY_0"], "http.https://github.com/.extraheader")
        self.assertTrue(env["GIT_CONFIG_VALUE_0"].startswith("AUTHORIZATION: basic "))


class GitHubPublishingContractTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.root = Path(self.temporary.name)
        self.remote = self.root / "remote.git"
        self.repo = self.root / "checkout"
        self.git(self.root, "init", "--bare", "--initial-branch=main", str(self.remote))
        self.git(self.root, "clone", str(self.remote), str(self.repo))
        self.configure(self.repo)
        (self.repo / "README.md").write_text("Original repository\n", encoding="utf-8")
        self.git(self.repo, "add", "README.md")
        self.git(self.repo, "commit", "-m", "Initial content")
        self.git(self.repo, "push", "origin", "main")
        self.output = self.repo / workflow.OUTPUT_ROOT

    def tearDown(self):
        self.temporary.cleanup()

    @staticmethod
    def git(cwd, *args):
        return subprocess.run(["git", *args], cwd=cwd, check=True,
                              capture_output=True, text=True).stdout.strip()

    def configure(self, repo):
        self.git(repo, "config", "user.name", "Workflow contract test")
        self.git(repo, "config", "user.email", "workflow-test@example.invalid")

    def create_materials(self, text="First generation\n"):
        self.output.mkdir(parents=True, exist_ok=True)
        (self.output / "README.md").write_text(text, encoding="utf-8")
        batch = self.output / "github-123" / "school_loops"
        batch.mkdir(parents=True, exist_ok=True)
        (batch / "student_A.md").write_text("# שאלות\n\nכתבו תוכנית.\n", encoding="utf-8")

    def other_checkout(self):
        other = self.root / "other"
        self.git(self.root, "clone", str(self.remote), str(other))
        self.configure(other)
        return other

    def test_publishes_actual_files_only_within_material_root(self):
        self.create_materials()
        (self.repo / "private-note.txt").write_text("Must not be committed", encoding="utf-8")
        result = workflow.publish_generated(self.repo, "123")
        self.assertTrue(result["changed"])
        files = self.git(self.remote, "ls-tree", "-r", "--name-only", "main").splitlines()
        self.assertNotIn("private-note.txt", files)
        self.assertIn((workflow.OUTPUT_ROOT / "README.md").as_posix(), files)
        self.assertTrue(all(name.startswith(workflow.OUTPUT_ROOT.as_posix() + "/") for name in result["files"]))
        self.assertEqual(result["commit"], self.git(self.remote, "rev-parse", "main"))

    def test_rerun_without_new_output_is_idempotent(self):
        self.create_materials()
        first = workflow.publish_generated(self.repo, "123")
        second = workflow.publish_generated(self.repo, "123")
        self.assertFalse(second["changed"])
        self.assertEqual(first["commit"], self.git(self.remote, "rev-parse", "main"))

    def test_no_pending_requests_makes_no_empty_commit(self):
        before = self.git(self.remote, "rev-parse", "main")
        result = workflow.publish_generated(self.repo, "123")
        self.assertFalse(result["changed"])
        self.assertEqual(before, self.git(self.remote, "rev-parse", "main"))

    def test_concurrent_remote_commit_survives_rebase(self):
        other = self.other_checkout()
        (other / "README.md").write_text("Human edit while generation runs\n", encoding="utf-8")
        self.git(other, "add", "README.md")
        self.git(other, "commit", "-m", "Human edit")
        human_commit = self.git(other, "rev-parse", "HEAD")
        self.git(other, "push", "origin", "main")
        self.create_materials()
        result = workflow.publish_generated(self.repo, "123")
        self.assertTrue(result["changed"])
        self.assertEqual(self.git(self.remote, "show", "main:README.md"), "Human edit while generation runs")
        self.git(self.remote, "merge-base", "--is-ancestor", human_commit, "main")

    def test_conflicting_generated_index_is_not_overwritten(self):
        self.create_materials()
        workflow.publish_generated(self.repo, "123")
        other = self.other_checkout()
        (other / workflow.OUTPUT_ROOT / "README.md").write_text("Human index edit\n", encoding="utf-8")
        self.git(other, "add", ".")
        self.git(other, "commit", "-m", "Human index edit")
        self.git(other, "push", "origin", "main")
        (self.output / "README.md").write_text("Conflicting generated index\n", encoding="utf-8")
        with self.assertRaises(workflow.WorkflowError):
            workflow.publish_generated(self.repo, "124")
        path = (workflow.OUTPUT_ROOT / "README.md").as_posix()
        self.assertEqual(self.git(self.remote, "show", f"main:{path}"), "Human index edit")

    def test_preexisting_staged_source_change_is_rejected(self):
        self.create_materials()
        (self.repo / "README.md").write_text("Unrelated staged edit\n", encoding="utf-8")
        self.git(self.repo, "add", "README.md")
        with self.assertRaises(workflow.WorkflowError):
            workflow.publish_generated(self.repo, "123")
        self.assertEqual(self.git(self.remote, "show", "main:README.md"), "Original repository")

    def test_symlink_cannot_publish_outside_file(self):
        self.create_materials()
        outside = self.root / "secret.txt"
        outside.write_text("Private data", encoding="utf-8")
        (self.output / "secret.txt").symlink_to(outside)
        with self.assertRaises(workflow.WorkflowError):
            workflow.publish_generated(self.repo, "123")

    def test_generation_cannot_delete_existing_assessment(self):
        self.create_materials()
        workflow.publish_generated(self.repo, "123")
        (self.output / "github-123" / "school_loops" / "student_A.md").unlink()
        with self.assertRaises(workflow.WorkflowError):
            workflow.publish_generated(self.repo, "124")

    def test_summary_links_to_persistent_repository_files(self):
        result = {"changed": True, "commit": "a" * 40, "files": ["one.md", "two.md"]}
        summary = workflow.summary_text(result, "dvicabi/python-lessons", True)
        self.assertIn("/blob/main/25_python_exam_generator/materials/generated/README.md", summary)
        self.assertIn("/commit/" + "a" * 40, summary)
        self.assertNotIn("127.0.0.1", summary)


if __name__ == "__main__":
    unittest.main()
