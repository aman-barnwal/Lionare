import numpy as np
import pytest
import torch

from lqie.models.forecasting import MultiHorizonMLP
from lqie.training import TrainingConfig, evaluate_mlp, load_checkpoint, train_mlp


def test_training_checkpoint_and_evaluation_round_trip(tmp_path):
    rng = np.random.default_rng(7)
    features = rng.normal(size=(96, 4)).astype(np.float32)
    targets = np.column_stack([
        0.25 * features[:, 0] - 0.10 * features[:, 1],
        0.35 * features[:, 2] + 0.05 * features[:, 3],
    ]).astype(np.float32)
    checkpoint = tmp_path / "model.pt"
    model = MultiHorizonMLP(input_dim=4, horizons=(1, 5), hidden_dims=(8,), dropout=0.0)
    result = train_mlp(
        model,
        features[:72], targets[:72],
        features[72:], targets[72:],
        TrainingConfig(epochs=8, batch_size=16, patience=4, seed=11, device="cpu"),
        checkpoint_path=checkpoint,
    )
    assert result.best_epoch >= 1
    assert np.isfinite(result.best_validation_loss)
    assert checkpoint.is_file()

    before = result.model(torch.as_tensor(features[72:], dtype=torch.float32)).detach().numpy()
    restored = MultiHorizonMLP(input_dim=4, horizons=(1, 5), hidden_dims=(8,), dropout=0.0)
    payload = load_checkpoint(checkpoint, restored)
    after = restored(torch.as_tensor(features[72:], dtype=torch.float32)).detach().numpy()
    np.testing.assert_allclose(before, after, rtol=1e-6, atol=1e-6)
    assert payload["format"] == "lqie.mlp-checkpoint.v1"

    report = evaluate_mlp(restored, features[72:], targets[72:])
    assert report["n_samples"] == 24
    assert report["n_horizons"] == 2
    assert np.isfinite(report["macro_rmse"])


def test_training_rejects_mismatched_model_dimensions():
    model = MultiHorizonMLP(input_dim=4, horizons=(1, 5), hidden_dims=(8,))
    with pytest.raises(ValueError):
        train_mlp(model, np.ones((8, 3)), np.ones((8, 2)), np.ones((4, 3)), np.ones((4, 2)))
