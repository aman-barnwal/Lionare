# Multi-Horizon MLP

**Implementation:** `src/lqie/models/forecasting/multi_horizon_mlp.py`

## Architecture

- Default input width: 32 numerical features.
- Default hidden widths: 128 and 64.
- Each hidden block uses Linear, LayerNorm, GELU, and Dropout (default 0.10).
- Default output horizons: 1, 5, and 20 steps.
- A linear head emits one value per configured horizon.

## Intended use

An experimental numerical forecasting architecture for research in LQIE.

## Evidence and limitations

The source establishes the network architecture and shape/gradient tests. It does not establish a production feature schema, trained checkpoint, training dataset, calibration, walk-forward results, benchmark superiority, or live predictive performance. Do not interpret the outputs as investment advice or guaranteed returns.
