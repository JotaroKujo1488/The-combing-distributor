"""Клиент ноутбука для вычислений на телефоне."""

import time

from config import HOST, PORT
from protocol import send_request
from zadachi import validate_range


def calculate_remote(start, end):
    validate_range(start, end)
    began = time.perf_counter()
    response = send_request(
        {"command": "sum_squares", "start": start, "end": end}, HOST, PORT
    )
    result = response.get("result")
    if isinstance(result, bool) or not isinstance(result, int):
        raise ValueError("invalid result")
    return {
        "result": result,
        "elapsed": time.perf_counter() - began,
        "worker_time": float(response.get("worker_time", 0)),
    }
