"""Tests for hero and enemy factories."""

import pytest
from questcli.factories.hero_factory import HeroFactory
from questcli.factories.enemy_factory import EnemyFactory
from questcli.domain.hero import Knight, Wizard, Musketeer
from questcli.domain.enemy import Goblin, Giant, Dragon


class TestHeroFactory:
    """Tests for HeroFactory."""

    def test_create_knight(self):
        """Test creating a knight."""
        hero = HeroFactory.create("knight", "Aragorn")
        assert isinstance(hero, Knight)
        assert hero.name == "Aragorn"
        assert hero.health == 120
        assert hero.max_health == 120
        assert hero.attack == 20

    def test_create_wizard(self):
        """Test creating a wizard."""
        hero = HeroFactory.create("wizard", "Merlin")
        assert isinstance(hero, Wizard)
        assert hero.name == "Merlin"
        assert hero.health == 80
        assert hero.attack == 25

    def test_create_musketeer(self):
        """Test creating a musketeer."""
        hero = HeroFactory.create("musketeer", "D'Artagnan")
        assert isinstance(hero, Musketeer)
        assert hero.name == "D'Artagnan"
        assert hero.health == 100
        assert hero.attack == 22

    def test_invalid_hero_class(self):
        """Test invalid hero class raises error."""
        with pytest.raises(ValueError):
            HeroFactory.create("invalid", "Test")

    def test_available_classes(self):
        """Test getting available classes."""
        classes = HeroFactory.get_available_classes()
        assert "knight" in classes
        assert "wizard" in classes
        assert "musketeer" in classes


class TestEnemyFactory:
    """Tests for EnemyFactory."""

    def test_create_goblin(self):
        """Test creating a goblin."""
        enemy = EnemyFactory.create("goblin")
        assert isinstance(enemy, Goblin)
        assert enemy.name == "Goblin"
        assert enemy.health == 40
        assert enemy.attack == 8

    def test_create_giant(self):
        """Test creating a giant."""
        enemy = EnemyFactory.create("giant")
        assert isinstance(enemy, Giant)
        assert enemy.name == "Giant"
        assert enemy.health == 100
        assert enemy.attack == 18

    def test_create_dragon(self):
        """Test creating a dragon."""
        enemy = EnemyFactory.create("dragon")
        assert isinstance(enemy, Dragon)
        assert enemy.name == "Dragon"
        assert enemy.health == 150
        assert enemy.attack == 25

    def test_invalid_enemy_type(self):
        """Test invalid enemy type raises error."""
        with pytest.raises(ValueError):
            EnemyFactory.create("invalid")

    def test_available_types(self):
        """Test getting available enemy types."""
        types = EnemyFactory.get_available_types()
        assert "goblin" in types
        assert "giant" in types
        assert "dragon" in types
