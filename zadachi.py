"""Общие вычисления и проверка диапазона чисел."""

from config import MAX_RANGE_SIZE


def validate_range(start, end):
    """Проверяет, что диапазон соответствует ограничениям проекта."""
    if isinstance(start, bool) or isinstance(end, bool) or not isinstance(start, int) or not isinstance(end, int):
        raise ValueError("start and end must be integers")
    if start < 0 or end < start or end - start > MAX_RANGE_SIZE:
        raise ValueError(
            f"expected 0 <= start <= end and range size <= {MAX_RANGE_SIZE}"
        )


def sum_squares(start, end):
    """Складывает квадраты чисел от start до end (end не включается)."""
    validate_range(start, end)
    return sum(n * n for n in range(start, end))


def expected_sum_squares(start, end):
    """Считает контрольную сумму по формуле."""
    validate_range(start, end)

    def prefix(n):
        return n * (n - 1) * (2 * n - 1) // 6

    return prefix(end) - prefix(start)
