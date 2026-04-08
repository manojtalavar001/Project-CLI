"""Display current quest status."""

import argparse
from questcli.commands.init_world import get_engine, load_current_game


def handle(args: argparse.Namespace) -> None:
    """Handle quest-status command."""
    load_current_game()
    
    engine = get_engine()

    if not engine.current_quest_runner:
        print("✗ No active quest.")
        return

    status = engine.get_active_quest_status()
    print(f"\n{status}\n")
