#!/usr/bin/env python3
"""Decibel Meter: Persistent Tailscale HTTPS Ad-Free SPL / dB Meter."""

import json
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

HOST = "127.0.0.1"
PORT = 8108
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ICON_SVG = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128">
  <rect width="128" height="128" rx="28" fill="#070b12"/>
  <rect x="24" y="70" width="12" height="34" rx="6" fill="#22c55e"/>
  <rect x="44" y="50" width="12" height="54" rx="6" fill="#38bdf8"/>
  <rect x="64" y="30" width="12" height="74" rx="6" fill="#f59e0b"/>
  <rect x="84" y="56" width="12" height="48" rx="6" fill="#38bdf8"/>
</svg>"""

MANIFEST = {
    "name": "Decibel Meter - Ad-Free SPL",
    "short_name": "dB Meter",
    "start_url": "/",
    "display": "standalone",
    "background_color": "#070b12",
    "theme_color": "#070b12",
    "icons": [
        {"src": "/icon.svg", "sizes": "any", "type": "image/svg+xml"}
    ],
}


class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        return

    def _send(self, status, content_type, data):
        if isinstance(data, str):
            data = data.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-cache, no-store, must-revalidate")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path in ("/", "/index.html"):
            with open(os.path.join(BASE_DIR, "index.html"), "rb") as f:
                self._send(200, "text/html; charset=utf-8", f.read())
        elif path == "/healthz":
            try:
                version = open(os.path.join(BASE_DIR, "VERSION")).read().strip()
            except OSError:
                version = "unknown"
            self._send(200, "application/json", json.dumps(
                {"ok": True, "service": "decibel-meter", "port": PORT, "version": version}))
        elif path == "/icon.svg":
            self._send(200, "image/svg+xml", ICON_SVG)
        elif path == "/manifest.webmanifest":
            self._send(200, "application/manifest+json", json.dumps(MANIFEST))
        else:
            self._send(404, "text/plain; charset=utf-8", "Not Found")


if __name__ == "__main__":
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Decibel Meter listening on http://{HOST}:{PORT}")
    server.serve_forever()
