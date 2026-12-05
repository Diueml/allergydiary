# === Stage 17: Просмотр истории ===
# Project: AllergyDiary
import datetime

TRIGGER_LABELS = {
    'pollen': 'Пыльца',
    'dust': 'Пыль',
    'pet': 'Животные',
    'food': 'Еда',
    'mold': 'Грибок',
    'other': 'Другое',
}

SEVERITY_LABELS = {
    1: 'Лёгко',
    2: 'Средне',
    3: 'Сильно',
    4: 'Крайне',
}

DURATION_UNITS = [
    (86400, 'дн'),
    (3600, 'ч'),
    (60, 'мин'),
    (1, 'мин'),
]


def format_duration(seconds):
    if seconds is None:
        return ''
    total = int(seconds)
    if total <= 0:
        return '0 мин'
    for unit, label in DURATION_UNITS:
        if total >= unit:
            return f'{total // unit} {label}'
    return f'{total} мин'


def format_episode(episode):
    date = episode.get('date')
    trigger = episode.get('trigger', 'other')
    severity = episode.get('severity', 1)
    duration = episode.get('duration')

    date_str = ''
    if date:
        date_str = date.strftime('%d.%m.%Y') if isinstance(date, datetime.datetime) else str(date)

    trigger_str = TRIGGER_LABELS.get(trigger, trigger)
    severity_str = SEVERITY_LABELS.get(severity, str(severity))
    duration_str = format_duration(duration)

    line1 = f'{date_str} · {trigger_str} · {severity_str}'
    line2 = duration_str if duration_str else '—'
    return f'Эпизод\n  {line1}\n  {line2}'


if __name__ == '__main__':
    sample = {
        'date': datetime.datetime(2024, 6, 15, 10, 30),
        'trigger': 'pollen',
        'severity': 3,
        'duration': 7200,
    }
    print(format_episode(sample))
