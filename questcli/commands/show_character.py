"""Display current character."""

import argparse
from questcli.commands.init_world import get_engine, load_current_game


def handle(args: argparse.Namespace) -> None:
    """Handle show-character command."""
    load_current_game()
    
    engine = get_engine()

    if not engine.hero:
        print("✗ No character created. Use create-character command first.")
        return

    hero = engine.hero
    print(f"\n═══ {hero.name} ═══")
    print(f"Class: {hero.get_class_name().upper()}")
    print(f"Health: {hero.health}/{hero.max_health}")
    print(f"Attack: {hero.attack}")
    print(f"Defense: {hero.defense}")
    print(f"Experience: {hero.experience}")
    print(f"Gold: {hero.gold}")
    print(f"Inventory ({len(hero.inventory)} items): {', '.join(hero.inventory) if hero.inventory else 'Empty'}")
    print()
