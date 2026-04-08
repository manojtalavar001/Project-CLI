"""Configuration data models."""

from dataclasses import dataclass, field
from typing import Optional


@dataclass
class HeroConfig:
    """Hero configuration from YAML."""
    base_health: int
    base_attack: int
    base_defense: int = 5


@dataclass
class EnemyConfig:
    """Enemy configuration from YAML."""
    health: int
    attack: int
    defense: int = 2


@dataclass
class QuestReward:
    """Quest reward configuration."""
    gold: int = 0
    items: list[str] = field(default_factory=list)


@dataclass
class QuestConfig:
    """Quest configuration from YAML."""
    quest_id: str
    name: str
    description: str
    steps: list[str]
    enemy: Optional[str] = None
    reward: Optional[QuestReward] = None

    def __post_init__(self):
        if self.reward is None:
            self.reward = QuestReward()


@dataclass
class WorldConfig:
    """Complete world configuration."""
    heroes: dict[str, HeroConfig] = field(default_factory=dict)
    enemies: dict[str, EnemyConfig] = field(default_factory=dict)
    quests: list[QuestConfig] = field(default_factory=list)
    world_name: str = "Default World"
