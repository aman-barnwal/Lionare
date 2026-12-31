# Lionare Desktop

Native PySide6 workstation for Lionare. The desktop is a Windows/WSLg application and communicates with the local Python service in `apps/lionare_api/`.

## Current capabilities

- Native Qt desktop window; no browser is launched.
- Dashboard, Markets, Equity, Portfolio, News, Quant Lab, Data Lake, and System workspaces.
- Asynchronous requests to the local API (including health, overview, companies, news, and datasets routes supported by the service/client).
- Local layout persistence through Qt settings.
- Local Data Lake inventory when the configured path is accessible.
- No fabricated market prices, candles, breadth, or portfolio performance.

## Recommended: WSL service + Windows desktop

Start the API from WSL Ubuntu, in the Lionare repository root:

```bash
source venv/bin/activate
python apps/lionare_api/server.py
```

Keep the service running at `http://127.0.0.1:8765`.

In Windows PowerShell, change to the Windows path of this repository and run:

```powershell
./install_desktop_windows.ps1
```

The installer creates a separate `.venv-desktop`, installs Qt dependencies, checks API health, and starts the desktop. The API URL can be overridden:

```powershell
./install_desktop_windows.ps1 -ApiUrl "http://127.0.0.1:8765"
```

## Run inside WSLg

```bash
source venv/bin/activate
python -m apps.lionare_desktop.main
```

This requires a working WSLg/X11 display and PySide6 installed in the active environment.

## Environment variables

- `LIONARE_API_URL`: API base URL; defaults to `http://127.0.0.1:8765`.
- `LIONARE_DATA_LAKE`: Data Lake root; defaults to `~/lionare-data` for the desktop process.
- `LIONARE_REFRESH_INTERVAL_MS`: refresh cadence in milliseconds; defaults to 10000 (minimum 3000).

When the desktop runs on Windows, its home directory differs from the WSL home directory. Set `LIONARE_DATA_LAKE` to a Windows-accessible path if the desktop should display the WSL Data Lake inventory.

## Known limitations

- Some central chart/market views remain placeholders until a permitted OHLCV feed is integrated.
- Watchlist prices remain pending when no quote provider is connected; the application does not invent values.
- LQIE calculations run through the service/engine boundary; the desktop does not directly load trained models.
- Forecasting models and research baselines are experimental; see `docs/models/model-cards/`.

## Design and licensing

The layout is an original Lionare interface and does not reproduce Bloomberg or Fincept branding/assets. Review Qt/PySide6 licensing obligations before commercial distribution.


## LQIE 0.5.0 integration status

The desktop continues to consume structured results through `apps/lionare_api/`; it does not directly train or load the research MLP. LQIE 0.5 adds reusable chronological splitting, train-only scaling, supervised training/evaluation utilities, and local checkpoint handling in the Python engine. These are research/development capabilities and do not provide trained production weights or establish live predictive performance. See [the engine model cards](../../docs/models/model-cards/README.md) and [the training/evaluation guide](../../docs/architecture/training-evaluation.md).
