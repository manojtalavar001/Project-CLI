"""Time utilities."""

from datetime import datetime


def get_timestamp() -> str:
    """Get current timestamp as string."""
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def get_short_timestamp() -> str:
    """Get current timestamp in short format."""
    return datetime.now().strftime("%Y%m%d_%H%M%S")
