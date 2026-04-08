"""Battle engine for managing combat."""

from questcli.domain.character import Character
from questcli.domain.result import BattleResult as BattleResultModel
from questcli.engine.action_strategies import AttackStrategy
import random


class BattleEngine:
    """Manages turn-based battles between characters."""

    def __init__(self):
        self.battle_history = []

    def battle(self, hero: Character, enemy: Character) -> BattleResultModel:
        """
        Execute a battle between hero and enemy.

        Returns:
            BattleResult with outcome and statistics
        """
        total_damage_dealt = 0
        total_damage_taken = 0
        attack_strategy = AttackStrategy()

        # Simple AI: enemies always attack back
        round_num = 0
        max_rounds = 50  # Prevent infinite loops

        while hero.is_alive() and enemy.is_alive() and round_num < max_rounds:
            round_num += 1

            # Hero attacks
            hero_result = attack_strategy.execute(hero, enemy)
            total_damage_dealt += hero_result.damage

            if not enemy.is_alive():
                break

            # Enemy attacks back (simple AI)
            enemy_result = attack_strategy.execute(enemy, hero)
            total_damage_taken += enemy_result.damage

        # Determine outcome
        victory = hero.is_alive() and not enemy.is_alive()
        message = f"Battle ended after {round_num} rounds. "
        if victory:
            message += f"{hero.name} defeated {enemy.name}!"
            # Grant rewards
            rewards = {
                "gold": random.randint(10, 50),
                "experience": random.randint(10, 30),
            }
        else:
            message += f"{hero.name} was defeated by {enemy.name}!"
            rewards = {}

        result = BattleResultModel(
            victory=victory,
            damage_dealt=total_damage_dealt,
            damage_taken=total_damage_taken,
            message=message,
            rewards=rewards
        )

        self.battle_history.append(result)
        return result

    def get_history(self) -> list[BattleResultModel]:
        """Get all battle history."""
        return self.battle_history
