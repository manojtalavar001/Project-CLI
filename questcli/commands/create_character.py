"""Create a new character."""

import argparse
from questcli.factories.hero_factory import HeroFactory
from questcli.commands.init_world import get_engine, load_current_game, save_current_game


def handle(args: argparse.Namespace) -> None:
    """Handle create-character command."""
    load_current_game()
    
    name = args.name
    hero_class = args.hero_class

    try:
        hero = HeroFactory.create(hero_class, name)
        engine = get_engine()
        engine.set_hero(hero)

        print(f"✓ Character created: {hero}")
        print(f"  Name: {hero.name}")
        print(f"  Class: {hero.get_class_name().upper()}")
        print(f"  Health: {hero.health}")
        print(f"  Attack: {hero.attack}")
        print(f"  Defense: {hero.defense}")
        
        save_current_game()
    except ValueError as e:
        print(f"✗ Error: {e}")
