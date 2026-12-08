# === Stage 18: Общая сводка ===
# Project: AllergyDiary
import datetime
from collections import Counter


class Episode:
    def __init__(self, date, trigger, severity, duration):
        self.date = date
        self.trigger = trigger
        self.severity = severity
        self.duration = duration


def summarize_episodes(epochs):
    if not epochs:
        return {
            "total": 0,
            "by_trigger": {},
            "latest": None,
        }

    triggers = Counter()
    latest = None
    for episode in epochs:
        triggers[episode.trigger] += 1
        if latest is None or episode.date > latest["date"]:
            latest = {
                "date": episode.date,
                "trigger": episode.trigger,
                "severity": episode.severity,
                "duration": episode.duration,
            }

    return {
        "total": len(epochs),
        "by_trigger": dict(triggers.most_common()),
        "latest": latest,
    }


if __name__ == "__main__":
    demo = [
        Episode(datetime.date(2024, 1, 5), "pollen", "moderate", 3),
        Episode(datetime.date(2024, 1, 10), "pollen", "mild", 1),
        Episode(datetime.date(2024, 1, 12), "cat", "severe", 5),
    ]
    print(summarize_episodes(demo))
