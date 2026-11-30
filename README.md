# Fibonacci Service

A small HTTP service that returns Fibonacci numbers as JSON.
Standard library only, no dependencies. Needs Python 3.10 or newer.

## Run it

```bash
python3 fibonacci_service.py
```

The service listens on port 8080.

## Use it

```bash
curl "http://localhost:8080/fibonacci?n=5"
# [0, 1, 1, 2, 3]
```

`n` is how many Fibonacci numbers to return, starting from 0.

Responses:

- Valid `n` (0 to 10,000): `200` with a JSON array.
- Negative, missing, non-integer, or over 10,000: `400` with a JSON error, for example `{"error": "n must not be negative"}`.
- Any other path: `404` with a JSON error.

## Run the tests

```bash
python3 -m unittest -v
```

## Files

- `fibonacci_service.py` — the whole service: the `fibonacci()` function, the HTTP handler, and the server startup.
- `test_fibonacci_service.py` — unit tests for `fibonacci()` and integration tests that start the real server and make HTTP requests to it.
