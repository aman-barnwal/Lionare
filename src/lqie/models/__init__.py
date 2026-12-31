"""LQIE forecasting models and research baselines.

Torch-backed models are imported lazily so non-ML workloads do not
need to initialize PyTorch.
"""
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .baselines import forecast_annual_metric
    from .forecasting import MultiHorizonMLP


def __getattr__(name: str) -> Any:
    if name == "MultiHorizonMLP":
        from .forecasting import MultiHorizonMLP
        return MultiHorizonMLP
    if name == "forecast_annual_metric":
        from .baselines import forecast_annual_metric
        return forecast_annual_metric
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


def __dir__() -> list[str]:
    return sorted(set(globals()) | {"MultiHorizonMLP", "forecast_annual_metric"})


__all__ = ["MultiHorizonMLP", "forecast_annual_metric"]
