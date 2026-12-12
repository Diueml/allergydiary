# === Stage 19: Недельный отчёт ===
# Project: AllergyDiary
import datetime
from collections import Counter


def parse_date(value):
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
        try:
            return datetime.datetime.strptime(value, fmt).date()
        except ValueError:
            continue
    raise ValueError("Неверный формат даты: %s" % value)


def group_by_week(records):
    days = []
    for record in records:
        try:
            days.append(parse_date(record["date"]))
        except (ValueError, KeyError):
            continue
    if not days:
        return []
    start = min(days) - datetime.timedelta(days=start.weekday())
    groups = {}
    for day in days:
        index = (day - start).days // 7
        groups.setdefault(index, []).append(day)
    return sorted(groups.items())


def format_table(episodes, symptoms):
    lines = []
    lines.append("Недельный отчёт")
    lines.append("=" * 40)
    for index, week_days in group_by_week(episodes):
        lines.append("-" * 40)
        lines.append("Неделя %d: %s - %s" % (
            index,
            week_days[0].isoformat(),
            week_days[-1].isoformat(),
        ))
        trigger_counts = Counter()
        severity_counts = Counter()
        symptom_counts = Counter()
        for record in episodes:
            try:
                trigger_counts[record["trigger"]] += 1
                severity_counts[record["severity"]] += 1
                for symptom in record.get("symptoms", []):
                    symptom_counts[symptom] += 1
            except KeyError:
                continue
        lines.append("")
        lines.append("Эпизоды: %d" % len(episodes))
        lines.append("Триггеры: " + format_counter(trigger_counts))
        lines.append("Тяжесть: " + format_counter(severity_counts))
        lines.append("Симптомы: " + format_counter(symptom_counts))
    return "\n".join(lines)


def format_counter(counter):
    if not counter:
        return "нет данных"
    items = []
    for name, count in sorted(counter.items()):
        items.append("%s=%d" % (name, count))
    return ", ".join(items)
