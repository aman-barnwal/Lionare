"""Regression metrics for one or multiple forecast horizons."""
from __future__ import annotations

import numpy as np


def regression_metrics(y_true: object, y_pred: object) -> dict[str, object]:
    actual = np.asarray(y_true, dtype=np.float64)
    predicted = np.asarray(y_pred, dtype=np.float64)
    if actual.ndim == 1:
        actual = actual.reshape(-1, 1)
    if predicted.ndim == 1:
        predicted = predicted.reshape(-1, 1)
    if actual.ndim != 2 or predicted.shape != actual.shape or actual.shape[0] < 1:
        raise ValueError("y_true and y_pred must be non-empty arrays with identical 1D/2D shapes")
    if not np.isfinite(actual).all() or not np.isfinite(predicted).all():
        raise ValueError("targets and predictions must contain only finite values")

    per_horizon: list[dict[str, float | None]] = []
    for column in range(actual.shape[1]):
        truth = actual[:, column]
        estimate = predicted[:, column]
        residual = truth - estimate
        denominator = float(np.sum((truth - truth.mean()) ** 2))
        r2 = 1.0 - float(np.sum(residual ** 2)) / denominator if denominator > 0 else None
        per_horizon.append({
            "mae": float(np.mean(np.abs(residual))),
            "rmse": float(np.sqrt(np.mean(residual ** 2))),
            "r2": float(r2) if r2 is not None else None,
        })

    valid_r2 = [item["r2"] for item in per_horizon if item["r2"] is not None]
    return {
        "n_samples": int(actual.shape[0]),
        "n_horizons": int(actual.shape[1]),
        "per_horizon": per_horizon,
        "macro_mae": float(np.mean([item["mae"] for item in per_horizon])),
        "macro_rmse": float(np.mean([item["rmse"] for item in per_horizon])),
        "macro_r2": float(np.mean(valid_r2)) if valid_r2 else None,
    }
