# === Stage 12: Массовое обновление ===
# Project: PotteryLog
from __future__ import annotations


class PreviewItem:
    def __init__(self, original: dict, proposed: dict) -> None:
        self.original = original
        self.proposed = proposed

    def description(self) -> str:
        original = self.original
        proposed = self.proposed
        lines = [f"Изделие: {original.get('name')}"]
        for key in proposed:
            original_value = original.get(key)
            proposed_value = proposed[key]
            if original_value == proposed_value:
                continue
            lines.append(f"  {key}: {original_value} -> {proposed_value}")
        return "\n".join(lines)


def build_condition_predicate(condition: dict) -> callable:
    def predicate(item: dict) -> bool:
        for key, value in condition.items():
            if item.get(key) != value:
                return False
        return True

    return predicate


def apply_bulk_update(
    items: list,
    condition: dict,
    updates: dict,
) -> tuple:
    matched = []
    for item in items:
        if build_condition_predicate(condition)(item):
            matched.append(item)

    for item in matched:
        original = dict(item)
        for key, value in updates.items():
            item[key] = value
        matched.append(PreviewItem(original, item))

    return matched


def format_preview(
    matched: list,
    condition: dict,
    updates: dict,
) -> str:
    header = "Предпросмотр массового обновления:"
    if condition:
        header += f" (условие: {condition})"
    header += f" (изменения: {updates})"
    lines = [header, ""]
    for preview in matched:
        lines.append(preview.description())
    lines.append("")
    lines.append(f"Найдено изделий для изменения: {len(matched)}")
    return "\n".join(lines)


def main() -> None:
    items = [
        {"name": "Чашка", "clay": "глина", "weight": 100, "status": "сырой"},
        {"name": "Ваза", "clay": "керамика", "weight": 200, "status": "сырой"},
        {"name": "Тарелка", "clay": "глина", "weight": 150, "status": "сырой"},
    ]

    condition = {"status": "сырой"}
    updates = {"status": "обожжённый"}

    matched = apply_bulk_update(items, condition, updates)
    preview = format_preview(matched, condition, updates)
    print(preview)


if __name__ == "__main__":
    main()
