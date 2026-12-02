#!/usr/bin/env python3
"""Serve the MLSE course root so interactive decks and lecture PDFs resolve.

Usage (from anywhere):
  python3 slides/interactive/serve.py
Then open http://127.0.0.1:8766/slides/interactive/
"""

from __future__ import annotations

import argparse
import functools
import http.server
import os
import socketserver
from pathlib import Path

COURSE_ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8766)
    args = parser.parse_args()
    os.chdir(COURSE_ROOT)
    handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(COURSE_ROOT))
    with socketserver.TCPServer(("127.0.0.1", args.port), handler) as httpd:
        print(f"Course root: {COURSE_ROOT}")
        print(f"Interactive: http://127.0.0.1:{args.port}/slides/interactive/")
        print(f"Slides index: http://127.0.0.1:{args.port}/slides/")
        print("Ctrl+C to stop.")
        httpd.serve_forever()


if __name__ == "__main__":
    main()
