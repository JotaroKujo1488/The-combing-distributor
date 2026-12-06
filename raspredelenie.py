"""Измерение времени и выбор доли задачи для телефона."""

import statistics
import time
from concurrent.futures import ThreadPoolExecutor

from client import calculate_remote
from zadachi import sum_squares

SPLITS = (0.0, 0.25, 0.5, 0.75, 1.0)


def run_split(start, end, share, remote=calculate_remote):
    """Распределяет диапазон между телефоном и ноутбуком."""
    middle = start + int((end - start) * share)
    began = time.perf_counter()
    with ThreadPoolExecutor(max_workers=1) as pool:
        future = pool.submit(remote, start, middle) if middle > start else None
        local = sum_squares(middle, end) if middle < end else 0
        phone = future.result()["result"] if future else 0
    return phone + local, time.perf_counter() - began


def choose_split(start, end, repeats=3, candidates=SPLITS, remote=calculate_remote):
    """Проверяет доли и выбирает самую быструю по медиане времени."""
    expected = sum_squares(start, end)
    results = {}
    for share in candidates:
        times = []
        for _ in range(repeats):
            value, elapsed = run_split(start, end, share, remote)
            if value != expected:
                raise ArithmeticError("split failed correctness check")
            times.append(elapsed)
        results[share] = {
            "median_seconds": statistics.median(times),
            "runs_seconds": times,
        }
    best = min(results, key=lambda share: results[share]["median_seconds"])
    return best, results
