"""Fibonacci web service.

GET /fibonacci?n=5 returns the first n Fibonacci numbers as JSON:
[0, 1, 1, 2, 3]

Standard library only. Run it with: python3 fibonacci_service.py
"""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

# One request builds the whole list in memory, so an unbounded n
# could tie up the server. Cap it and reject anything bigger.
MAX_N = 10_000


def fibonacci(n):
    """Return the first n Fibonacci numbers, starting from 0."""
    numbers = []
    current, following = 0, 1
    for _ in range(n):
        numbers.append(current)
        current, following = following, current + following
    return numbers


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if urlparse(self.path).path != "/fibonacci":
            self.reply(404, {"error": "not found"})
            return

        raw_n = parse_qs(urlparse(self.path).query).get("n", [None])[0]
        try:
            n = int(raw_n)
        except (TypeError, ValueError):
            self.reply(400, {"error": "n must be an integer, for example /fibonacci?n=5"})
            return
        if n < 0:
            self.reply(400, {"error": "n must not be negative"})
            return
        if n > MAX_N:
            self.reply(400, {"error": f"n must be at most {MAX_N}"})
            return

        self.reply(200, fibonacci(n))

    def reply(self, status, payload):
        body = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8080), Handler)
    print("Listening on http://localhost:8080/fibonacci?n=5")
    server.serve_forever()
