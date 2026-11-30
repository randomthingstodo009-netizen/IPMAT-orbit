"""
Serve the built Orbit app for the live preview.

`python3 -m http.server` rooted at the repo publishes everything under it, so a
preview link handed to a browser also serves `.git/config`, the whole `src/`
tree and `tools/`. That is the same leak we closed for GitHub Pages in #3, and
a preview URL is no more private than a public one.

This server publishes `index.html` and nothing else. The build is a single
self-contained file with zero external references, so nothing else is needed.
Any other path 404s, including the directory listing.

    python3 tools/preview_server.py [--port 8080] [--bind 0.0.0.0]

Bound to 0.0.0.0 by default because the preview proxy reaches the sandbox from
outside it.
"""

import argparse
import html
import http.server
import os
import socket

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = os.path.join(ROOT, "index.html")


class AppOnlyHandler(http.server.BaseHTTPRequestHandler):
    server_version = "orbit-preview"
    sys_version = ""

    def version_string(self):
        # BaseHTTPRequestHandler joins version and sys_version with a space, so
        # an empty sys_version leaves a trailing space in the header.
        return self.server_version

    # Paths a browser may legitimately request.
    ALLOWED = {"/", "/index.html", "/favicon.ico"}

    def _send(self, code, body=b"", ctype="text/plain; charset=utf-8",
              extra_headers=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        # The preview is embedded in an iframe by the platform.
        self.send_header("X-Content-Type-Options", "nosniff")
        for k, v in (extra_headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        if self.command != "HEAD":
            self.wfile.write(body)

    def do_HEAD(self):
        self.do_GET()

    def do_GET(self):
        path = self.path.split("?", 1)[0].split("#", 1)[0]

        if path in ("/", "/index.html"):
            try:
                with open(APP, "rb") as fh:
                    body = fh.read()
            except OSError:
                self._send(500, b"index.html is missing; run: python3 build.py")
                return
            self._send(200, body, "text/html; charset=utf-8")
            return

        if path == "/favicon.ico":
            # A tiny inline SVG favicon keeps the console clean without exposing
            # anything else on disk.
            icon = (
                b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">'
                b'<circle cx="16" cy="16" r="14" fill="#111"/>'
                b'<circle cx="16" cy="16" r="5" fill="#fff"/></svg>'
            )
            self._send(200, icon, "image/svg+xml")
            return

        self._send(404, b"Not found. This preview serves the app only.")

    def log_message(self, fmt, *args):
        print("%s - %s" % (self.address_string(), fmt % args), flush=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8080)
    ap.add_argument("--bind", default="0.0.0.0")
    args = ap.parse_args()

    if not os.path.exists(APP):
        raise SystemExit("index.html not found — run `python3 build.py` first")

    handler_cls = AppOnlyHandler
    for family, socktype, proto, _canon, addr in socket.getaddrinfo(
        args.bind, args.port, type=socket.SOCK_STREAM
    ):
        if family in (socket.AF_INET, socket.AF_INET6):
            break

    httpd = http.server.HTTPServer((args.bind, args.port), handler_cls)
    httpd.server_name = args.bind
    print(
        f"Orbit preview on http://{args.bind}:{args.port} — serving index.html "
        f"({os.path.getsize(APP)} bytes), app only",
        flush=True,
    )
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        httpd.server_close()


if __name__ == "__main__":
    main()
