"""Game engine for overall game state management."""

from typing import Optional
from questcli.domain.hero import Hero
from questcli.domain.quest import Quest
from questcli.engine.quest_runner import QuestRunner


class GameEngine:
    """Main game engine managing overall game state."""

    def __init__(self):
        self.hero: Optional[Hero] = None
        self.quests: dict[str, Quest] = {}
        self.current_quest_runner: Optional[QuestRunner] = None
        self.world_initialized = False
        self.battle_history: list[str] = []

    def initialize_world(self, world_config) -> None:
        """Initialize the game world from config."""
        self.world_initialized = True
        # Store config for reference
        self._world_config = world_config

    def set_hero(self, hero: Hero) -> None:
        """Set the active hero."""
        self.hero = hero

    def add_quest(self, quest: Quest) -> None:
        """Add a quest to the game."""
        self.quests[quest.quest_id] = quest

    def get_quest(self, quest_id: str) -> Optional[Quest]:
        """Get a quest by ID."""
        return self.quests.get(quest_id)

    def start_quest(self, quest_id: str) -> str:
        """Start a quest."""
        if not self.hero:
            raise RuntimeError("No hero selected. Create a character first.")

        quest = self.get_quest(quest_id)
        if not quest:
            raise ValueError(f"Quest not found: {quest_id}")

        self.current_quest_runner = QuestRunner(self.hero, quest)
        return self.current_quest_runner.start()

    def take_action(self, action: str):
        """Take an action in the current quest."""
        if not self.current_quest_runner:
            raise RuntimeError("No active quest. Start a quest first.")

        result = self.current_quest_runner.take_action(action)
        
        # Record battle actions
        if action in ["attack", "fight"] and result.success:
            enemy = self.current_quest_runner.current_enemy
            if enemy:
                self.battle_history.append(f"Battle vs {enemy.name}: {result.message}")
        
        return result

    def get_active_quest_status(self) -> str:
        """Get status of active quest."""
        if not self.current_quest_runner:
            return "No active quest"

        return self.current_quest_runner.get_status()

    def list_quests(self) -> list[Quest]:
        """Get all available quests."""
        return list(self.quests.values())

    def is_world_initialized(self) -> bool:
        """Check if world is initialized."""
        return self.world_initialized

    def get_battle_history(self) -> list[str]:
        """Get battle history."""
        return self.battle_history
