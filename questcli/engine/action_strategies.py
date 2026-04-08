"""Action strategies for quest and battle actions."""

from abc import ABC, abstractmethod
from questcli.domain.character import Character
from questcli.domain.result import ActionResult
import random


class ActionStrategy(ABC):
    """Base class for action strategies."""

    @abstractmethod
    def execute(self, actor: Character, target: Character = None) -> ActionResult:
        """Execute the action."""
        pass


class AttackStrategy(ActionStrategy):
    """Attack action - deal damage to opponent."""

    def execute(self, actor: Character, target: Character) -> ActionResult:
        """Execute attack."""
        if not target:
            return ActionResult(False, "No target for attack")

        # Calculate damage with some variance
        base_damage = actor.attack
        variance = random.randint(-3, 5)
        total_damage = max(1, base_damage + variance)

        actual_damage = target.take_damage(total_damage)

        message = f"{actor.name} attacks {target.name} for {actual_damage} damage!"
        if not target.is_alive():
            message += f" {target.name} has been defeated!"

        return ActionResult(
            success=True,
            message=message,
            damage=actual_damage
        )


class DefendStrategy(ActionStrategy):
    """Defend action - reduce incoming damage."""

    def execute(self, actor: Character, target: Character = None) -> ActionResult:
        """Execute defend."""
        # Defend temporarily increases defense
        old_defense = actor.defense
        actor.defense = min(actor.defense + 5, 15)

        return ActionResult(
            success=True,
            message=f"{actor.name} takes a defensive stance! Defense increased to {actor.defense}.",
        )


class HealStrategy(ActionStrategy):
    """Heal action - restore health."""

    def execute(self, actor: Character, target: Character = None) -> ActionResult:
        """Execute heal."""
        if actor.health == actor.max_health:
            return ActionResult(
                success=False,
                message=f"{actor.name} is already at full health!",
                healing=0
            )

        # Heal for 20-30 health
        heal_amount = random.randint(20, 30)
        actual_healing = actor.heal(heal_amount)

        return ActionResult(
            success=True,
            message=f"{actor.name} heals for {actual_healing} health! (HP: {actor.health}/{actor.max_health})",
            healing=actual_healing
        )


class ExploreStrategy(ActionStrategy):
    """Explore action - search for items."""

    def execute(self, actor: Character, target: Character = None) -> ActionResult:
        """Execute explore."""
        items = ["herb", "potion", "treasure"]
        found_item = random.choice(items)

        actor.add_item(found_item)

        return ActionResult(
            success=True,
            message=f"{actor.name} explores and finds a {found_item}!",
            items_gained=[found_item]
        )
