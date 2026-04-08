"""Item domain model."""

from dataclasses import dataclass
from questcli.domain.enums import ItemType


@dataclass
class Item:
    """Represents a collectible item."""
    item_type: ItemType
    name: str
    description: str = ""

    def __str__(self) -> str:
        return f"{self.name} ({self.item_type.value})"
