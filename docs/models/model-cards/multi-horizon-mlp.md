# Multi-Horizon MLP

**Implementation:** `src/lqie/models/forecasting/multi_horizon_mlp.py`

## Architecture

- Default input width: 32 numerical features.
- Default hidden widths: 128 and 64.
- Each hidden block uses Linear, LayerNorm, GELU, and Dropout (default 0.10).
- Default output horizons: 1, 5, and 20 steps.
- A linear head emits one value per configured horizon.

## LQIE 0.5 training support

`lqie.training` provides chronological splitting, expanding-window folds, a standardizer
that can be fitted on training rows only, supervised MLP training with validation-based
early stopping, batched prediction, regression metrics, and local checkpoint save/load.
The caller is responsible for constructing leakage-safe features and targets and for
choosing a valid time-based training/validation/test schedule.

## Evidence and limitations

The repository tests the architecture and the generic training/evaluation code on
synthetic numerical arrays. It does not ship trained model weights, a licensed production
training dataset, calibrated uncertainty, walk-forward results on real market data,
benchmark superiority, or validated live predictive performance. No profitability claim
is made. Outputs are research artifacts, not investment advice.
