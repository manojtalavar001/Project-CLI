"""Hero domain model with class hierarchy."""

from questcli.domain.character import Character
from questcli.domain.enums import HeroClass


class Hero(Character):
    """Base hero class."""
    def __init__(self, name: str, hero_class: HeroClass):
        self.hero_class = hero_class
        # Default stats - will be overridden in subclasses
        super().__init__(
            name=name,
            health=100,
            max_health=100,
            attack=15,
            defense=5
        )

    def get_class_name(self) -> str:
        """Get hero class name."""
        return self.hero_class.value


class Knight(Hero):
    """Knight hero - high health, balanced attack."""
    def __init__(self, name: str):
        super().__init__(name, HeroClass.KNIGHT)
        self.health = 120
        self.max_health = 120
        self.attack = 20
        self.defense = 8


class Wizard(Hero):
    """Wizard hero - lower health, stronger magic attack."""
    def __init__(self, name: str):
        super().__init__(name, HeroClass.WIZARD)
        self.health = 80
        self.max_health = 80
        self.attack = 25  # Stronger magic attack
        self.defense = 3


class Musketeer(Hero):
    """Musketeer hero - balanced health, higher agility."""
    def __init__(self, name: str):
        super().__init__(name, HeroClass.MUSKETEER)
        self.health = 100
        self.max_health = 100
        self.attack = 22
        self.defense = 5
