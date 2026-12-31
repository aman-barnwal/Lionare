import numpy as np
import pytest

from lqie.training import chronological_split, expanding_window_splits


def test_chronological_split_is_ordered_and_disjoint():
    split = chronological_split(100)
    assert len(split.train) == 70
    assert len(split.validation) == 15
    assert len(split.test) == 15
    assert split.train[-1] < split.validation[0] < split.test[0]
    assert len(np.unique(np.concatenate([split.train, split.validation, split.test]))) == 100


def test_chronological_split_rejects_empty_or_invalid_fractions():
    with pytest.raises(ValueError):
        chronological_split(2)
    with pytest.raises(ValueError):
        chronological_split(20, 0.8, 0.2)


def test_expanding_window_folds_never_train_on_validation_rows():
    folds = list(expanding_window_splits(20, initial_train_size=10, validation_size=3, step_size=2))
    assert len(folds) == 4
    for fold in folds:
        assert fold.train[-1] < fold.validation[0]
        assert len(set(fold.train) & set(fold.validation)) == 0
