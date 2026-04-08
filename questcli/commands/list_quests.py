"""List available quests."""

import argparse
from questcli.commands.init_world import get_engine, load_current_game


def handle(args: argparse.Namespace) -> None:
    """Handle list-quests command."""
    load_current_game()
    
    engine = get_engine()

    if not engine.is_world_initialized():
        print("✗ World not initialized. Use init-world command first.")
        return

    quests = engine.list_quests()

    if not quests:
        print("✗ No quests available.")
        return

    print(f"\n═══ Available Quests ({len(quests)}) ═══\n")
    for quest in quests:
        status_symbol = "○" if quest.status.value == "not_started" else "◐" if quest.status.value == "in_progress" else "✓" if quest.status.value == "completed" else "✗"
        print(f"{status_symbol} [{quest.quest_id}] {quest.name}")
        print(f"   {quest.description}")
        if quest.reward_gold > 0 or quest.reward_items:
            print(f"   Reward: {quest.reward_gold} gold", end="")
            if quest.reward_items:
                print(f", items: {', '.join(quest.reward_items)}", end="")
            print()
        print()
