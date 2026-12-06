"""Обмен JSON: один запрос на строку, с ограничением размера."""
import json
import socket

from config import MAX_LINE_BYTES, TIMEOUT_SECONDS


def send_request(request, host="127.0.0.1", port=5000):
    payload = (json.dumps(request, separators=(",", ":")) + "\n").encode()
    if len(payload) > MAX_LINE_BYTES:
        raise ValueError("request too large")

    with socket.create_connection((host, port), timeout=TIMEOUT_SECONDS) as sock:
        sock.settimeout(TIMEOUT_SECONDS)
        sock.sendall(payload)
        line = sock.makefile("rb").readline(MAX_LINE_BYTES + 1)

    if not line or len(line) > MAX_LINE_BYTES or not line.endswith(b"\n"):
        raise ValueError("invalid or oversized response")
    response = json.loads(line.decode())
    if not isinstance(response, dict):
        raise ValueError("response must be an object")
    if "error" in response:
        raise RuntimeError(str(response["error"]))
    return response
