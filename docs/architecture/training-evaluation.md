# LQIE training and evaluation

LQIE 0.5 adds generic supervised-learning utilities under `src/lqie/training/`.
Install the optional PyTorch dependency with `pip install -e '.[ml]'`.

## Workflow

1. Create time-ordered feature and target arrays. Features must use only information
   available at their prediction timestamp; targets must reflect the intended horizons.
2. Use `chronological_split()` or `expanding_window_splits()`; do not shuffle before
   assigning train, validation, and test partitions.
3. Fit `Standardizer` on training features only. Apply that fitted scaler to validation
   and test rows; never refit it on future partitions.
4. Train `MultiHorizonMLP` with `train_mlp()` and a validation partition. The trainer uses
   a seeded batch order, AdamW, validation-loss early stopping, and restores the best
   validation checkpoint.
5. Evaluate untouched future/test data with `evaluate_mlp()` and inspect per-horizon
   MAE, RMSE, and R-squared. Keep a chronological test partition out of model selection.
6. Preserve local checkpoints and their checksums outside Git. Do not commit trained
   weights or private/licensed datasets.

## Limitations

These utilities do not fetch data, build financial features, perform hyperparameter
search, guarantee deterministic GPU kernels, provide prediction intervals, or establish
forecast quality. Research releases must report the data source, time range, target
construction, leakage controls, walk-forward results, and baselines. Synthetic unit tests
verify software behavior only; they are not evidence of financial predictive performance.
