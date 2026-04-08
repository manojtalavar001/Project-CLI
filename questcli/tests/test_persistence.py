"""Tests for persistence and save/load."""

import pytest
import json
import tempfile
from pathlib import Path
from questcli.persistence.json_repository import JsonRepository
from questcli.domain.hero import Knight, Wizard
from questcli.domain.quest import Quest
from questcli.domain.enums import QuestStatus


class TestJsonRepository:
    """Tests for JSON repository."""

    def test_save_and_load_game(self):
        """Test saving and loading game state."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repo = JsonRepository(tmpdir)

            # Create hero and quests
            hero = Knight("Aragorn")
            hero.health = 100
            hero.gold = 50
            hero.add_item("herb")

            quests = {
                "test_quest": Quest(
                    quest_id="test_quest",
                    name="Test Quest",
                    description="A test",
                    steps=["Step 1"],
                    status=QuestStatus.IN_PROGRESS,
                )
            }

            # Save
            repo.save_game("test_save", hero, quests)

            # Load
            loaded_hero, loaded_quests = repo.load_game("test_save")

            assert loaded_hero.name == "Aragorn"
            assert loaded_hero.health == 100
            assert loaded_hero.gold == 50
            assert "herb" in loaded_hero.inventory
            assert "test_quest" in loaded_quests
            assert loaded_quests["test_quest"].status == QuestStatus.IN_PROGRESS

    def test_save_file_exists(self):
        """Test that save file is created."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repo = JsonRepository(tmpdir)
            hero = Knight("Test")
            quests = {}

            repo.save_game("test", hero, quests)

            save_path = Path(tmpdir) / "test.json"
            assert save_path.exists()

    def test_load_nonexistent_file_raises_error(self):
        """Test that loading nonexistent file raises error."""
        with tempfile.TemporaryDirectory() as tmpdir:
            repo = JsonRepository(tmpdir)

            with pytest.raises(FileNotFoundError):
                repo.load_game("nonexistent")
