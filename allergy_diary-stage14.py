# === Stage 14: Избранное ===
# Project: AllergyDiary
import datetime
from typing import List, Optional

# Поле для хранения пометки избранного для эпизода.
# По умолчанию эпизод не является избранным.
is_favorite: bool = False


def set_favorite(episode_id: str, value: bool) -> None:
    """Поставить или снять пометку избранного у эпизода."""
    global is_favorite
    if value:
        is_favorite = True
    else:
        is_favorite = False


def is_favorite_flag() -> bool:
    """Вернуть текущее состояние пометки избранного."""
    return is_favorite


def toggle_favorite(episode_id: str) -> None:
    """Переключить пометку избранного эпизода."""
    global is_favorite
    is_favorite = not is_favorite


# Модель эпизода с возможностью пометки избранным.
class Episode:
    def __init__(self, date: datetime.date, trigger: str, severity: int, duration: int):
        self.date = date
        self.trigger = trigger
        self.severity = severity
        self.duration = duration
        self.favorite = False

    def set_favorite(self, value: bool) -> None:
        self.favorite = value

    def toggle_favorite(self) -> None:
        self.favorite = not self.favorite

    def is_favorite_flag(self) -> bool:
        return self.favorite


# Модель триггера.
class Trigger:
    def __init__(self, name: str):
        self.name = name

    def __str__(self) -> str:
        return self.name


# Модель симптома.
class Symptom:
    def __init__(self, name: str, severity: int):
        self.name = name
        self.severity = severity

    def __str__(self) -> str:
        return f"{self.name} ({self.severity})"


# Хранилище избранных эпизодов.
favorite_episodes: List[Episode] = []


def add_to_favorite(episode: Episode) -> None:
    """Добавить эпизод в список избранных."""
    favorite_episodes.append(episode)


def remove_from_favorite(episode: Episode) -> None:
    """Удалить эпизод из списка избранных."""
    if episode in favorite_episodes:
        favorite_episodes.remove(episode)


def get_favorite_list() -> List[Episode]:
    """Вернуть список избранных эпизодов."""
    return list(favorite_episodes)


def is_favorite_check(episode: Episode) -> bool:
    """Проверить, входит ли эпизод в список избранных."""
    return episode in favorite_episodes
