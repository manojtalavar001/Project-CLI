"""Quest runner for managing quest progression."""

from questcli.domain.quest import Quest
from questcli.domain.character import Character
from questcli.engine.action_strategies import (
    ActionStrategy,
    AttackStrategy,
    DefendStrategy,
    HealStrategy,
    ExploreStrategy,
)
from questcli.domain.result import ActionResult


class QuestRunner:
    """Manages quest progression and actions."""

    def __init__(self, hero: Character, quest: Quest):
        self.hero = hero
        self.quest = quest
        self.current_enemy = None

    def start(self) -> str:
        """Start the quest."""
        self.quest.start()
        return f"Quest '{self.quest.name}' started!\n{self.quest.description}\nFirst step: {self.quest.current_step_description()}"

    def take_action(self, action: str) -> ActionResult:
        """Take an action during the quest."""
        if not self.quest.is_active():
            return ActionResult(
                False,
                "Quest is not active. Start a quest first with start-quest command."
            )

        strategy = self._get_strategy(action)
        if not strategy:
            return ActionResult(False, f"Unknown action: {action}")

        # Get target if needed
        target = self.current_enemy if action == "attack" else None
        result = strategy.execute(self.hero, target)

        # Handle action outcomes
        if action == "attack" and self.current_enemy and not self.current_enemy.is_alive():
            result.message += "\nQuest step completed!"
            self.quest.advance_step()

            if self.quest.status.value != "completed":
                result.message += f"\nNext step: {self.quest.current_step_description()}"

        return result

    def _get_strategy(self, action: str) -> ActionStrategy:
        """Get strategy for action name."""
        strategies = {
            "attack": AttackStrategy(),
            "defend": DefendStrategy(),
            "heal": HealStrategy(),
            "explore": ExploreStrategy(),
        }
        return strategies.get(action.lower())

    def set_current_enemy(self, enemy: Character) -> None:
        """Set the current enemy."""
        self.current_enemy = enemy

    def get_status(self) -> str:
        """Get current quest status."""
        status = f"Quest: {self.quest.name}\n"
        status += f"Status: {self.quest.status.value}\n"
        status += f"Step {self.quest.current_step + 1}/{len(self.quest.steps)}: {self.quest.current_step_description()}\n"
        status += f"Hero HP: {self.hero.health}/{self.hero.max_health}\n"

        if self.current_enemy:
            status += f"Current Enemy: {self.current_enemy.name}\n"
            status += f"Enemy HP: {self.current_enemy.health}/{self.current_enemy.max_health}\n"

        return status
