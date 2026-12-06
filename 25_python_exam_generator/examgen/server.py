"""Local instructor workspace. Deliberately not an internet-facing student server."""
import hmac
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import secrets
import threading
from urllib.parse import parse_qs, urlsplit

from .config import GenerationError
from .curriculum import KINDS, ROOT, load_curriculum
from .engine import build_exam, family_metadata, prepare_authoring_request
from .export import export_bytes
from .providers import provider_status
from .store import ExamStore

MAX_BODY = 64_000


class InstructorServer(ThreadingHTTPServer):
    daemon_threads = True
    allow_reuse_address = True

    def __init__(self, address=("127.0.0.1", 8765), store=None):
        if address[0] not in {"127.0.0.1", "localhost"}:
            raise ValueError("This instructor server binds only to localhost. It has no public-user authentication.")
        self.store = store or ExamStore()
        self.csrf_token = secrets.token_urlsafe(32)
        self.generation_lock = threading.Lock()
        super().__init__(address, Handler)


class Handler(BaseHTTPRequestHandler):
    server_version = "ExamWorkspace/1.0"

    def setup(self):
        super().setup()
        self.connection.settimeout(20)

    def log_message(self, fmt, *args):
        # Request logs can expose titles/query strings; the local UI already reports errors.
        pass

    def _trusted_host(self):
        port = self.server.server_port
        return self.headers.get("Host", "").lower() in {f"localhost:{port}", f"127.0.0.1:{port}"}

    def send_bytes(self, data, mime, status=200, filename=None, inline=False):
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Referrer-Policy", "no-referrer")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; object-src 'none'; base-uri 'none'; frame-ancestors 'none'")
        if filename:
            disposition = "inline" if inline else "attachment"
            self.send_header("Content-Disposition", f'{disposition}; filename="{filename}"')
        self.end_headers()
        try:
            self.wfile.write(data)
        except (BrokenPipeError, ConnectionResetError):
            pass

    def send_json(self, obj, status=200):
        self.send_bytes(json.dumps(obj, ensure_ascii=False).encode(), "application/json; charset=utf-8", status)

    def do_GET(self):
        if not self._trusted_host():
            self.send_json({"error": "Host אינו מורשה"}, 403)
            return
        try:
            parsed = urlsplit(self.path)
            path = parsed.path
            static = {"/": ("index.html", "text/html; charset=utf-8"), "/index.html": ("index.html", "text/html; charset=utf-8"),
                      "/app.js": ("app.js", "text/javascript; charset=utf-8"), "/style.css": ("style.css", "text/css; charset=utf-8")}
            if path in static:
                name, mime = static[path]
                self.send_bytes((ROOT / "website" / name).read_bytes(), mime)
            elif path == "/api/health":
                self.send_json({"status": "ok", "version": "1.0.0"})
            elif path == "/api/catalog":
                self.send_json({"curriculum": load_curriculum(), "families": family_metadata(), "kinds": KINDS,
                                "providers": provider_status(), "csrf_token": self.server.csrf_token})
            elif path == "/api/history":
                self.send_json({"exams": self.server.store.list()})
            elif path.startswith("/api/exams/"):
                pieces = path.strip("/").split("/")
                if len(pieces) not in {3, 4} or (len(pieces) == 4 and pieces[3] != "export"):
                    raise KeyError("נתיב אינו קיים")
                exam = self.server.store.get(pieces[2])
                if len(pieces) == 3:
                    self.send_json(exam)
                else:
                    query = parse_qs(parsed.query)
                    fmt = query.get("format", ["html"])[0]
                    audience = query.get("audience", ["student"])[0]
                    variant = query.get("variant", ["A"])[0]
                    data, mime = export_bytes(exam, fmt, audience, variant)
                    self.send_bytes(data, mime, filename=f"exam_{exam['id']}_{audience}_{variant}.{fmt}", inline=fmt == "html")
            else:
                self.send_json({"error": "הנתיב לא נמצא"}, 404)
        except KeyError:
            self.send_json({"error": "המבחן או הנתיב לא נמצאו"}, 404)
        except GenerationError as exc:
            self.send_json({"error": str(exc), "details": exc.details}, 400)
        except (ValueError, OSError):
            self.send_json({"error": "לא ניתן לקרוא את התוכן המבוקש"}, 500)

    def do_POST(self):
        if not self._trusted_host():
            self.send_json({"error": "Host אינו מורשה"}, 403)
            return
        origin = self.headers.get("Origin")
        origins = {f"http://127.0.0.1:{self.server.server_port}", f"http://localhost:{self.server.server_port}"}
        if origin and origin not in origins:
            self.send_json({"error": "מקור הבקשה אינו מורשה"}, 403)
            return
        if not hmac.compare_digest(self.headers.get("X-CSRF-Token", "").encode("utf-8"), self.server.csrf_token.encode("utf-8")):
            self.send_json({"error": "פג תוקף ההפעלה. רעננו את הדף"}, 403)
            return
        if self.path not in {"/api/generate", "/api/authoring-request", "/api/import"}:
            self.send_json({"error": "הנתיב לא נמצא"}, 404)
            return
        if self.headers.get_content_type() != "application/json":
            self.send_json({"error": "נדרש תוכן JSON"}, 415)
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
        except ValueError:
            self.send_json({"error": "גודל בקשה לא תקין"}, 400)
            return
        body_limit = 2_000_000 if self.path == "/api/import" else MAX_BODY
        if not 0 < length <= body_limit or self.headers.get("Transfer-Encoding"):
            self.send_json({"error": "גודל בקשה אינו נתמך"}, 413)
            return
        try:
            raw = self.rfile.read(length)
            if len(raw) != length:
                raise ValueError("Incomplete body")
            config = json.loads(raw)
        except (ValueError, UnicodeError, RecursionError, TimeoutError):
            self.send_json({"error": "הגדרות אינן JSON תקין"}, 400)
            return
        if not isinstance(config, dict):
            self.send_json({"error": "נדרש אובייקט הגדרות"}, 400)
            return
        if self.path == "/api/authoring-request":
            try:
                self.send_json(prepare_authoring_request(config))
            except (GenerationError, TypeError, ValueError) as exc:
                self.send_json({"error": str(exc), "details": getattr(exc, "details", [])}, 422)
            return
        if not self.server.generation_lock.acquire(blocking=False):
            self.send_json({"error": "יצירה אחרת מתבצעת כעת; המתינו לסיומה"}, 409)
            return
        try:
            if self.path == "/api/import":
                settings = config.get("config")
                if not isinstance(settings, dict):
                    raise GenerationError("חסר מפרט כתיבה תקין")
                exam = build_exam({**settings, "provider": "import"}, self.server.store.prior_questions(), supplied_variants=config.get("variants"))
            else:
                exam = build_exam(config, self.server.store.prior_questions())
            self.server.store.save(exam)
            self.send_json({"exam": exam, "downloads": {"base": f"/api/exams/{exam['id']}/export"}}, 201)
        except GenerationError as exc:
            self.send_json({"error": str(exc), "details": exc.details}, 422)
        except Exception:
            self.send_json({"error": "אירעה שגיאה פנימית; לא הוחזר מבחן חלקי. בדקו את ההגדרות או הריצו משורת הפקודה"}, 500)
        finally:
            self.server.generation_lock.release()


def serve(host="127.0.0.1", port=8765, store=None):
    with InstructorServer((host, port), store) as server:
        print(f"Python exam workspace: http://127.0.0.1:{server.server_port}", flush=True)
        print("Instructor workspace; Ctrl+C to stop.", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
