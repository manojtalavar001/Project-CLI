"""
CLI interface for QuestCLI.

Handles command parsing and routing to appropriate command handlers.
"""

import argparse
import sys
from questcli.commands import (
    init_world,
    create_character,
    show_character,
    list_quests,
    start_quest,
    take_action,
    quest_status,
    inventory,
    save_game,
    load_game,
    battle_history,
)


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog="questcli",
        description="QuestCLI: The Quest Runner - A fantasy quest engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python -m questcli init-world --config configs/world.yaml
  python -m questcli create-character --name Arin --hero-class knight
  python -m questcli show-character
  python -m questcli list-quests
  python -m questcli start-quest --quest-id forest_cleanup
  python -m questcli take-action --action attack
  python -m questcli save-game
  python -m questcli load-game
        """,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # init-world
    init_world_parser = subparsers.add_parser(
        "init-world",
        help="Initialize the game world from a YAML config"
    )
    init_world_parser.add_argument(
        "--config",
        required=True,
        help="Path to the world configuration file (YAML)"
    )
    init_world_parser.set_defaults(func=init_world.handle)

    # create-character
    create_char_parser = subparsers.add_parser(
        "create-character",
        help="Create a new playable character"
    )
    create_char_parser.add_argument(
        "--name",
        required=True,
        help="Character name"
    )
    create_char_parser.add_argument(
        "--hero-class",
        required=True,
        choices=["knight", "wizard", "musketeer"],
        help="Hero class (knight, wizard, musketeer)"
    )
    create_char_parser.set_defaults(func=create_character.handle)

    # show-character
    show_char_parser = subparsers.add_parser(
        "show-character",
        help="Display current character info"
    )
    show_char_parser.set_defaults(func=show_character.handle)

    # list-quests
    list_quests_parser = subparsers.add_parser(
        "list-quests",
        help="List all available quests"
    )
    list_quests_parser.set_defaults(func=list_quests.handle)

    # start-quest
    start_quest_parser = subparsers.add_parser(
        "start-quest",
        help="Start a quest by ID"
    )
    start_quest_parser.add_argument(
        "--quest-id",
        required=True,
        help="Quest ID to start"
    )
    start_quest_parser.set_defaults(func=start_quest.handle)

    # take-action
    take_action_parser = subparsers.add_parser(
        "take-action",
        help="Take an action during a quest"
    )
    take_action_parser.add_argument(
        "--action",
        required=True,
        choices=["attack", "defend", "heal", "explore", "fight"],
        help="Action to take (attack/fight, defend, heal, explore)"
    )
    take_action_parser.set_defaults(func=take_action.handle)

    # quest-status
    quest_status_parser = subparsers.add_parser(
        "quest-status",
        help="Show current quest status"
    )
    quest_status_parser.set_defaults(func=quest_status.handle)

    # inventory
    inventory_parser = subparsers.add_parser(
        "inventory",
        help="Show character inventory"
    )
    inventory_parser.set_defaults(func=inventory.handle)

    # save-game
    save_game_parser = subparsers.add_parser(
        "save-game",
        help="Save current game state"
    )
    save_game_parser.set_defaults(func=save_game.handle)

    # load-game
    load_game_parser = subparsers.add_parser(
        "load-game",
        help="Load previously saved game"
    )
    load_game_parser.set_defaults(func=load_game.handle)

    # battle-history
    battle_history_parser = subparsers.add_parser(
        "battle-history",
        help="Display battle history"
    )
    battle_history_parser.set_defaults(func=battle_history.handle)

    return parser


def main():
    """Main entry point for the CLI."""
    parser = create_parser()
    args = parser.parse_args()

    # If no command provided, show help
    if not args.command:
        parser.print_help()
        sys.exit(0)

    # Execute the command handler
    try:
        args.func(args)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
