"""Configuration loader from YAML files."""

import yaml
from pathlib import Path
from typing import Any
from questcli.config.models import (
    HeroConfig,
    EnemyConfig,
    QuestConfig,
    QuestReward,
    WorldConfig,
)
from questcli.config.validator import validate_config_structure


def load_world_config(config_path: str) -> WorldConfig:
    """Load world configuration from YAML file."""
    path = Path(config_path)

    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {config_path}")

    with open(path, "r") as f:
        raw_config = yaml.safe_load(f)

    if not raw_config:
        raise ValueError("Config file is empty")

    # Validate structure
    is_valid, errors = validate_config_structure(raw_config)
    if not is_valid:
        raise ValueError(f"Config validation failed: {'; '.join(errors)}")

    # Parse heroes
    heroes = {}
    if "heroes" in raw_config:
        for hero_type, hero_data in raw_config["heroes"].items():
            heroes[hero_type] = HeroConfig(
                base_health=hero_data.get("base_health", 100),
                base_attack=hero_data.get("base_attack", 15),
                base_defense=hero_data.get("base_defense", 5),
            )

    # Parse enemies
    enemies = {}
    if "enemies" in raw_config:
        for enemy_type, enemy_data in raw_config["enemies"].items():
            enemies[enemy_type] = EnemyConfig(
                health=enemy_data.get("health", 50),
                attack=enemy_data.get("attack", 10),
                defense=enemy_data.get("defense", 2),
            )

    # Parse quests
    quests = []
    if "quests" in raw_config:
        for quest_data in raw_config["quests"]:
            reward = None
            if "reward" in quest_data and quest_data["reward"]:
                reward_data = quest_data["reward"]
                reward = QuestReward(
                    gold=reward_data.get("gold", 0),
                    items=reward_data.get("items", []),
                )

            quest = QuestConfig(
                quest_id=quest_data["quest_id"],
                name=quest_data["name"],
                description=quest_data["description"],
                steps=quest_data.get("steps", []),
                enemy=quest_data.get("enemy"),
                reward=reward,
            )
            quests.append(quest)

    world_name = raw_config.get("world_name", "Default World")

    return WorldConfig(
        heroes=heroes,
        enemies=enemies,
        quests=quests,
        world_name=world_name,
    )
