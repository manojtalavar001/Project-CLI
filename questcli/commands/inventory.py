"""Display character inventory."""

import argparse
from questcli.commands.init_world import get_engine, load_current_game


def handle(args: argparse.Namespace) -> None:
    """Handle inventory command."""
    load_current_game()
    
    engine = get_engine()

    if not engine.hero:
        print("✗ No character. Create a character first.")
        return

    hero = engine.hero
    print(f"\n═══ Inventory ({len(hero.inventory)} items) ═══\n")

    if not hero.inventory:
        print("Your inventory is empty.\n")
    else:
        for i, item in enumerate(hero.inventory, 1):
            print(f"  {i}. {item}")
        print()
