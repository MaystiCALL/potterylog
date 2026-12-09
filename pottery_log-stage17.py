# === Stage 17: Недельный отчёт ===
# Project: PotteryLog
from datetime import datetime, timedelta

GLAZE = "глазурь"
FIRE = "обжиг"
PRODUCT = "изделие"


def _clamp(value, low, high):
    return max(low, min(high, value))


def _week_bounds(reference):
    start = reference - timedelta(days=reference.weekday())
    end = start + timedelta(days=6)
    return start, end


def _group_by_day(events):
    buckets = {}
    for event in events:
        key = event["date"].date()
        buckets.setdefault(key, []).append(event)
    return buckets


def _render_table(buckets):
    rows = [
        ["День", "Тип", "Название", "Ед", "Годн.", "%", "Примечание"],
    ]
    for day in sorted(buckets.keys()):
        day_str = day.isoformat()
        for event in sorted(buckets[day], key=lambda e: e["order"]):
            rows.append([
                day_str,
                event["kind"],
                event["name"],
                event["units"],
                event["good"],
                f"{event['yield_pct']:.0f}",
                event["note"],
            ])
    return rows


def weekly_report(reference, events):
    start, end = _week_bounds(reference)
    if events:
        buckets = _group_by_day([
            e for e in events
            if start <= e["date"] <= end
        ])
    else:
        buckets = {}
    return _render_table(buckets)


if __name__ == "__main__":
    today = datetime.now()
    sample = [
        {"date": today, "kind": GLAZE, "name": "Кобальт", "units": 1, "good": 1, "yield_pct": 100, "note": ""},
        {"date": today, "kind": FIRE, "name": "1080", "units": 3, "good": 2, "yield_pct": 67, "note": "трещина"},
        {"date": today, "kind": PRODUCT, "name": "Чашка", "units": 10, "good": 8, "yield_pct": 80, "note": ""},
    ]
    for row in weekly_report(today, sample):
        print("\t".join(str(cell) for cell in row))
