"""Tests for action strategies."""

import pytest
from questcli.engine.action_strategies import (
    AttackStrategy,
    DefendStrategy,
    HealStrategy,
    ExploreStrategy,
)
from questcli.domain.hero import Knight
from questcli.domain.enemy import Goblin


class TestAttackStrategy:
    """Tests for attack strategy."""

    def test_attack_deals_damage(self):
        """Test that attack deals damage to target."""
        attacker = Knight("Test Knight")
        target = Goblin()
        initial_health = target.health

        strategy = AttackStrategy()
        result = strategy.execute(attacker, target)

        assert result.success
        assert result.damage > 0
        assert target.health < initial_health

    def test_attack_kills_weak_enemy(self):
        """Test that repeated attacks can kill enemy."""
        attacker = Knight("Strong Knight")
        target = Goblin()

        strategy = AttackStrategy()
        while target.is_alive():
            strategy.execute(attacker, target)

        assert not target.is_alive()


class TestDefendStrategy:
    """Tests for defend strategy."""

    def test_defend_increases_defense(self):
        """Test that defend increases defense."""
        hero = Knight("Test Knight")
        initial_defense = hero.defense

        strategy = DefendStrategy()
        result = strategy.execute(hero)

        assert result.success
        assert hero.defense > initial_defense


class TestHealStrategy:
    """Tests for heal strategy."""

    def test_heal_restores_health(self):
        """Test that heal restores health."""
        hero = Knight("Test Knight")
        hero.health = 50

        strategy = HealStrategy()
        result = strategy.execute(hero)

        assert result.success
        assert result.healing > 0
        assert hero.health > 50

    def test_cannot_heal_at_full_health(self):
        """Test that healing at full health fails."""
        hero = Knight("Test Knight")
        assert hero.health == hero.max_health

        strategy = HealStrategy()
        result = strategy.execute(hero)

        assert not result.success


class TestExploreStrategy:
    """Tests for explore strategy."""

    def test_explore_finds_item(self):
        """Test that explore finds an item."""
        hero = Knight("Test Knight")
        initial_items = len(hero.inventory)

        strategy = ExploreStrategy()
        result = strategy.execute(hero)

        assert result.success
        assert len(hero.inventory) > initial_items
        assert len(result.items_gained) > 0
