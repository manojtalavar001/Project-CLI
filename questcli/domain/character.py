"""Character domain model - base and hero classes."""

from dataclasses import dataclass, field
from typing import Optional
from questcli.domain.enums import HeroClass


@dataclass
class Character:
    """Base character class."""
    name: str
    health: int
    max_health: int
    attack: int
    defense: int = 5
    experience: int = 0
    gold: int = 0
    inventory: list[str] = field(default_factory=list)

    def take_damage(self, damage: int) -> int:
        """Take damage, return actual damage taken."""
        actual_damage = max(1, damage - self.defense // 2)
        self.health = max(0, self.health - actual_damage)
        return actual_damage

    def heal(self, amount: int) -> int:
        """Heal character, return actual healing."""
        old_health = self.health
        self.health = min(self.max_health, self.health + amount)
        return self.health - old_health

    def is_alive(self) -> bool:
        """Check if character is alive."""
        return self.health > 0

    def add_item(self, item_name: str) -> None:
        """Add item to inventory."""
        self.inventory.append(item_name)

    def remove_item(self, item_name: str) -> bool:
        """Remove item from inventory."""
        if item_name in self.inventory:
            self.inventory.remove(item_name)
            return True
        return False

    def has_item(self, item_name: str) -> bool:
        """Check if item is in inventory."""
        return item_name in self.inventory

    def __str__(self) -> str:
        return f"{self.name} (HP: {self.health}/{self.max_health}, ATK: {self.attack}, DEF: {self.defense})"
