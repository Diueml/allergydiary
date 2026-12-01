# === Stage 15: Статусы записей ===
# Project: AllergyDiary
from enum import Enum


class EpisodeStatus(Enum):
    """Статусы жизненного цикла эпизода аллергии."""

    ACTIVE = "active"
    RESOLVED = "resolved"
    CRITICAL = "critical"
    IGNORED = "ignored"


_TRANSITIONS = {
    EpisodeStatus.ACTIVE: {
        EpisodeStatus.RESOLVED,
        EpisodeStatus.CRITICAL,
    },
    EpisodeStatus.RESOLVED: set(),
    EpisodeStatus.CRITICAL: {
        EpisodeStatus.RESOLVED,
        EpisodeStatus.IGNORED,
    },
    EpisodeStatus.IGNORED: set(),
}


def can_transition(from_status, to_status):
    if from_status not in _TRANSITIONS:
        raise ValueError("Неизвестный исходный статус: %s" % from_status)
    if to_status not in _TRANSITIONS[from_status]:
        raise ValueError(
            "Переход '%s' -> '%s' не допустим" % (from_status, to_status)
        )
    return True


def valid_transitions(from_status):
    return set(_TRANSITIONS.get(from_status, set()))
