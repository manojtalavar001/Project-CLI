"""Configuration validation."""

from typing import Any


def validate_hero_config(hero_data: dict[str, Any]) -> bool:
    """Validate hero configuration."""
    required_fields = {"base_health", "base_attack"}
    return all(field in hero_data for field in required_fields)


def validate_enemy_config(enemy_data: dict[str, Any]) -> bool:
    """Validate enemy configuration."""
    required_fields = {"health", "attack"}
    return all(field in enemy_data for field in required_fields)


def validate_quest_config(quest_data: dict[str, Any]) -> bool:
    """Validate quest configuration."""
    required_fields = {"quest_id", "name", "description", "steps"}
    return all(field in quest_data for field in required_fields)


def validate_config_structure(config: dict[str, Any]) -> tuple[bool, list[str]]:
    """Validate overall config structure."""
    errors = []

    # Validate heroes if present
    if "heroes" in config:
        if not isinstance(config["heroes"], dict):
            errors.append("heroes must be a dictionary")
        else:
            for hero_type, hero_data in config["heroes"].items():
                if not validate_hero_config(hero_data):
                    errors.append(f"Hero '{hero_type}' missing required fields")

    # Validate enemies if present
    if "enemies" in config:
        if not isinstance(config["enemies"], dict):
            errors.append("enemies must be a dictionary")
        else:
            for enemy_type, enemy_data in config["enemies"].items():
                if not validate_enemy_config(enemy_data):
                    errors.append(f"Enemy '{enemy_type}' missing required fields")

    # Validate quests if present
    if "quests" in config:
        if not isinstance(config["quests"], list):
            errors.append("quests must be a list")
        else:
            for quest_data in config["quests"]:
                if not validate_quest_config(quest_data):
                    errors.append(f"Quest '{quest_data.get('quest_id', 'unknown')}' missing required fields")

    return len(errors) == 0, errors
