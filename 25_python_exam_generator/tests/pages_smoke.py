"""Test the actual GitHub Pages build in Chromium, without needing Pages enabled."""
import functools
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
from urllib.parse import parse_qs, urlparse

ROOT=Path(__file__).resolve().parents[1]
def main():
    from playwright.sync_api import sync_playwright, expect
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run([sys.executable,str(ROOT/"build_pages.py"),"--output",tmp],check=True)
        site=Path(tmp)/"exam-generator"
        assert not list(site.rglob("teacher*"))
        assert not list(site.rglob("solution*"))
        handler=functools.partial(SimpleHTTPRequestHandler,directory=tmp)
        server=ThreadingHTTPServer(("127.0.0.1",0),handler)
        thread=threading.Thread(target=server.serve_forever,daemon=True)
        thread.start()
        try:
            with sync_playwright() as pw:
                browser=pw.chromium.launch()
                page=browser.new_page(viewport={"width":1440,"height":1000})
                errors=[]
                page.on("pageerror",lambda error:errors.append(str(error)))
                page.goto(f"http://127.0.0.1:{server.server_port}/exam-generator/")
                expect(page.locator("#create")).to_be_enabled()
                expect(page.locator(".track")).to_have_count(4)
                expect(page.locator("#chosen-track")).to_contain_text("קריאת קוד")
                page.locator('[data-track="school_write"]').click()
                expect(page.locator("#chosen-track")).to_contain_text("כתיבת קוד")
                page.locator('[data-track="university_read"]').click()
                expect(page.locator("#profile")).to_have_value("university_core")
                page.locator('[data-track="university_write"]').click()
                expect(page.locator("#academic-box")).to_be_visible()
                expect(page.locator("#count")).to_have_value("4")
                expect(page.locator("#count")).to_be_disabled()
                page.locator("#variants").select_option("2")
                artifacts=ROOT/"test-results"
                artifacts.mkdir(exist_ok=True)
                page.screenshot(path=str(artifacts/"github-pages-desktop.png"),full_page=True)
                page.set_viewport_size({"width":390,"height":844})
                assert page.evaluate("document.documentElement.scrollWidth <= window.innerWidth")
                page.screenshot(path=str(artifacts/"github-pages-mobile.png"),full_page=True)
                requested=[]
                def intercept(route):
                    requested.append(route.request.url)
                    route.fulfill(status=200,content_type="text/plain",body="GitHub request captured")
                page.route("https://github.com/dvicabi/python-lessons/issues/new**",intercept)
                with page.expect_navigation():
                    page.locator("#create").click()
                args=parse_qs(urlparse(requested[0]).query)
                body=json.loads(args["body"][0])
                assert body["track"]=="university_write"
                assert body["config"]["profile"]=="sample_exam"
                assert body["config"]["variants"]==2
                assert body["config"]["question_count"]==4
                assert args["title"][0].startswith("[EXAMGEN] ")
                assert "token" not in body["config"]
                assert not errors,errors
                browser.close()
        finally:
            server.shutdown();server.server_close();thread.join(timeout=5)
    print("GitHub Pages browser smoke passed: four tracks, academic blueprint, responsive layout, owner-authenticated request handoff, public export isolation.")

if __name__=="__main__":
    main()
