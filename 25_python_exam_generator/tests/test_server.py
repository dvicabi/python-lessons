import http.client
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch

from examgen.config import GenerationError
from examgen.server import InstructorServer
from examgen.store import ExamStore


class ServerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.store = ExamStore(Path(cls.tmp.name) / "test.sqlite3")
        cls.server = InstructorServer(("127.0.0.1", 0), cls.store)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join(timeout=2)
        cls.tmp.cleanup()

    def request(self, method, path, body=None, headers=None):
        conn = http.client.HTTPConnection("127.0.0.1", self.server.server_port, timeout=15)
        conn.request(method, path, body=body, headers=headers or {})
        response = conn.getresponse()
        result = (response.status, response.read(), dict(response.getheaders()))
        conn.close()
        return result

    def test_catalog_has_token_but_never_key(self):
        with patch.dict("os.environ", {"OPENAI_API_KEY": "SECRET_UNIQUE_API_KEY"}):
            status, data, headers = self.request("GET", "/api/catalog")
        self.assertEqual(status, 200)
        self.assertNotIn(b"SECRET_UNIQUE_API_KEY", data)
        self.assertTrue(json.loads(data)["csrf_token"])
        self.assertNotIn("Access-Control-Allow-Origin", headers)

    def test_wrong_origin_and_host_and_missing_csrf_fail(self):
        token = self.server.csrf_token
        cases = [{"Host": "attacker.example"}, {"Origin": "https://attacker.example", "X-CSRF-Token": token}, {}]
        for extra in cases:
            status, _, _ = self.request("POST", "/api/generate", "{}", {"Content-Type": "application/json", **extra})
            self.assertEqual(status, 403)

    def test_no_general_filesystem_serving(self):
        for path in ["/../.env", "/%2e%2e/.env", "/data/exams.sqlite3", "/api/exams/../../data"]:
            status, _, _ = self.request("GET", path)
            self.assertEqual(status, 404)

    def test_failed_generation_does_not_change_history(self):
        before = self.store.list()
        with patch("examgen.server.build_exam", side_effect=GenerationError("contract rejected")):
            status, body, _ = self.request("POST", "/api/generate", "{}", {"Content-Type": "application/json", "X-CSRF-Token": self.server.csrf_token})
        self.assertEqual(status, 422)
        self.assertEqual(self.store.list(), before)
        self.assertEqual(json.loads(body)["error"], "contract rejected")

    def test_cannot_expose_teacher_workspace_publicly(self):
        with self.assertRaises(ValueError):
            InstructorServer(("0.0.0.0", 8765), self.store)


if __name__ == "__main__":
    unittest.main()
