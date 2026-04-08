"""Hero factory for creating hero instances."""

from questcli.domain.hero import Hero, Knight, Wizard, Musketeer
from questcli.domain.enums import HeroClass


class HeroFactory:
    """Factory for creating hero instances based on class type."""

    @staticmethod
    def create(hero_class: str, name: str) -> Hero:
        """
        Create a hero instance.

        Args:
            hero_class: Hero class name (knight, wizard, musketeer)
            name: Character name

        Returns:
            Hero instance

        Raises:
            ValueError: If hero_class is invalid
        """
        class_lower = hero_class.lower()

        if class_lower == HeroClass.KNIGHT.value:
            return Knight(name)
        elif class_lower == HeroClass.WIZARD.value:
            return Wizard(name)
        elif class_lower == HeroClass.MUSKETEER.value:
            return Musketeer(name)
        else:
            raise ValueError(
                f"Unknown hero class: {hero_class}. "
                f"Valid options: {', '.join([c.value for c in HeroClass])}"
            )

    @staticmethod
    def get_available_classes() -> list[str]:
        """Get list of available hero classes."""
        return [c.value for c in HeroClass]
