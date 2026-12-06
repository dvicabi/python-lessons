"""Optional genuine browser smoke test for the local instructor workspace.

Run from the project directory:
    python -m pip install playwright
    python -m playwright install chromium
    python tests/browser_smoke.py

Use EXAMGEN_BROWSER_PATH only when Chromium is installed in a nonstandard path.
The test uses a temporary database and never contacts a model provider.
"""
from __future__ import annotations

import io
import json
import os
from pathlib import Path
import random
import sys
import tempfile
import threading
import zipfile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def main():
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Browser smoke was not run: install playwright and its Chromium browser.", file=sys.stderr)
        return 2
    from examgen.server import InstructorServer
    from examgen.store import ExamStore
    from examgen.catalog import FAMILIES

    with tempfile.TemporaryDirectory(prefix="examgen-browser-") as temporary:
        temp = Path(temporary)
        store = ExamStore(temp / "history.sqlite3")
        server = InstructorServer(("127.0.0.1", 0), store)
        worker = threading.Thread(target=server.serve_forever, daemon=True)
        worker.start()
        errors = []
        try:
            with sync_playwright() as playwright:
                launch = {"headless": True}
                if os.environ.get("EXAMGEN_BROWSER_PATH"):
                    launch["executable_path"] = os.environ["EXAMGEN_BROWSER_PATH"]
                browser = playwright.chromium.launch(**launch)
                page = browser.new_page(viewport={"width": 1440, "height": 1100})
                page.on("pageerror", lambda error: errors.append(str(error)))
                page.goto(f"http://127.0.0.1:{server.server_port}/")
                page.locator("#connection-status.ready").wait_for()
                assert page.locator("#config-fields").is_enabled()
                assert page.locator("#empty-state").is_visible()

                page.locator("#profile").select_option("school_start")
                page.locator("#avoid-history").uncheck()
                page.locator("#variants").select_option("2")
                page.locator("#seed").fill("browser-regression")
                page.locator("#exam-title").fill("מבחן לבדיקת הממשק")
                with page.expect_response(lambda response: response.url.endswith("/api/generate"), timeout=90000) as pending:
                    page.locator("#generate-button").click()
                response = pending.value
                payload = response.json()
                assert response.ok, payload
                exam = payload["exam"]
                page.locator("#exam-result:not([hidden])").wait_for()
                assert page.locator(".question-card").count() == 4
                assert page.locator(".teacher-details").count() == 0
                assert page.locator("#history-count").inner_text() == "1"

                # A student download must not contain any teacher-only fields.
                with page.expect_download() as pending:
                    page.locator('[data-export="json"]').click()
                student = json.loads(Path(pending.value.path()).read_text(encoding="utf-8"))
                forbidden = {"solution_code", "answer", "expected_stdout", "check_stdout", "correct_choice", "rubric", "tests", "hints", "mistakes", "alternatives", "validation"}
                for question in student["questions"]:
                    assert not (set(question) & forbidden), question.keys()

                page.locator("#teacher-view").click()
                assert page.locator(".teacher-details").count() == 4
                page.locator(".teacher-details > summary").first.click()
                assert page.locator(".teacher-content").first.is_visible()
                with page.expect_download() as pending:
                    page.locator('[data-export="json"]').click()
                teacher = json.loads(Path(pending.value.path()).read_text(encoding="utf-8"))
                assert "solution_code" in teacher["variants"][0]["questions"][0]

                page.locator("#variant-tabs button").nth(1).click()
                assert "B" in page.locator("#paper-variant").inner_text()
                page.locator("#student-view").click()
                assert page.locator(".teacher-details").count() == 0
                with page.expect_download() as pending:
                    page.locator('[data-export="zip"]').click()
                with zipfile.ZipFile(io.BytesIO(Path(pending.value.path()).read_bytes())) as archive:
                    assert "student_A.json" in archive.namelist()
                    assert "student_B.json" in archive.namelist()
                    for name in archive.namelist():
                        if name.endswith(".json"):
                            for question in json.loads(archive.read(name))["questions"]:
                                assert not (set(question) & forbidden)

                with page.expect_popup() as pending:
                    page.locator('[data-export="html"]').click()
                printable = pending.value
                printable.wait_for_load_state()
                assert printable.locator("html").get_attribute("dir") == "rtl"
                assert printable.locator("h1").inner_text() == "מבחן לבדיקת הממשק"
                printable.close()

                # Teacher-generated text must remain inert, even after reopening.
                malicious = json.loads(json.dumps(exam))
                malicious["variants"][0]["questions"][0]["prompt"] = '<script>window.unwantedExecution = true</script>'
                page.route(f"**/api/exams/{exam['id']}", lambda route: route.fulfill(status=200, content_type="application/json", body=json.dumps(malicious)))
                page.locator("#history-toggle").click()
                page.locator(".history-card").first.click()
                page.wait_for_function("document.querySelector('.question-prompt')?.textContent.includes('<script>')")
                assert not page.evaluate("Boolean(window.unwantedExecution)")
                assert page.locator(".question-prompt script").count() == 0

                # A bad request should show an actionable message without deleting the preview.
                for checkbox in page.locator("#question-kinds input:checked").all():
                    checkbox.uncheck()
                page.locator("#generate-button").click()
                assert page.locator("#form-error").is_visible()
                assert "סוג שאלה" in page.locator("#form-error").inner_text()
                assert page.locator("#exam-result").is_visible()

                # Fresh authorship can be prepared and imported without an API key.
                page.locator("#profile").select_option("school_start")
                for checkbox in page.locator("#target-topics input:checked").all():
                    checkbox.uncheck()
                page.locator('#target-topics input[value="output"]').check()
                page.locator('#question-kinds input[value="trace"]').check()
                page.locator("#question-count").fill("1")
                page.locator("#variants").select_option("1")
                page.locator("#difficulty-max").select_option("1")
                page.locator("#avoid-history").uncheck()
                page.locator("#authoring-details > summary").click()
                with page.expect_download() as downloaded:
                    with page.expect_response(lambda response: response.url.endswith("/api/authoring-request")) as prepared:
                        page.locator("#download-authoring-request").click()
                assert prepared.value.ok, prepared.value.text()
                assert Path(downloaded.value.path()).read_text(encoding="utf-8")
                assert page.locator("#authored-file").is_enabled()
                authoring = prepared.value.json()["request"]
                assert authoring["config"]["question_count"] == 1
                authored = next(f for f in FAMILIES if f["id"] == "output_badge")["build"](random.Random(4), "trace")
                raw = json.dumps({"variants": [{"label": "A", "questions": [authored]}]}, ensure_ascii=False).encode()
                page.locator("#authored-file").set_input_files({"name": "authored.json", "mimeType": "application/json", "buffer": raw})
                with page.expect_response(lambda response: response.url.endswith("/api/import"), timeout=30000) as imported:
                    page.locator("#import-questions").click()
                assert imported.value.ok, imported.value.text()
                imported_exam = imported.value.json()["exam"]
                assert imported_exam["config"]["provider"] == "import"
                assert imported_exam["variants"][0]["questions"][0]["validation"]["status"] == "static_only"
                page.wait_for_function("document.querySelectorAll('.question-card').length === 1")
                assert page.locator("#exam-warnings").inner_text()

                page.locator("#profile").select_option("university_core")
                assert int(page.locator("#question-count").input_value()) >= 6
                page.set_viewport_size({"width": 390, "height": 844})
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                assert not errors, errors
                browser.close()
        finally:
            server.shutdown()
            server.server_close()
            worker.join(timeout=5)
    print("Browser smoke passed: live generation, student/teacher isolation, A/B, all export paths, history, inert text, errors, no-key authoring/import and mobile width.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
