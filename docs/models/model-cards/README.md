# LQIE model cards

These cards document the model implementations in the repository. They distinguish software architecture and test coverage from trained weights, calibration, and demonstrated predictive performance.

- [Multi-Horizon MLP](multi-horizon-mlp.md) — neural architecture with generic LQIE 0.5 training/evaluation utilities.
- [Fundamental trend baseline](fundamental-trend-baseline.md) — deterministic historical fundamental-metric baseline.

The training utilities require caller-supplied, leakage-safe features and targets. The repository does not ship trained production weights or claim validated live-market forecasts. See the [training and evaluation guide](../../architecture/training-evaluation.md).
