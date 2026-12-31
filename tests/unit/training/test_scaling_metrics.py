import numpy as np
import pytest

from lqie.training import Standardizer, regression_metrics


def test_standardizer_fit_transform_and_round_trip():
    train = np.array([[1.0, 5.0], [3.0, 5.0], [5.0, 5.0]])
    scaler = Standardizer().fit(train)
    transformed = scaler.transform(train)
    np.testing.assert_allclose(transformed.mean(axis=0), [0.0, 0.0])
    np.testing.assert_allclose(transformed[:, 1], [0.0, 0.0, 0.0])
    restored = Standardizer.from_dict(scaler.to_dict())
    np.testing.assert_allclose(restored.transform([[7.0, 5.0]]), scaler.transform([[7.0, 5.0]]))


def test_standardizer_rejects_non_finite_or_unfitted_use():
    with pytest.raises(RuntimeError):
        Standardizer().transform([[1.0]])
    with pytest.raises(ValueError):
        Standardizer().fit([[1.0, np.nan]])


def test_regression_metrics_for_multiple_horizons():
    result = regression_metrics([[1, 2], [2, 4]], [[1, 3], [3, 4]])
    assert result["n_samples"] == 2
    assert result["n_horizons"] == 2
    assert result["per_horizon"][0]["mae"] == pytest.approx(0.5)
    assert result["per_horizon"][1]["mae"] == pytest.approx(0.5)


def test_regression_metrics_reject_shape_mismatch():
    with pytest.raises(ValueError):
        regression_metrics([[1.0], [2.0]], [[1.0, 2.0]])
