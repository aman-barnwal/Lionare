# Lionare platform architecture

Lionare is separated into a native desktop client, a local API/service boundary, the LQIE computation package, and a local financial Data Lake.

```text
PySide6 Desktop (apps/lionare_desktop)
              | HTTP on localhost
              v
Local API (apps/lionare_api)
              |
              v
LQIE (src/lqie) <----> Data Lake (Parquet / DuckDB / Polars)
              |
              v
Provider adapters and local datasets
```

The desktop should render only values returned by the service. Missing values or unavailable providers must remain explicitly unavailable, not be replaced with invented quotes or performance figures.

## Boundaries

- `apps/lionare_desktop/`: Qt presentation, panels, desktop configuration, and API client.
- `apps/lionare_api/`: local service endpoints consumed by the desktop.
- `src/lqie/`: reusable calculations and analytical engines; avoid coupling this package to Qt widgets.
- `scripts/`: operator-invoked ingestion, monitoring, installation, and analysis workflows.
- `tests/`: unit tests for isolated calculations and integration tests for storage/provider boundaries.
