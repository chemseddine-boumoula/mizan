# Owner: BE
"""Base repository interface stubs for MIZAN."""

from typing import Any


class BaseRepository:
    """Generic data access repository interface stub."""

    def get_by_id(self, entity_id: str) -> Any:
        """Fetch a single entity by its identifier."""
        ...

    def list_all(self) -> list[Any]:
        """List all entities of this repository type."""
        ...
