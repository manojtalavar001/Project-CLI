"""Load a previously saved game."""

import argparse
from pathlib import Path
from questcli.commands.init_world import get_engine
from questcli.persistence.json_repository import JsonRepository


def handle(args: argparse.Namespace) -> None:
    """Handle load-game command."""
    save_dir = Path("saves")

    if not save_dir.exists():
        print("✗ No save files found.")
        return

    # List available saves
    saves = list(save_dir.glob("*.json"))
    if not saves:
        print("✗ No save files found.")
        return

    print("Available saves:")
    for i, save_file in enumerate(saves, 1):
        print(f"  {i}. {save_file.stem}")

    # For now, load the most recent
    if saves:
        latest_save = sorted(saves)[-1]
        try:
            repo = JsonRepository("saves")
            hero, quests = repo.load_game(latest_save.stem)

            engine = get_engine()
            engine.set_hero(hero)
            for quest_id, quest in quests.items():
                engine.add_quest(quest)

            print(f"\n✓ Game loaded: {latest_save.stem}")
            print(f"  Character: {hero.name} ({hero.get_class_name().upper()})")
            print(f"  HP: {hero.health}/{hero.max_health}")
            print(f"  Quests: {len(quests)}\n")
        except Exception as e:
            print(f"✗ Error loading game: {e}")
