"""JSON-based game repository for persistence."""

import json
from pathlib import Path
from typing import Optional, Any
from questcli.domain.hero import Knight, Wizard, Musketeer
from questcli.domain.quest import Quest
from questcli.domain.enums import QuestStatus


class JsonRepository:
    """Repository for saving and loading game state via JSON."""

    def __init__(self, save_path: str = "saves"):
        self.save_path = Path(save_path)
        self.save_path.mkdir(exist_ok=True)

    def save_game(self, filename: str, hero: Any, quests: dict[str, Quest], battle_history: list[str] = None) -> None:
        """Save game state to JSON file."""
        game_state = {
            "hero": self._serialize_hero(hero) if hero else None,
            "quests": self._serialize_quests(quests),
            "battle_history": battle_history or [],
            "world_initialized": True,  # Assume if saving, world is initialized
        }

        file_path = self.save_path / f"{filename}.json"
        with open(file_path, "w") as f:
            json.dump(game_state, f, indent=2)

    def load_game(self, filename: str) -> tuple[Any, dict[str, Quest], list[str], bool]:
        """Load game state from JSON file."""
        file_path = self.save_path / f"{filename}.json"

        if not file_path.exists():
            raise FileNotFoundError(f"Save file not found: {file_path}")

        with open(file_path, "r") as f:
            game_state = json.load(f)

        hero = self._deserialize_hero(game_state["hero"]) if game_state.get("hero") else None
        quests = self._deserialize_quests(game_state["quests"])
        battle_history = game_state.get("battle_history", [])
        world_initialized = game_state.get("world_initialized", False)

        return hero, quests, battle_history, world_initialized

    @staticmethod
    def _serialize_hero(hero: Any) -> dict[str, Any]:
        """Serialize hero to dict."""
        return {
            "name": hero.name,
            "hero_class": hero.hero_class.value,
            "health": hero.health,
            "max_health": hero.max_health,
            "attack": hero.attack,
            "defense": hero.defense,
            "experience": hero.experience,
            "gold": hero.gold,
            "inventory": hero.inventory,
        }

    @staticmethod
    def _deserialize_hero(data: dict[str, Any]) -> Any:
        """Deserialize hero from dict."""
        hero_class = data["hero_class"]
        name = data["name"]

        if hero_class == "knight":
            hero = Knight(name)
        elif hero_class == "wizard":
            hero = Wizard(name)
        elif hero_class == "musketeer":
            hero = Musketeer(name)
        else:
            raise ValueError(f"Unknown hero class: {hero_class}")

        # Restore state
        hero.health = data["health"]
        hero.max_health = data["max_health"]
        hero.attack = data["attack"]
        hero.defense = data["defense"]
        hero.experience = data["experience"]
        hero.gold = data["gold"]
        hero.inventory = data["inventory"]

        return hero

    @staticmethod
    def _serialize_quests(quests: dict[str, Quest]) -> dict[str, Any]:
        """Serialize quests to dict."""
        serialized = {}
        for quest_id, quest in quests.items():
            serialized[quest_id] = {
                "quest_id": quest.quest_id,
                "name": quest.name,
                "description": quest.description,
                "steps": quest.steps,
                "reward_gold": quest.reward_gold,
                "reward_items": quest.reward_items,
                "current_step": quest.current_step,
                "status": quest.status.value,
                "enemy_type": quest.enemy_type,
            }
        return serialized

    @staticmethod
    def _deserialize_quests(data: dict[str, Any]) -> dict[str, Quest]:
        """Deserialize quests from dict."""
        quests = {}
        for quest_id, quest_data in data.items():
            quest = Quest(
                quest_id=quest_data["quest_id"],
                name=quest_data["name"],
                description=quest_data["description"],
                steps=quest_data["steps"],
                reward_gold=quest_data["reward_gold"],
                reward_items=quest_data["reward_items"],
                current_step=quest_data["current_step"],
                status=QuestStatus(quest_data["status"]),
                enemy_type=quest_data.get("enemy_type"),
            )
            quests[quest_id] = quest
        return quests
