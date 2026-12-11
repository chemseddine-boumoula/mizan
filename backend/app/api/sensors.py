# Owner: BE
"""IoT sensor ingestion and query API endpoint stubs."""

from typing import Any


async def list_sensors() -> list[dict[str, Any]]:
    """List registered pressure and flow sensors."""
    ...


async def ingest_sensor_reading(payload: dict[str, Any]) -> dict[str, Any]:
    """Ingest a new telemetry reading from a network sensor."""
    ...
