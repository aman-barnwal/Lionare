"""Chronological train/validation/test and expanding-window splits."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator

import numpy as np


@dataclass(frozen=True)
class ChronologicalSplit:
    train: np.ndarray
    validation: np.ndarray
    test: np.ndarray


@dataclass(frozen=True)
class WalkForwardFold:
    train: np.ndarray
    validation: np.ndarray


def chronological_split(
    n_samples: int,
    train_fraction: float = 0.70,
    validation_fraction: float = 0.15,
) -> ChronologicalSplit:
    """Split ordered observations without shuffling or crossing time boundaries."""
    if isinstance(n_samples, bool) or not isinstance(n_samples, int) or n_samples < 3:
        raise ValueError("n_samples must be an integer >= 3")
    fractions = np.asarray([train_fraction, validation_fraction], dtype=float)
    if not np.isfinite(fractions).all() or np.any(fractions <= 0):
        raise ValueError("train_fraction and validation_fraction must be finite and positive")
    if float(fractions.sum()) >= 1.0:
        raise ValueError("train_fraction + validation_fraction must be < 1")

    train_end = int(n_samples * train_fraction)
    validation_end = int(n_samples * float(fractions.sum()))
    if train_end < 1 or validation_end <= train_end or validation_end >= n_samples:
        raise ValueError("fractions produce an empty train, validation, or test partition")
    return ChronologicalSplit(
        train=np.arange(0, train_end, dtype=np.int64),
        validation=np.arange(train_end, validation_end, dtype=np.int64),
        test=np.arange(validation_end, n_samples, dtype=np.int64),
    )


def expanding_window_splits(
    n_samples: int,
    initial_train_size: int,
    validation_size: int,
    step_size: int | None = None,
) -> Iterator[WalkForwardFold]:
    """Yield expanding-window folds; each validation block follows its training block."""
    if any(isinstance(v, bool) or not isinstance(v, int) for v in (n_samples, initial_train_size, validation_size)):
        raise ValueError("sample and window sizes must be integers")
    if n_samples < 2 or initial_train_size < 1 or validation_size < 1:
        raise ValueError("window sizes must be positive and n_samples >= 2")
    step = validation_size if step_size is None else step_size
    if isinstance(step, bool) or not isinstance(step, int) or step < 1:
        raise ValueError("step_size must be a positive integer")
    if initial_train_size + validation_size > n_samples:
        raise ValueError("initial training and validation windows exceed n_samples")

    for start in range(initial_train_size, n_samples - validation_size + 1, step):
        yield WalkForwardFold(
            train=np.arange(0, start, dtype=np.int64),
            validation=np.arange(start, start + validation_size, dtype=np.int64),
        )
