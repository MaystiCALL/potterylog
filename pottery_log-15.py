# === Stage 15: Смена статуса ===
# Project: PotteryLog
from enum import Enum
from typing import Optional


class ProductStatus(str, Enum):
    """Статус изделия в гончарной мастерской."""
    RAW = "сырое"
    DRY = "подсушенное"
    BAKED = "обожженное"
    DEFECTIVE = "бракованное"
    SOLD = "продано"


DOABLE_TRANSITIONS = {
    ProductStatus.RAW: (ProductStatus.DRY, ProductStatus.DEFECTIVE),
    ProductStatus.DRY: (ProductStatus.BAKED, ProductStatus.DEFECTIVE),
    ProductStatus.BAKED: (ProductStatus.SOLD, ProductStatus.DEFECTIVE),
    ProductStatus.DEFECTIVE: (),
    ProductStatus.SOLD: (),
}


class StatusTransitionError(ValueError):
    """Исключение при недопустимом переходе статуса."""
    pass


class Reason:
    """Причина сменного статуса изделия."""

    def __init__(self, text: str) -> None:
        if not text or not text.strip():
            raise ValueError("Причина должна быть непустой строкой")
        self.text = text.strip()

    def __repr__(self) -> str:
        return f"Reason({self.text!r})"


def change_status(
    name: str,
    from_status: ProductStatus,
    to_status: ProductStatus,
    reason: str,
) -> Reason:
    """Переходит изделие из одного статуса в другой.

    Проверяет допустимость перехода и сохраняет причину. Возвращает объект
    Reason с текстом причины.
    """
    if to_status == from_status:
        raise StatusTransitionError("Новый статус совпадает со старым")

    if to_status not in DOABLE_TRANSITIONS.get(from_status, ()):
        raise StatusTransitionError(
            f"Переход из '{from_status.value}' в '{to_status.value}' не допустим"
        )

    cause = Reason(reason)
    return cause


def can_transition(
    from_status: ProductStatus,
    to_status: ProductStatus,
) -> bool:
    """Возвращает True, если переход статуса допустим."""
    if to_status == from_status:
        return False
    return to_status in DOABLE_TRANSITIONS.get(from_status, ())
