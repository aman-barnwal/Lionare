"""Reproducible supervised training with validation-based early stopping."""
from __future__ import annotations

from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import numpy as np
import torch
from torch import nn


@dataclass(frozen=True)
class TrainingConfig:
    epochs: int = 100
    batch_size: int = 64
    learning_rate: float = 1e-3
    weight_decay: float = 1e-5
    patience: int = 12
    min_delta: float = 1e-6
    seed: int = 42
    device: str = "auto"

    def __post_init__(self) -> None:
        integer_fields = (self.epochs, self.batch_size, self.patience, self.seed)
        if any(isinstance(value, bool) or not isinstance(value, int) for value in integer_fields):
            raise ValueError("epochs, batch_size, patience, and seed must be integers")
        if self.epochs < 1 or self.batch_size < 1 or self.patience < 1:
            raise ValueError("epochs, batch_size, and patience must be positive")
        if not np.isfinite(self.learning_rate) or self.learning_rate <= 0:
            raise ValueError("learning_rate must be finite and positive")
        if not np.isfinite(self.weight_decay) or self.weight_decay < 0:
            raise ValueError("weight_decay must be finite and non-negative")
        if not np.isfinite(self.min_delta) or self.min_delta < 0:
            raise ValueError("min_delta must be finite and non-negative")
        if self.device not in {"auto", "cpu", "cuda"}:
            raise ValueError("device must be 'auto', 'cpu', or 'cuda'")


@dataclass
class TrainingResult:
    model: nn.Module
    history: list[dict[str, float | int]]
    best_epoch: int
    best_validation_loss: float
    checkpoint_path: str | None


def _array(values: object, name: str) -> np.ndarray:
    result = np.asarray(values, dtype=np.float32)
    if result.ndim != 2 or result.shape[0] < 1 or result.shape[1] < 1:
        raise ValueError(f"{name} must be a non-empty 2D matrix")
    if not np.isfinite(result).all():
        raise ValueError(f"{name} must contain only finite values")
    return result


def train_mlp(
    model: nn.Module,
    train_features: object,
    train_targets: object,
    validation_features: object,
    validation_targets: object,
    config: TrainingConfig | None = None,
    checkpoint_path: str | Path | None = None,
) -> TrainingResult:
    """Train an MLP from caller-supplied chronological train/validation arrays.

    Features and targets must be 2D arrays shaped [samples, features] and [samples, horizons].
    This function does not create a split, fetch market data, or tune hyperparameters.
    Use ``chronological_split``/``expanding_window_splits`` before calling it.
    """
    settings = config or TrainingConfig()
    x_train = _array(train_features, "train_features")
    y_train = _array(train_targets, "train_targets")
    x_validation = _array(validation_features, "validation_features")
    y_validation = _array(validation_targets, "validation_targets")

    if len(x_train) != len(y_train) or len(x_validation) != len(y_validation):
        raise ValueError("feature and target row counts must match")
    if x_train.shape[1] != x_validation.shape[1] or y_train.shape[1] != y_validation.shape[1]:
        raise ValueError("train and validation feature/target widths must match")
    expected_inputs = getattr(model, "input_dim", x_train.shape[1])
    expected_outputs = len(getattr(model, "horizons", range(y_train.shape[1])))
    if x_train.shape[1] != expected_inputs or y_train.shape[1] != expected_outputs:
        raise ValueError("feature/target widths do not match the model configuration")

    if settings.device == "auto":
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    else:
        device = torch.device(settings.device)
    if device.type == "cuda" and not torch.cuda.is_available():
        raise ValueError("CUDA was requested but is not available")

    torch.manual_seed(settings.seed)
    if device.type == "cuda":
        torch.cuda.manual_seed_all(settings.seed)

    model = model.to(device)
    x_tensor = torch.as_tensor(x_train, dtype=torch.float32, device=device)
    y_tensor = torch.as_tensor(y_train, dtype=torch.float32, device=device)
    xv_tensor = torch.as_tensor(x_validation, dtype=torch.float32, device=device)
    yv_tensor = torch.as_tensor(y_validation, dtype=torch.float32, device=device)
    order_generator = torch.Generator(device="cpu")
    order_generator.manual_seed(settings.seed)

    optimizer = torch.optim.AdamW(
        model.parameters(), lr=settings.learning_rate, weight_decay=settings.weight_decay
    )
    best_loss = float("inf")
    best_epoch = 0
    best_state: dict[str, torch.Tensor] | None = None
    stale_epochs = 0
    history: list[dict[str, float | int]] = []

    for epoch in range(1, settings.epochs + 1):
        model.train()
        permutation = torch.randperm(len(x_tensor), generator=order_generator)
        total_loss = 0.0
        seen = 0
        for start in range(0, len(permutation), settings.batch_size):
            indices = permutation[start:start + settings.batch_size].to(device)
            optimizer.zero_grad(set_to_none=True)
            prediction = model(x_tensor[indices])
            loss = nn.functional.mse_loss(prediction, y_tensor[indices])
            if not torch.isfinite(loss):
                raise FloatingPointError("non-finite training loss")
            loss.backward()
            optimizer.step()
            count = len(indices)
            total_loss += float(loss.detach().cpu()) * count
            seen += count

        model.eval()
        with torch.no_grad():
            validation_loss_tensor = nn.functional.mse_loss(model(xv_tensor), yv_tensor)
        validation_loss = float(validation_loss_tensor.detach().cpu())
        train_loss = total_loss / seen
        if not np.isfinite(validation_loss):
            raise FloatingPointError("non-finite validation loss")
        history.append({"epoch": epoch, "train_loss": train_loss, "validation_loss": validation_loss})

        if validation_loss < best_loss - settings.min_delta:
            best_loss = validation_loss
            best_epoch = epoch
            best_state = {key: value.detach().cpu().clone() for key, value in model.state_dict().items()}
            stale_epochs = 0
        else:
            stale_epochs += 1
            if stale_epochs >= settings.patience:
                break

    if best_state is None:
        raise RuntimeError("training did not produce a valid checkpoint state")
    model.load_state_dict(best_state)

    saved_path: str | None = None
    if checkpoint_path is not None:
        target = Path(checkpoint_path).expanduser().resolve()
        target.parent.mkdir(parents=True, exist_ok=True)
        model_config: dict[str, Any] = {
            "input_dim": int(getattr(model, "input_dim", x_train.shape[1])),
            "horizons": [int(v) for v in getattr(model, "horizons", range(y_train.shape[1]))],
            "hidden_dims": [int(v) for v in getattr(model, "hidden_dims", [])],
            "dropout": float(getattr(model, "dropout", 0.0)),
        }
        torch.save({
            "format": "lqie.mlp-checkpoint.v1",
            "model_class": type(model).__name__,
            "model_config": model_config,
            "state_dict": best_state,
            "training_config": asdict(settings),
            "best_epoch": best_epoch,
            "best_validation_loss": best_loss,
            "history": history,
        }, target)
        saved_path = str(target)

    return TrainingResult(
        model=model,
        history=history,
        best_epoch=best_epoch,
        best_validation_loss=best_loss,
        checkpoint_path=saved_path,
    )


def load_checkpoint(
    checkpoint_path: str | Path,
    model: nn.Module,
    map_location: str = "cpu",
) -> dict[str, Any]:
    """Load a trusted local LQIE checkpoint into an already-constructed model."""
    payload = torch.load(Path(checkpoint_path).expanduser(), map_location=map_location, weights_only=True)
    if not isinstance(payload, dict) or payload.get("format") != "lqie.mlp-checkpoint.v1":
        raise ValueError("unsupported or invalid LQIE checkpoint")
    if payload.get("model_class") != type(model).__name__:
        raise ValueError("checkpoint model class does not match the supplied model")
    model_config = payload.get("model_config", {})
    if getattr(model, "input_dim", None) != model_config.get("input_dim"):
        raise ValueError("checkpoint input_dim does not match the supplied model")
    if list(getattr(model, "horizons", ())) != model_config.get("horizons"):
        raise ValueError("checkpoint horizons do not match the supplied model")
    if list(getattr(model, "hidden_dims", ())) != model_config.get("hidden_dims"):
        raise ValueError("checkpoint hidden_dims do not match the supplied model")
    if float(getattr(model, "dropout", 0.0)) != float(model_config.get("dropout", 0.0)):
        raise ValueError("checkpoint dropout does not match the supplied model")
    model.load_state_dict(payload["state_dict"])
    model.to(map_location)
    return payload
