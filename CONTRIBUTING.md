# Contributing to Lionare

Thank you for contributing to Lionare and LQIE.

## Environment

- Python `>=3.12,<3.14`
- Git
- A Python 3.12 virtual environment
- Platform-specific dependencies installed with `bash scripts/install.sh cpu` where supported

## Verify changes

From the repository root, with the project environment active:

```bash
python -m compileall -q src apps scripts tests
python -m pytest -q
python -m pip check
```

For pattern changes, also run:

```bash
python -m pytest -q tests/unit/patterns
```

## Engineering guidelines

1. Keep financial calculations deterministic, documented, and testable.
2. Validate numerical inputs, missing values, time zones, and edge cases.
3. Prevent look-ahead bias, target leakage, survivorship bias, and accidental data snooping.
4. Split time-series data chronologically and prefer walk-forward evaluation.
5. Include transaction costs and realistic execution assumptions in backtests.
6. Preserve data provenance, timestamps, units, and source limitations.
7. Add tests for new mathematical functionality and for integration boundaries.
8. Never commit API keys, credentials, private datasets, local Data Lake content, or trained checkpoints.
9. Keep third-party notices and licenses when vendoring or adapting dependencies.

## Pull requests

Use a focused branch, explain the technical rationale, list tests performed, disclose known limitations, and avoid claiming predictive performance without out-of-sample evidence.
