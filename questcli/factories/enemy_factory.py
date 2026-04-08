"""Enemy factory for creating enemy instances."""

from questcli.domain.enemy import Enemy, Goblin, Giant, Dragon


class EnemyFactory:
    """Factory for creating enemy instances based on enemy type."""

    @staticmethod
    def create(enemy_type: str) -> Enemy:
        """
        Create an enemy instance.

        Args:
            enemy_type: Enemy type name (goblin, giant, dragon)

        Returns:
            Enemy instance

        Raises:
            ValueError: If enemy_type is invalid
        """
        type_lower = enemy_type.lower()

        if type_lower == "goblin":
            return Goblin()
        elif type_lower == "giant":
            return Giant()
        elif type_lower == "dragon":
            return Dragon()
        else:
            raise ValueError(
                f"Unknown enemy type: {enemy_type}. "
                f"Valid options: goblin, giant, dragon"
            )

    @staticmethod
    def get_available_types() -> list[str]:
        """Get list of available enemy types."""
        return ["goblin", "giant", "dragon"]
