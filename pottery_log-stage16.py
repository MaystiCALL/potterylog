# === Stage 16: История изменений ===
# Project: PotteryLog
from datetime import datetime


class Change:
    """Одно записанное изменение для изделия: что и когда."""

    def __init__(self, field, value, previous_value=None):
        self.field = field
        self.value = value
        self.previous_value = previous_value
        self.changed_at = datetime.now()

    def summary(self):
        if self.previous_value is None:
            return f"{self.field}: {self.value}"
        return f"{self.field}: {self.previous_value} -> {self.value}"

    def __str__(self):
        return f"[{self.changed_at:%Y-%m-%d %H:%M:%S}] {self.summary()}"


class ChangeLog:
    """Список изменений для одного изделия."""

    def __init__(self):
        self._changes = []

    def add(self, change):
        self._changes.append(change)

    def __iter__(self):
        return iter(self._changes)

    def __len__(self):
        return len(self._changes)

    def recent(self, limit=3):
        return self._changes[-limit:]


def make_change(field, value, previous_value=None):
    return Change(field, value, previous_value)
