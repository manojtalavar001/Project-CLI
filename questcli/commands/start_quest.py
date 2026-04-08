"""Start a quest."""

import argparse
from questcli.commands.init_world import get_engine, load_current_game, save_current_game
from questcli.factories.enemy_factory import EnemyFactory


def handle(args: argparse.Namespace) -> None:
    """Handle start-quest command."""
    load_current_game()
    
    quest_id = args.quest_id
    engine = get_engine()

    if not engine.hero:
        print("✗ No character. Create a character first.")
        return

    try:
        result = engine.start_quest(quest_id)
        print(f"\n✓ {result}\n")

        # Set up enemy if the quest requires one
        quest = engine.get_quest(quest_id)
        if quest and quest.enemy_type:
            enemy = EnemyFactory.create(quest.enemy_type)
            engine.current_quest_runner.set_current_enemy(enemy)
            print(f"Enemy encountered: {enemy}\n")
        
        save_current_game()
    except (RuntimeError, ValueError) as e:
        print(f"✗ Error: {e}")
