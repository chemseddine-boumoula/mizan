# Owner: BE
"""Water demand API endpoint stubs."""

from typing import Any


async def list_demand(region_id: str | None = None) -> list[dict[str, Any]]:
    """Return current and historical water demand by sector and region."""
    ...


async def submit_demand_projection(payload: dict[str, Any]) -> dict[str, Any]:
    """Compute water demand projection from input parameters."""
    ...
