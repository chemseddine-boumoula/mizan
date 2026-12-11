# Owner: BE
"""Application configuration stubs for MIZAN."""

from typing import Any


class Settings:
    """Application settings loaded from environment variables."""

    def __init__(self, **kwargs: Any) -> None:
        """Initialize application settings."""
        ...


def get_settings() -> Settings:
    """Return cached application settings instance."""
    ...
