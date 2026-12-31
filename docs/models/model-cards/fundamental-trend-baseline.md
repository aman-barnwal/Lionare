# Fundamental annual trend baseline

**Implementation:** `src/lqie/models/baselines/fundamental_trend.py`

## Method

- Requires at least three valid annual observations and rejects duplicate years.
- Forecast horizon is limited to one through five years.
- Uses a log-linear least-squares trend when every observed value is positive; otherwise uses a linear least-squares trend.
- Reports fitted RMSE and R-squared where defined.

## Intended use

A transparent historical trend baseline for an annual fundamental metric.

## Limitations

This routine is not a share-price predictor and does not include a full fundamental forecasting model, macroeconomic conditioning, uncertainty intervals, or validated out-of-sample performance. The current output labels forecast values in USD; callers must ensure the input metric is actually denominated in USD before using that unit label.
