"""Feature standardization fitted only on the training partition."""
from __future__ import annotations

import numpy as np


class Standardizer:
    """Column-wise z-score scaler; zero-variance columns use scale 1."""

    def __init__(self) -> None:
        self.mean_: np.ndarray | None = None
        self.scale_: np.ndarray | None = None

    @staticmethod
    def _matrix(features: object) -> np.ndarray:
        values = np.asarray(features, dtype=np.float64)
        if values.ndim != 2 or values.shape[0] < 1 or values.shape[1] < 1:
            raise ValueError("features must be a non-empty 2D matrix")
        if not np.isfinite(values).all():
            raise ValueError("features must contain only finite values")
        return values

    def fit(self, features: object) -> "Standardizer":
        values = self._matrix(features)
        self.mean_ = values.mean(axis=0)
        scale = values.std(axis=0)
        self.scale_ = np.where(scale > 0.0, scale, 1.0)
        return self

    def transform(self, features: object) -> np.ndarray:
        if self.mean_ is None or self.scale_ is None:
            raise RuntimeError("Standardizer must be fitted before transform")
        values = self._matrix(features)
        if values.shape[1] != self.mean_.shape[0]:
            raise ValueError("feature count does not match fitted Standardizer")
        return (values - self.mean_) / self.scale_

    def fit_transform(self, features: object) -> np.ndarray:
        return self.fit(features).transform(features)

    def to_dict(self) -> dict[str, list[float]]:
        if self.mean_ is None or self.scale_ is None:
            raise RuntimeError("Standardizer has not been fitted")
        return {"mean": self.mean_.tolist(), "scale": self.scale_.tolist()}

    @classmethod
    def from_dict(cls, payload: dict[str, list[float]]) -> "Standardizer":
        scaler = cls()
        scaler.mean_ = np.asarray(payload["mean"], dtype=np.float64)
        scaler.scale_ = np.asarray(payload["scale"], dtype=np.float64)
        if scaler.mean_.ndim != 1 or scaler.scale_.shape != scaler.mean_.shape:
            raise ValueError("invalid Standardizer state")
        if not np.isfinite(scaler.mean_).all() or not np.isfinite(scaler.scale_).all() or np.any(scaler.scale_ <= 0):
            raise ValueError("invalid Standardizer state")
        return scaler
