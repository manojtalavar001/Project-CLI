"""Display battle history."""

import argparse
from questcli.commands.init_world import get_engine, load_current_game


def handle(args: argparse.Namespace) -> None:
    """Handle battle-history command."""
    load_current_game()
    
    engine = get_engine()
    
    history = engine.get_battle_history()
    
    print("\n═══ Battle History ═══\n")
    if not history:
        print("No battles recorded yet.\n")
    else:
        for i, battle in enumerate(history, 1):
            print(f"{i}. {battle}")
        print()
