"""Result objects for actions and battles."""

from dataclasses import dataclass
from typing import Any, Optional


@dataclass
class ActionResult:
    """Result of an action."""
    success: bool
    message: str
    damage: int = 0
    healing: int = 0
    items_gained: list[str] = None

    def __post_init__(self):
        if self.items_gained is None:
            self.items_gained = []


@dataclass
class BattleResult:
    """Result of a battle."""
    victory: bool
    damage_dealt: int
    damage_taken: int
    message: str
    rewards: dict[str, Any] = None

    def __post_init__(self):
        if self.rewards is None:
            self.rewards = {}
