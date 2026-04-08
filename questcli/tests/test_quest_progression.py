"""Tests for quest progression."""

import pytest
from questcli.domain.quest import Quest
from questcli.domain.enums import QuestStatus
from questcli.engine.quest_runner import QuestRunner
from questcli.domain.hero import Knight
from questcli.domain.enemy import Goblin


class TestQuestProgression:
    """Tests for quest progression."""

    def test_quest_starts_in_progress(self):
        """Test that quest starts with IN_PROGRESS status."""
        quest = Quest(
            quest_id="test_quest",
            name="Test Quest",
            description="A test quest",
            steps=["Step 1", "Step 2"],
        )

        quest.start()
        assert quest.status == QuestStatus.IN_PROGRESS
        assert quest.current_step == 0

    def test_quest_advances_steps(self):
        """Test that quest advances through steps."""
        quest = Quest(
            quest_id="test_quest",
            name="Test Quest",
            description="A test quest",
            steps=["Step 1", "Step 2", "Step 3"],
        )

        quest.start()
        assert quest.current_step == 0

        quest.advance_step()
        assert quest.current_step == 1

        quest.advance_step()
        assert quest.current_step == 2

    def test_quest_completes_on_final_step(self):
        """Test that quest completes after final step."""
        quest = Quest(
            quest_id="test_quest",
            name="Test Quest",
            description="A test quest",
            steps=["Step 1", "Step 2"],
        )

        quest.start()
        quest.advance_step()
        quest.advance_step()

        assert quest.status == QuestStatus.COMPLETED


class TestQuestRunner:
    """Tests for quest runner."""

    def test_quest_runner_starts_quest(self):
        """Test that quest runner starts quest."""
        hero = Knight("Test Hero")
        quest = Quest(
            quest_id="test",
            name="Test",
            description="Test quest",
            steps=["Step 1"],
        )

        runner = QuestRunner(hero, quest)
        result = runner.start()

        assert quest.is_active()
        assert "Test" in result

    def test_quest_runner_performs_actions(self):
        """Test that quest runner can perform actions."""
        hero = Knight("Test Hero")
        quest = Quest(
            quest_id="test",
            name="Test",
            description="Test quest",
            steps=["Step 1"],
        )

        runner = QuestRunner(hero, quest)
        runner.start()

        result = runner.take_action("explore")
        assert result.success
        assert len(hero.inventory) > 0
