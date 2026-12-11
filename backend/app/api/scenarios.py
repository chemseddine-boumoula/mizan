# Owner: BE
"""What-if scenario simulation API endpoint stubs."""

from typing import Any


async def list_scenarios() -> list[dict[str, Any]]:
    """List saved drought and leak simulation scenarios."""
    ...


async def run_scenario(payload: dict[str, Any]) -> dict[str, Any]:
    """Execute a leak or drought scenario simulation."""
    ...
