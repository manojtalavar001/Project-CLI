"""Take an action during a quest."""

import argparse
from questcli.commands.init_world import get_engine, load_current_game, save_current_game


def handle(args: argparse.Namespace) -> None:
    """Handle take-action command."""
    load_current_game()
    
    action = args.action
    # Map "fight" to "attack" for compatibility
    if action == "fight":
        action = "attack"
    
    engine = get_engine()

    try:
        result = engine.take_action(action)
        print(f"\n{result.message}")
        if result.items_gained:
            print(f"Items gained: {', '.join(result.items_gained)}")
        print()
        
        save_current_game()
    except RuntimeError as e:
        print(f"✗ Error: {e}")
