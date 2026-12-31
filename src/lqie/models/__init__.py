"""LQIE forecasting and machine-learning models.

Torch-backed models are loaded lazily so that non-ML
workloads do not need to initialize PyTorch.
"""

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .forecast_mlp import MultiHorizonMLP


def __getattr__(name: str) -> Any:
    if name == "MultiHorizonMLP":
        from .forecast_mlp import MultiHorizonMLP
        return MultiHorizonMLP

    raise AttributeError(
        f"module {__name__!r} has no attribute {name!r}"
    )


def __dir__() -> list[str]:
    return sorted(set(globals()) | {"MultiHorizonMLP"})


__all__ = ["MultiHorizonMLP"]
