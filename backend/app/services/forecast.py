# Owner: AI
"""Time-series inflow and demand forecasting service stubs."""

from typing import Any


def forecast_inflow(reservoir_id: str, horizon_days: int = 14) -> list[dict[str, Any]]:
    """Forecast daily reservoir inflow over the requested horizon."""
    ...


def forecast_demand(region_id: str, horizon_days: int = 14) -> list[dict[str, Any]]:
    """Forecast daily regional water demand over the requested horizon."""
    ...
