# === Stage 19: Скользящее среднее ===
# Project: PotteryLog
from collections import deque


def moving_average(values, window):
    if window <= 0:
        raise ValueError("window должен быть положительным")
    if len(values) < window:
        return None
    total = sum(values[:window])
    result = [total / window]
    for i in range(window, len(values)):
        total += values[i] - values[i - window]
        result.append(total / window)
    return result


def rolling_quality_by_item(items, numeric_field, window=3):
    grouped = {}
    order = []
    for item in items:
        key = item.get("name")
        if key not in grouped:
            grouped[key] = deque()
            order.append(key)
        value = item.get(numeric_field)
        if value is not None:
            grouped[key].append(value)
    averages = {}
    for key in order:
        values = list(grouped[key])
        if len(values) >= window:
            averages[key] = sum(values[-window:]) / window
        else:
            averages[key] = None
    return averages
