"""Initialize the game world from config."""

import argparse
from questcli.config.loader import load_world_config
from questcli.engine.game_engine import GameEngine
from questcli.domain.quest import Quest

# Global game engine
_game_engine = GameEngine()


def get_engine() -> GameEngine:
    """Get the global game engine."""
    return _game_engine


def handle(args: argparse.Namespace) -> None:
    """Handle init-world command."""
    config_path = args.config
    try:
        config = load_world_config(config_path)
        _game_engine.initialize_world(config)

        # Create quests from config
        for quest_config in config.quests:
            quest = Quest(
                quest_id=quest_config.quest_id,
                name=quest_config.name,
                description=quest_config.description,
                steps=quest_config.steps,
                reward_gold=quest_config.reward.gold if quest_config.reward else 0,
                reward_items=quest_config.reward.items if quest_config.reward else [],
            )
            _game_engine.add_quest(quest)

        print(f"✓ World initialized: {config.world_name}")
        print(f"  Loaded {len(config.quests)} quests")
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
    except ValueError as e:
        print(f"✗ Config error: {e}")
