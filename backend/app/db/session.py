# Owner: BE
"""SQLAlchemy engine and session stubs for MIZAN."""

from typing import Any, Iterator


def get_engine() -> Any:
    """Create and return the SQLAlchemy database engine."""
    ...


def get_db() -> Iterator[Any]:
    """Yield a scoped database session for FastAPI dependencies."""
    ...
