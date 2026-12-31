# Testing and validation

Run from the repository root with `venv` activated:

```bash
python -m pytest -q
python -m compileall -q src apps scripts tests
python -m pip check
```

Test organization:

- `tests/unit/finance/`: financial arithmetic and valuation.
- `tests/unit/quant/`: probability, matrices, regression, risk, and simulation.
- `tests/unit/models/`: model architecture and baseline behavior.
- `tests/unit/patterns/`: OHLCV normalization and pattern detector behavior, including compatibility boundaries.
- `tests/integration/data/`: Data Lake persistence and client behavior.
- `tests/integration/providers/`: external provider adapter contracts.

A passing unit suite does not prove market-data quality, model predictive performance, or profitable trading behavior.
