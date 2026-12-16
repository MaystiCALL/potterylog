# === Stage 20: Аномальные значения ===
# Project: PotteryLog
import math
from typing import List, Optional


def mean(values: List[float]) -> float:
    """Среднее арифметическое списка чисел."""
    if not values:
        return float('nan')
    return sum(values) / len(values)


def standard_deviation(values: List[float]) -> float:
    """Стандартное отклонение (выборочное). Возвращает 0.0 для одного элемента."""
    n = len(values)
    if n < 2:
        return 0.0
    m = mean(values)
    variance = sum((x - m) ** 2 for x in values) / (n - 1)
    return math.sqrt(variance)


def z_score(value: float, average: float, sigma: float) -> float:
    """Значение стандартной нормированной величины (z-score)."""
    if sigma == 0:
        return 0.0
    return (value - average) / sigma


def detect_outliers(weights: List[float], threshold: float = 3.0) -> List[int]:
    """Выявляет индексы аномальных значений в списке весов.

    Используется метод z-score: значение считается аномальным, если модуль
    его z-score превышает заданный порог (по умолчанию 3).

    Args:
        weights: список весов изделий.
        threshold: порог z-score, при превышении значение считается аномальным.

    Returns:
        список индексов аномальных значений.
    """
    outliers: List[int] = []
    if len(weights) < 2:
        return outliers

    average = mean(weights)
    sigma = standard_deviation(weights)
    if sigma == 0:
        return outliers

    for index, weight in enumerate(weights):
        if abs(z_score(weight, average, sigma)) > threshold:
            outliers.append(index)

    return outliers


def analyze_weight_outliers(items: List[dict], threshold: float = 3.0) -> dict:
    """Анализирует веса изделий на предмет аномальных значений.

    Args:
        items: список словарей изделий, содержащих поле 'weight'.
        threshold: порог z-score для выявления аномалий.

    Returns:
        словарь с результатами: среднее, отклонение, аномальные индексы и
        сами аномальные значения.
    """
    weights = [item['weight'] for item in items if 'weight' in item]
    result: dict = {
        'count': len(items),
        'mean': mean(weights),
        'std_dev': standard_deviation(weights),
        'outlier_indices': detect_outliers(weights, threshold),
        'outlier_values': [
            items[index]['weight'] for index in detect_outliers(weights, threshold)
        ],
    }
    return result
