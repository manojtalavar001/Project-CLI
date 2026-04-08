"""Path utilities."""

from pathlib import Path


def get_project_root() -> Path:
    """Get the project root directory."""
    return Path(__file__).parent.parent


def get_configs_dir() -> Path:
    """Get the configs directory."""
    return get_project_root() / "configs"


def get_saves_dir() -> Path:
    """Get the saves directory."""
    return get_project_root() / "saves"


def ensure_dir_exists(path: Path) -> Path:
    """Ensure directory exists and return path."""
    path.mkdir(parents=True, exist_ok=True)
    return path
