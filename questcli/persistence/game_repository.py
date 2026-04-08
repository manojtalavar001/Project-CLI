"""Game repository interface."""

from abc import ABC, abstractmethod
from typing import Any


class GameRepository(ABC):
    """Abstract repository for game persistence."""

    @abstractmethod
    def save_game(self, filename: str, hero: Any, quests: dict) -> None:
        """Save game state."""
        pass

    @abstractmethod
    def load_game(self, filename: str) -> tuple[Any, dict]:
        """Load game state."""
        pass
