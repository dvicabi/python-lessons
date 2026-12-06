"""Provider tests are offline: never use a real credential or API request."""
import io
import json
import os
import unittest
import urllib.error
from unittest.mock import patch

from examgen.config import GenerationError, normalize_config
from examgen.curriculum import load_curriculum
from examgen.providers import ENDPOINT, extract_output, generate_model_questions, provider_status


def envelope(text='{"questions": []}'):
    return {"status": "completed", "output": [
        {"type": "message", "status": "completed", "content": [{"type": "output_text", "text": text}]}]}


class ExtractOutputContracts(unittest.TestCase):
    def test_accepts_structured_output_and_skips_reasoning_items(self):
        response = envelope()
        response["output"].insert(0, {"type": "reasoning", "summary": []})
        self.assertEqual(extract_output(response), [])

    def test_incomplete_failed_and_refusal_do_not_become_partial_exams(self):
        incomplete = envelope()
        incomplete["status"] = "incomplete"
        incomplete["incomplete_details"] = {"reason": "max_output_tokens"}
        failed = envelope()
        failed["status"] = "failed"
        refusal = {"status": "completed", "output": [{"content": [{"type": "refusal", "refusal": "Cannot comply"}]}]}
        partial_message = envelope()
        partial_message["output"][0]["status"] = "in_progress"
        for response in [incomplete, failed, refusal, partial_message]:
            with self.subTest(response=response):
                with self.assertRaises(GenerationError):
                    extract_output(response)

    def test_malformed_provider_envelopes_fail_cleanly(self):
        malformed = [None, [], "text", {"status": []}, {"output": None},
                     {"output": {}}, {"output": [None]}, {"output": ["text"]},
                     {"output": [{"content": None}]}, {"output": [{"content": [None]}]},
                     {"output": [{"content": [{"type": "output_text", "text": {}}]}]}]
        for response in malformed:
            with self.subTest(response=response):
                with self.assertRaises(GenerationError):
                    extract_output(response)

    def test_bad_json_and_wrong_schema_fail_cleanly(self):
        for text in ['{"questions":', '[]', '{"questions": null}', '{"questions": [], "extra": 1}',
                     '{"questions": [{"difficulty": true}]}', '```json\n{"questions": []}\n```']:
            with self.subTest(text=text):
                with self.assertRaises(GenerationError):
                    extract_output(envelope(text))

    def test_output_without_text_is_rejected(self):
        with self.assertRaises(GenerationError):
            extract_output({"status": "completed", "output": [{"type": "reasoning"}]})

    def test_excessively_nested_json_is_rejected_cleanly(self):
        with self.assertRaises(GenerationError):
            extract_output(envelope("[" * 2000 + "0" + "]" * 2000))


class ProviderRequestContracts(unittest.TestCase):
    def setUp(self):
        self.config = normalize_config({"profile": "school_start", "topics": ["output"],
                                        "question_count": 1, "provider": "openai", "seed": "qa-seed"})
        self.curriculum = load_curriculum()
        self.blueprint = [{"topic": "output", "kind": "trace", "difficulty": 1}]

    def generate(self):
        return generate_model_questions(self.config, self.curriculum, self.blueprint, [], "B")

    def test_no_key_fails_without_network_request(self):
        with patch.dict(os.environ, {}, clear=True), patch("urllib.request.urlopen") as request:
            with self.assertRaises(GenerationError):
                self.generate()
            request.assert_not_called()

    def test_api_request_has_strict_schema_no_storage_and_server_side_key(self):
        captured = {}
        def fake_open(request, timeout):
            captured["request"] = request
            captured["timeout"] = timeout
            return io.BytesIO(json.dumps(envelope()).encode())
        with patch.dict(os.environ, {"OPENAI_API_KEY": "qa-secret-never-print", "OPENAI_MODEL": "configured-test-model"}, clear=True):
            with patch("urllib.request.urlopen", side_effect=fake_open):
                self.assertEqual(self.generate(), [])
        request = captured["request"]
        body = json.loads(request.data)
        self.assertEqual(request.full_url, ENDPOINT)
        self.assertEqual(request.get_method(), "POST")
        self.assertEqual(request.get_header("Authorization"), "Bearer qa-secret-never-print")
        self.assertEqual(body["model"], "configured-test-model")
        self.assertIs(body["store"], False)
        self.assertIs(body["text"]["format"]["strict"], True)
        self.assertEqual(body["text"]["format"]["type"], "json_schema")
        self.assertNotIn("qa-secret-never-print", request.data.decode())
        exam_request = json.loads(body["input"])
        self.assertEqual(exam_request["variant"], "B")
        self.assertEqual(exam_request["blueprint"], self.blueprint)
        self.assertEqual(exam_request["blocked_constructs"], self.config["blocked_constructs"])
        self.assertEqual(exam_request["max_loop_depth"], self.config["max_loop_depth"])

    def test_status_never_returns_key(self):
        with patch.dict(os.environ, {"OPENAI_API_KEY": "qa-secret-never-print"}, clear=True):
            status = provider_status()
        self.assertIs(status["openai"]["available"], True)
        self.assertNotIn("qa-secret-never-print", json.dumps(status))

    def test_http_and_network_errors_do_not_disclose_provider_text_or_key(self):
        secret = "qa-secret-never-print"
        errors = [urllib.error.HTTPError(ENDPOINT, code, secret, {"Authorization": secret}, io.BytesIO(secret.encode()))
                  for code in [400, 401, 403, 404, 429, 500]]
        errors.extend([urllib.error.URLError(secret), TimeoutError(secret), OSError(secret)])
        with patch.dict(os.environ, {"OPENAI_API_KEY": secret}, clear=True):
            for failure in errors:
                with self.subTest(kind=type(failure).__name__, code=getattr(failure, "code", None)):
                    with patch("urllib.request.urlopen", side_effect=failure):
                        with self.assertRaises(GenerationError) as caught:
                            self.generate()
                    self.assertNotIn(secret, str(caught.exception))
                    self.assertNotIn(secret, json.dumps(caught.exception.details))

    def test_large_or_non_json_or_wrong_shape_http_body_fails_cleanly(self):
        for raw in [b"x" * 2_000_001, b"not-json", b"[]", b'{"output": null}']:
            with self.subTest(size=len(raw)):
                with patch.dict(os.environ, {"OPENAI_API_KEY": "qa-key"}, clear=True):
                    with patch("urllib.request.urlopen", return_value=io.BytesIO(raw)):
                        with self.assertRaises(GenerationError):
                            self.generate()


if __name__ == "__main__":
    unittest.main()
