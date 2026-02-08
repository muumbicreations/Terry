#!/usr/bin/env python3
"""Minimal smoke test for the Snake game static page."""

from __future__ import annotations

import contextlib
import http.server
import socketserver
import threading
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args) -> None:  # noqa: A003
        return


@contextlib.contextmanager
def serve_directory(directory: Path):
    class ReusableTCPServer(socketserver.TCPServer):
        allow_reuse_address = True

    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(directory), **kwargs)
    with ReusableTCPServer(("127.0.0.1", 0), handler) as httpd:
        port = httpd.server_address[1]
        thread = threading.Thread(target=httpd.serve_forever, daemon=True)
        thread.start()
        try:
            time.sleep(0.1)
            yield port
        finally:
            httpd.shutdown()
            thread.join(timeout=2)


def main() -> int:
    assert INDEX.exists(), "index.html should exist"

    with serve_directory(ROOT) as port:
        url = f"http://127.0.0.1:{port}/index.html"
        with urllib.request.urlopen(url, timeout=5) as response:
            html = response.read().decode("utf-8")

    required_snippets = [
        "<title>Snake Game</title>",
        "Start / Restart",
        "function startGame()",
        "function tick()",
        "function setDirection(key)",
    ]

    for snippet in required_snippets:
        assert snippet in html, f"missing snippet: {snippet}"

    print("Smoke test passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
