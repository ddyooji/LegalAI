"""Запуск без установки библиотек: только стандартная библиотека Python 3.10+.

    python run_lite.py            ->  http://127.0.0.1:8000

Тот же набор адресов API и тот же веб-интерфейс, что и в FastAPI-версии (app/main.py): обе версии вызывают legalai.api.handle."""
import json
import os
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from legalai import api

WEB = Path(__file__).resolve().parent / "web"


class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def _send(self, code, payload, ctype="application/json; charset=utf-8"):
        body = payload if isinstance(payload, bytes) else json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.end_headers()
        self.wfile.write(body)

    def _api(self, method: str):
        payload = None
        if method == "POST":
            length = int(self.headers.get("Content-Length") or 0)
            if length > api.MAX_BODY:
                return self._send(413, {"detail": "Слишком большой запрос."})
            try:
                payload = json.loads(self.rfile.read(length) or b"{}")
            except (json.JSONDecodeError, UnicodeDecodeError):
                return self._send(422, {"detail": "Некорректный JSON"})
        code, data = api.handle(method, self.path, dict(self.headers), payload, self.client_address[0])
        self._send(code, data)

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            return self._send(200, (WEB / "index.html").read_bytes(), "text/html; charset=utf-8")
        if self.path.startswith("/api/"):
            return self._api("GET")
        self._send(404, {"detail": "Не найдено"})

    def do_POST(self):
        self._api("POST")

    def do_DELETE(self):
        self._api("DELETE")


if __name__ == "__main__":
    port = int(os.getenv("PORT", "8000"))
    host = os.getenv("HOST", "127.0.0.1")
    print(f"Legal AI RK: http://{host}:{port}  (Ctrl+C — остановить)")
    try:
        ThreadingHTTPServer((host, port), Handler).serve_forever()
    except KeyboardInterrupt:
        sys.exit(0)
