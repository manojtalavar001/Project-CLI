"""Core domain enums."""

from enum import Enum


class HeroClass(str, Enum):
    """Available hero classes."""
    KNIGHT = "knight"
    WIZARD = "wizard"
    MUSKETEER = "musketeer"


class ItemType(str, Enum):
    """Available item types."""
    POTION = "potion"
    HERB = "herb"
    TREASURE = "treasure"


class QuestStatus(str, Enum):
    """Quest status values."""
    NOT_STARTED = "not_started"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    FAILED = "failed"


class BattleResult(str, Enum):
    """Battle outcome."""
    VICTORY = "victory"
    DEFEAT = "defeat"
    DRAW = "draw"
