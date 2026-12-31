"""Batched prediction and regression evaluation for PyTorch models."""
from __future__ import annotations

import numpy as np
import torch
from torch import nn

from .metrics import regression_metrics


def predict(model: nn.Module, features: object, batch_size: int = 256, device: str | None = None) -> np.ndarray:
    values = np.asarray(features, dtype=np.float32)
    if values.ndim != 2 or values.shape[0] < 1:
        raise ValueError("features must be a non-empty 2D matrix")
    if not np.isfinite(values).all():
        raise ValueError("features must contain only finite values")
    if isinstance(batch_size, bool) or not isinstance(batch_size, int) or batch_size < 1:
        raise ValueError("batch_size must be a positive integer")

    current_device = next(model.parameters()).device
    target_device = torch.device(device) if device is not None else current_device
    model.to(target_device)
    was_training = model.training
    model.eval()
    outputs: list[np.ndarray] = []
    try:
        with torch.no_grad():
            for start in range(0, len(values), batch_size):
                batch = torch.as_tensor(values[start:start + batch_size], dtype=torch.float32, device=target_device)
                prediction = model(batch)
                if prediction.ndim != 2 or not torch.isfinite(prediction).all():
                    raise ValueError("model produced invalid predictions")
                outputs.append(prediction.detach().cpu().numpy())
    finally:
        model.train(was_training)
    return np.concatenate(outputs, axis=0)


def evaluate_mlp(
    model: nn.Module,
    features: object,
    targets: object,
    batch_size: int = 256,
    device: str | None = None,
) -> dict[str, object]:
    predictions = predict(model, features, batch_size=batch_size, device=device)
    return regression_metrics(targets, predictions)
