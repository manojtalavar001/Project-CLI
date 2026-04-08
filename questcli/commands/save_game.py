"""Save current game state."""

import argparse
from questcli.commands.init_world import get_engine
from questcli.persistence.json_repository import JsonRepository
from questcli.utils.time_utils import get_short_timestamp


def handle(args: argparse.Namespace) -> None:
    """Handle save-game command."""
    engine = get_engine()

    if not engine.hero:
        print("✗ No character to save.")
        return

    try:
        repo = JsonRepository("saves")
        filename = f"save_{get_short_timestamp()}"
        repo.save_game(filename, engine.hero, engine.quests)
        print(f"✓ Game saved: {filename}")
    except Exception as e:
        print(f"✗ Error saving game: {e}")
