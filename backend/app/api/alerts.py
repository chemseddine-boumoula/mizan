# Owner: BE
"""Anomaly and leak alert API endpoint stubs."""

from typing import Any


async def list_alerts(active_only: bool = True) -> list[dict[str, Any]]:
    """List active or historical leak and drought risk alerts."""
    ...


async def acknowledge_alert(alert_id: str) -> dict[str, Any]:
    """Mark an alert as acknowledged by an operator."""
    ...
