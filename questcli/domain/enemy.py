"""Enemy domain model with class hierarchy."""

from questcli.domain.character import Character


class Enemy(Character):
    """Base enemy class."""
    def __init__(self, name: str, health: int, attack: int, defense: int = 2):
        super().__init__(
            name=name,
            health=health,
            max_health=health,
            attack=attack,
            defense=defense
        )


class Goblin(Enemy):
    """Goblin enemy - weak."""
    def __init__(self):
        super().__init__(
            name="Goblin",
            health=40,
            attack=8,
            defense=2
        )


class Giant(Enemy):
    """Giant enemy - strong."""
    def __init__(self):
        super().__init__(
            name="Giant",
            health=100,
            attack=18,
            defense=5
        )


class Dragon(Enemy):
    """Dragon enemy - very strong."""
    def __init__(self):
        super().__init__(
            name="Dragon",
            health=150,
            attack=25,
            defense=8
        )
