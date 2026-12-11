# Owner: BE
"""Distribution network API endpoint stubs."""

from typing import Any


async def get_network_topology() -> dict[str, Any]:
    """Return network nodes, pipelines, and GeoJSON geometry."""
    ...


async def get_segment_status(segment_id: str) -> dict[str, Any]:
    """Retrieve operational status and flow metrics for a pipeline segment."""
    ...
