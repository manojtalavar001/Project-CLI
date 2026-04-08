"""Quest domain model."""

from dataclasses import dataclass, field
from typing import Optional
from questcli.domain.enums import QuestStatus


@dataclass
class Quest:
    """Represents a quest/mission."""
    quest_id: str
    name: str
    description: str
    steps: list[str] = field(default_factory=list)
    reward_gold: int = 0
    reward_items: list[str] = field(default_factory=list)
    current_step: int = 0
    status: QuestStatus = QuestStatus.NOT_STARTED
    enemy_type: Optional[str] = None

    def start(self) -> None:
        """Start the quest."""
        self.status = QuestStatus.IN_PROGRESS
        self.current_step = 0

    def advance_step(self) -> None:
        """Advance to next quest step."""
        if self.current_step < len(self.steps) - 1:
            self.current_step += 1
        else:
            self.complete()

    def complete(self) -> None:
        """Mark quest as completed."""
        self.status = QuestStatus.COMPLETED

    def fail(self) -> None:
        """Mark quest as failed."""
        self.status = QuestStatus.FAILED

    def current_step_description(self) -> str:
        """Get description of current step."""
        if 0 <= self.current_step < len(self.steps):
            return self.steps[self.current_step]
        return "No active step"

    def is_active(self) -> bool:
        """Check if quest is currently active."""
        return self.status == QuestStatus.IN_PROGRESS
