# === Stage 18: Месячный отчёт ===
# Project: PotteryLog
from datetime import datetime

MONTHS = ["январь", "февраль", "март", "апрель", "май", "июнь",
          "июль", "август", "сентябрь", "октябрь", "ноябрь", "декабрь"]


class MonthReport:
    def __init__(self, year, month, items, kilns):
        self.year = year
        self.month = month
        self.items = items
        self.kilns = kilns

    @staticmethod
    def get_month(year, month):
        if 1 <= month <= 12:
            return MONTHS[month - 1]
        return ""

    def calc_totals(self):
        total_weight = 0
        good_count = 0
        good_weight = 0
        for item in self.items:
            total_weight += item.get_weight()
            if item.is_good():
                good_count += 1
                good_weight += item.get_weight()
        return total_weight, good_count, good_weight

    def get_yoy_change(self, last_year, last_month):
        try:
            last_report = MonthReport(last_year, last_month, self.items, self.kilns)
            last_total, last_good, last_good_weight = last_report.calc_totals()
            if last_total == 0:
                return 0
            return round((total_good - last_good) / last_total * 100, 2)
        except Exception:
            return 0

    def to_dict(self):
        total_weight, good_count, good_weight = self.calc_totals()
        good_rate = round(good_weight / total_weight * 100, 2) if total_weight != 0 else 0
        month_name = self.get_month(self.year, self.month)
        return {
            "year": self.year,
            "month": month_name,
            "total_weight": total_weight,
            "good_count": good_count,
            "good_weight": good_weight,
            "good_rate": good_rate,
            "yoy_change": self.get_yoy_change(self.year - 1, self.month),
        }
