"""Initialize the game world from config."""

import argparse
from pathlib import Path
from questcli.config.loader import load_world_config
from questcli.engine.game_engine import GameEngine
from questcli.domain.quest import Quest
from questcli.persistence.json_repository import JsonRepository

# Global game engine
_game_engine = GameEngine()


def get_engine() -> GameEngine:
    """Get the global game engine."""
    return _game_engine


def load_current_game() -> None:
    """Load the current game state if it exists."""
    save_dir = Path("saves")
    if save_dir.exists():
        saves = list(save_dir.glob("current.json"))
        if saves:
            latest_save = saves[0]  # current.json
            try:
                repo = JsonRepository("saves")
                hero, quests, battle_history, world_initialized = repo.load_game("current")
                if hero:
                    _game_engine.set_hero(hero)
                for quest in quests.values():
                    _game_engine.add_quest(quest)
                _game_engine.battle_history = battle_history
                _game_engine.world_initialized = world_initialized
                
                # Recreate quest runner if there's an active quest
                active_quest = next((q for q in quests.values() if q.status.value == "in_progress"), None)
                if active_quest and hero:
                    from questcli.engine.quest_runner import QuestRunner
                    from questcli.factories.enemy_factory import EnemyFactory
                    _game_engine.current_quest_runner = QuestRunner(hero, active_quest)
                    if active_quest.enemy_type:
                        enemy = EnemyFactory.create(active_quest.enemy_type)
                        _game_engine.current_quest_runner.set_current_enemy(enemy)
            except Exception:
                pass  # Ignore load errors


def save_current_game() -> None:
    """Save the current game state."""
    repo = JsonRepository("saves")
    repo.save_game("current", _game_engine.hero, _game_engine.quests, _game_engine.battle_history)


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
                enemy_type=quest_config.enemy,
            )
            _game_engine.add_quest(quest)

        print(f"✓ World initialized: {config.world_name}")
        print(f"  Loaded {len(config.quests)} quests")
        
        # Save the world state
        save_current_game()
    except FileNotFoundError as e:
        print(f"✗ Error: {e}")
    except ValueError as e:
        print(f"✗ Config error: {e}")
