# LQIE architecture

LQIE (Lionare Quantitative Intelligence Engine) is a deterministic/statistical/ML computation library. It is not a conversational model and does not guarantee profitable decisions.

## Package map

- `finance/`: return, valuation, and basic financial-risk calculations.
- `quant/`: probability, covariance/correlation matrices, regression, simulation, VaR/CVaR and related quantitative methods.
- `data/`: canonical data schema, provider adapters, Data Lake catalog, manifest, paths, registry, and Parquet helpers.
- `features/`: derived inputs from upstream analysis results.
- `patterns/`: OHLCV normalization, candlesticks, indicators, harmonic structures, trendlines, and regime changes.
- `models/forecasting/`: neural forecasting architectures.
- `models/baselines/`: transparent deterministic research baselines.
- `training/`: chronological splits, train-only scaling, MLP training, checkpoints, and regression evaluation.

## Analytical lifecycle

1. Acquire data from an identified provider or local file.
2. Preserve source, retrieval time, units, and raw observations where appropriate.
3. Normalize and validate timestamps and OHLCV/financial schemas.
4. Compute deterministic financial and quantitative measures.
5. Generate features and optional pattern/model outputs.
6. Validate outputs, uncertainty, and limitations.
7. Serve structured results through the local API and desktop.

Missing, stale, or invalid input must not be silently interpreted as zero. Forecasts and pattern projections must carry their method and limitations. Chronological validation is required for predictive research.
