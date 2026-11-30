"""Tests for the Fibonacci service.

Run with: python3 -m unittest -v
"""

import json
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer

from fibonacci_service import Handler, fibonacci


class FibonacciFunctionTests(unittest.TestCase):
    def test_first_five(self):
        self.assertEqual(fibonacci(5), [0, 1, 1, 2, 3])

    def test_zero(self):
        self.assertEqual(fibonacci(0), [])

    def test_one(self):
        self.assertEqual(fibonacci(1), [0])

    def test_first_ten(self):
        self.assertEqual(fibonacci(10), [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])


class FibonacciEndpointTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # Port 0 asks the operating system for a free port, so the
        # tests never collide with a server already running.
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()

    def get(self, path):
        url = f"http://127.0.0.1:{self.port}{path}"
        try:
            with urllib.request.urlopen(url) as response:
                return response.status, json.loads(response.read())
        except urllib.error.HTTPError as error:
            return error.code, json.loads(error.read())

    def test_valid_request(self):
        status, body = self.get("/fibonacci?n=5")
        self.assertEqual(status, 200)
        self.assertEqual(body, [0, 1, 1, 2, 3])

    def test_negative_number_is_an_error(self):
        status, body = self.get("/fibonacci?n=-3")
        self.assertEqual(status, 400)
        self.assertIn("error", body)

    def test_missing_number_is_an_error(self):
        status, body = self.get("/fibonacci")
        self.assertEqual(status, 400)
        self.assertIn("error", body)

    def test_non_integer_is_an_error(self):
        status, body = self.get("/fibonacci?n=abc")
        self.assertEqual(status, 400)
        self.assertIn("error", body)

    def test_unknown_path_is_404(self):
        status, body = self.get("/nope?n=5")
        self.assertEqual(status, 404)
        self.assertIn("error", body)


if __name__ == "__main__":
    unittest.main()
