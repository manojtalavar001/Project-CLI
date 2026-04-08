"""Demo script showing QuestCLI functionality."""

from questcli.config.loader import load_world_config
from questcli.domain.quest import Quest
from questcli.engine.game_engine import GameEngine
from questcli.factories.hero_factory import HeroFactory
from questcli.factories.enemy_factory import EnemyFactory

def main():
    """Run a demo of QuestCLI."""
    print("\n" + "="*70)
    print(" "*15 + "QUESTCLI DEMO - The Quest Runner")
    print("="*70 + "\n")

    # Initialize game engine
    engine = GameEngine()

    # Step 1: Load and initialize world
    print("STEP 1: Initialize the World")
    print("-" * 70)
    config = load_world_config("questcli/configs/world.yaml")
    engine.initialize_world(config)

    for quest_config in config.quests:
        quest = Quest(
            quest_id=quest_config.quest_id,
            name=quest_config.name,
            description=quest_config.description,
            steps=quest_config.steps,
            reward_gold=quest_config.reward.gold if quest_config.reward else 0,
            reward_items=quest_config.reward.items if quest_config.reward else [],
        )
        engine.add_quest(quest)

    print(f"✓ World initialized: {config.world_name}")
    print(f"  - Loaded {len(config.quests)} quests")
    print(f"  - Available hero classes: {', '.join(config.heroes.keys())}")

    # Step 2: Create hero
    print("\n\nSTEP 2: Create Character")
    print("-" * 70)
    hero = HeroFactory.create("knight", "Arin")
    engine.set_hero(hero)
    print(f"✓ Character created:")
    print(f"  - Name: {hero.name}")
    print(f"  - Class: {hero.get_class_name().upper()}")
    print(f"  - Health: {hero.health}/{hero.max_health}")
    print(f"  - Attack: {hero.attack}, Defense: {hero.defense}")

    # Step 3: Show character
    print("\n\nSTEP 3: Character Information")
    print("-" * 70)
    print(f"Name: {hero.name}")
    print(f"Class: {hero.get_class_name().upper()}")
    print(f"Health: {hero.health}/{hero.max_health}")
    print(f"Attack: {hero.attack}")
    print(f"Defense: {hero.defense}")
    print(f"Gold: {hero.gold}")
    print(f"Inventory: {', '.join(hero.inventory) if hero.inventory else 'Empty'}")

    # Step 4: List quests
    print("\n\nSTEP 4: Available Quests")
    print("-" * 70)
    for quest in engine.list_quests():
        print(f"  ○ [{quest.quest_id}] {quest.name}")
        print(f"     {quest.description}")

    # Step 5: Start a quest
    print("\n\nSTEP 5: Start Quest - Forest Cleanup")
    print("-" * 70)
    result = engine.start_quest("forest_cleanup")
    print(result)

    # Setup enemy for the quest
    quest = engine.get_quest("forest_cleanup")
    enemy = EnemyFactory.create("goblin")
    engine.current_quest_runner.set_current_enemy(enemy)
    print(f"\n✓ Enemy encountered: {enemy}")

    # Step 6: Take actions
    print("\n\nSTEP 6: Combat Actions")
    print("-" * 70)

    actions = [
        ("explore", "Explore the forest for items"),
        ("attack", "Attack the goblin"),
        ("attack", "Attack the goblin again"),
        ("attack", "Final attack"),
    ]

    for action, description in actions:
        print(f"\n→ {description}...")
        result = engine.take_action(action)
        print(f"  {result.message}")
        if result.items_gained:
            print(f"  ✓ Items gained: {', '.join(result.items_gained)}")

    # Step 7: Show quest status
    print("\n\nSTEP 7: Quest Status")
    print("-" * 70)
    status = engine.get_active_quest_status()
    print(status)

    # Step 8: Show inventory
    print("\n\nSTEP 8: Character Inventory")
    print("-" * 70)
    if hero.inventory:
        for i, item in enumerate(hero.inventory, 1):
            print(f"  {i}. {item}")
    else:
        print("  (Empty)")

    # Step 9: Save game
    print("\n\nSTEP 9: Save Progress")
    print("-" * 70)
    from questcli.persistence.json_repository import JsonRepository
    from questcli.utils.time_utils import get_short_timestamp

    repo = JsonRepository("saves")
    filename = f"demo_save_{get_short_timestamp()}"
    repo.save_game(filename, hero, engine.quests)
    print(f"✓ Game saved as: {filename}")

    # Step 10: Load game
    print("\n\nSTEP 10: Load Progress")
    print("-" * 70)
    loaded_hero, loaded_quests = repo.load_game(filename)
    print(f"✓ Game loaded successfully:")
    print(f"  - Character: {loaded_hero.name} ({loaded_hero.get_class_name().upper()})")
    print(f"  - Health: {loaded_hero.health}/{loaded_hero.max_health}")
    print(f"  - Gold: {loaded_hero.gold}")
    print(f"  - Inventory: {', '.join(loaded_hero.inventory)}")
    print(f"  - Quests: {len(loaded_quests)}")

    print("\n" + "="*70)
    print(" "*20 + "DEMO COMPLETE!")
    print("="*70 + "\n")


if __name__ == "__main__":
    main()
