# Lionare

### Financial Intelligence Workstation

Lionare is a financial intelligence research and development
platform combining a native desktop workstation, a browser-based
terminal, financial data infrastructure and the Lionare
Quantitative Intelligence Engine (LQIE).

**Status:** Active Research and Development
**LQIE package version:** 0.4.0

## Platform Components

### 1. Lionare Desktop
A native Windows application built with PySide6.

Location: `apps/lionare_desktop/`

### 2. Lionare Terminal
A browser-based financial research interface and local Python service.

Location: `apps/lionare_terminal/`

Default address: `http://127.0.0.1:8765`

### 3. LQIE
The quantitative computation engine powering financial calculations,
statistical analysis, forecasting, pattern detection and risk analytics.

Location: `src/lqie/`

Python distribution: `lionare-lqie`

## Financial Data Infrastructure

Lionare uses local Parquet datasets, Polars and DuckDB for
financial data storage and analytical querying.

Default data lake location: `~/lionare-data`

Data availability depends on local ingestion and provider access.


## Architecture

```text
                 LIONARE PLATFORM
                        |
          +-------------+-------------+
          |             |             |
       Desktop       Terminal        LQIE
       PySide6       Browser UI      Engine
          |             |             |
          +-------------+-------------+
                        |
              Financial Data Lake
                        |
              Parquet / DuckDB
                        |
                Data Providers

## Development Setup

Requirements:

- Python 3.12
- Git
- WSL Ubuntu or compatible Linux environment
- Windows Python for the native Windows desktop
- CUDA-compatible hardware for GPU acceleration

Clone the repository:

```bash
git clone https://github.com/aman-barnwal/Lionare.git
cd Lionare
`git clone https://github.com/aman-barnwal/Lionare.git`

`cd Lionare`

## Installation

Python 3.12 is required.

For CUDA: `bash scripts/install.sh cu130`

For CPU: `bash scripts/install.sh cpu`

## Running the Professional Terminal service

Activate the environment using `source venv/bin/activate`.

Start the service using `python apps/lionare_terminal/server.py`.

Default local address: `http://127.0.0.1:8765`

## Desktop

See `apps/lionare_desktop/README.md` for native Windows setup.

## Testing

Run `python -m pytest -q`.

## Documentation

- `docs/development/` — Developer guides.
- `docs/lqie/` — Quantitative engine documentation.
- `docs/architecture/` — Architecture.
- `docs/operations/` — Operations.
- `docs/releases/` — Release procedures.

## Development status

Lionare is under active research and development.
Live market feeds and complete portfolio and trading functionality
are still under development.

## License

No open-source license has been declared.
