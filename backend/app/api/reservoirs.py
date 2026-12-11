# Owner: BE
"""Reservoir API endpoint stubs."""

from typing import Any


async def list_reservoirs() -> list[dict[str, Any]]:
    """List all monitored water reservoirs and current storage levels."""
    ...


async def get_reservoir(reservoir_id: str) -> dict[str, Any]:
    """Retrieve detailed metrics for a single reservoir."""
    ...
