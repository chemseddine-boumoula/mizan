# Owner: BE
"""Water allocation optimization API endpoint stubs."""

from typing import Any


async def list_allocations() -> list[dict[str, Any]]:
    """List computed water allocation plans."""
    ...


async def optimize_allocation(payload: dict[str, Any]) -> dict[str, Any]:
    """Compute an optimal water allocation plan across competing sectors."""
    ...
