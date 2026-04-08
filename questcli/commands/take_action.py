"""Take an action during a quest."""

import argparse
from questcli.commands.init_world import get_engine


def handle(args: argparse.Namespace) -> None:
    """Handle take-action command."""
    action = args.action
    engine = get_engine()

    try:
        result = engine.take_action(action)
        print(f"\n{result.message}")
        if result.items_gained:
            print(f"Items gained: {', '.join(result.items_gained)}")
        print()
    except RuntimeError as e:
        print(f"✗ Error: {e}")
