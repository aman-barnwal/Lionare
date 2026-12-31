# Changelog

All notable project changes are documented here. The package version remains `0.4.0`; repository organization work is not itself a package release.

## Unreleased

- Grouped LQIE models into `forecasting/` and `baselines/` while preserving the public `lqie.models` exports.
- Grouped tests by unit and integration responsibility.
- Separated the local desktop API from the desktop UI under `apps/lionare_api/`.
- Grouped ingestion, monitoring, and LQIE operational scripts.
- Vendored the MIT-licensed HarmonicPatterns detector at a pinned upstream commit to avoid the incomplete 2021 PyPI wheel.
- Pinned the upstream PyTrendline commit containing its Pandas compatibility fix and added a synthetic OHLCV trendline smoke test.
- Replaced stale browser-terminal documentation with the current native desktop and local API architecture.

## 0.5.0 — 2027-01-01

- Preserved LQIE 0.1–0.4 source snapshots, tests, original model layouts, source refs, and SHA-256 checksums under `archive/lqie/`.
- Added chronological train/validation/test splitting and expanding-window evaluation folds.
- Added train-only feature standardization, multi-horizon regression metrics, batched prediction/evaluation, seeded MLP training, validation early stopping, and checkpoint save/load.
- Updated package metadata and documentation to 0.5.0.
- No trained model weights or real-market predictive-performance claims are included.
