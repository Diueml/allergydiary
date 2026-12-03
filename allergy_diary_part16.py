# === Stage 16: История изменений ===
# Project: AllergyDiary
import datetime


class EpisodeChange:
    def __init__(self, changed_at, field_name, old_value, new_value):
        self.changed_at = changed_at
        self.field_name = field_name
        self.old_value = old_value
        self.new_value = new_value

    def format(self):
        return (
            f"{self.changed_at.isoformat()} | {self.field_name}: {self.old_value} -> {self.new_value}"
        )


class Episode:
    def __init__(self, date, trigger, severity, duration_minutes):
        self.date = date
        self.trigger = trigger
        self.severity = severity
        self.duration_minutes = duration_minutes
        self.changes = []

    def apply_change(self, field_name, old_value, new_value, changed_at=None):
        if changed_at is None:
            changed_at = datetime.datetime.now()
        self.changes.append(
            EpisodeChange(changed_at, field_name, old_value, new_value)
        )

    def get_change_history(self):
        return [change.format() for change in self.changes]

    def summary(self):
        history = self.get_change_history()
        if history:
            details = "; ".join(history)
        else:
            details = "без изменений"
        return (
            f"Дата: {self.date} | Триггер: {self.trigger} | "
            f"Тяжесть: {self.severity} | Длительность: {self.duration_minutes} мин | "
            f"История: {details}"
        )


def create_sample_episode():
    episode = Episode(
        date=datetime.date(2024, 3, 15),
        trigger="Пыльца берёзы",
        severity="Средняя",
        duration_minutes=120,
    )
    episode.apply_change("severity", "Лёгкая", "Средняя", datetime.datetime(2024, 3, 15, 10, 0))
    return episode


if __name__ == "__main__":
    episode = create_sample_episode()
    print(episode.summary())
