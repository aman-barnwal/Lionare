# Lionare

**Financial Intelligence Workstation**

Lionare is a research and development platform combining a native desktop workstation, a local Python API, financial data infrastructure, and the **Lionare Quantitative Intelligence Engine (LQIE)**.

- **Project status:** Active research and development
- **Python distribution:** `lionare-lqie`
- **Current package version:** `0.5.0`
- **Python:** `>=3.12,<3.14`

> Lionare is analytical software, not a broker, execution venue, investment adviser, or guarantee of returns. Experimental models and pattern detections must be independently validated before use.

## Platform components

### Native desktop — `apps/lionare_desktop/`

A PySide6 desktop application with Dashboard, Markets, Equity, Portfolio, News, Quant Lab, Data Lake, and System workspaces. The desktop communicates with the local API; it does not launch a browser interface.

### Local API — `apps/lionare_api/`

A local Python service used by the desktop application. Its default endpoint is `http://127.0.0.1:8765`. It is an internal service, not a browser-based terminal.

### LQIE — `src/lqie/`

A modular quantitative computation engine containing financial calculations, quantitative methods, data infrastructure, feature engineering, technical-pattern analysis, and experimental forecasting models.

## LQIE modules

| Module | Responsibility |
|---|---|
| `finance/` | Returns, valuation, and financial risk calculations |
| `quant/` | Probability, matrices, regression, simulation, and quantitative risk |
| `data/` | Canonical schemas, provider adapters, and Data Lake interfaces |
| `features/` | Derived feature construction from analytical outputs |
| `patterns/` | Candlestick, harmonic, trendline, regime, and indicator analysis |
| `models/forecasting/` | Neural forecasting architectures, including `MultiHorizonMLP` |
| `models/baselines/` | Deterministic research baselines, including annual fundamental trends |
| `training/` | Chronological splits, train-only scaling, MLP training, checkpoints, and regression evaluation |

The presence of a model architecture does not imply that trained weights, a production training pipeline, or validated out-of-sample performance are available. See [model cards](docs/models/model-cards/README.md).

## Repository layout

```text
Lionare/
├── apps/
│   ├── lionare_api/                 # Local desktop backend service
│   └── lionare_desktop/             # Native PySide6 application
├── benchmarks/                      # Reproducible performance benchmarks
├── docs/
│   ├── architecture/               # Platform and LQIE architecture
│   ├── development/                # Setup and testing guides
│   ├── models/model-cards/          # Model documentation and limitations
│   ├── operations/                 # Data Lake and ingestion operations
│   └── releases/                   # Release process and checklists
├── scripts/
│   ├── ingestion/                  # Public-data ingestion jobs
│   ├── lqie/                       # Pattern runner and run manager
│   ├── monitoring/                 # Operational monitoring
│   └── install.sh                  # Unified Linux/WSL installer
├── src/lqie/
│   ├── data/{lake,providers}/       # Storage and data adapters
│   ├── features/                   # Feature engineering
│   ├── finance/                    # Financial mathematics
│   ├── models/{forecasting,baselines}/
│   ├── training/                  # Chronological training and evaluation utilities
│   ├── patterns/                   # Pattern and indicator engines
│   └── quant/                      # Quantitative methods
├── tests/
│   ├── unit/{finance,models,patterns,quant}/
│   └── integration/{data,providers}/
├── CHANGELOG.md
├── CONTRIBUTING.md
├── launch.sh
└── pyproject.toml
```

## Installation — WSL / Linux

Use Python 3.12. From the repository root:

```bash
bash scripts/install.sh cpu
```

For the CUDA 13.0 PyTorch build supported by the current installer:

```bash
bash scripts/install.sh cu130
```

The installer creates `venv/`, installs the LQIE data/pattern/OpenBB dependencies, PyTorch, and desktop dependencies, and checks the environment.

## Launch the workstation

With WSLg or another working graphical display available:

```bash
bash launch.sh
```

The launcher starts the local API if needed and then starts the native desktop. For native Windows desktop setup, see [the desktop guide](apps/lionare_desktop/README.md) and `install_desktop_windows.ps1`.

## Data Lake

The default local Data Lake is `~/lionare-data`. Data is expected to remain outside Git. Provider availability, licensing, rate limits, and local ingestion determine which datasets are present. See [Data Lake operations](docs/operations/data-lake.md).

## Development and validation

```bash
source venv/bin/activate
python -m pytest -q
python -m compileall -q src apps scripts tests
```

See [development setup](docs/development/setup.md), [testing](docs/development/testing.md), and [contribution guidelines](CONTRIBUTING.md).


## LQIE 0.5 training and evaluation

LQIE 0.5 adds chronological splits, expanding-window folds, train-only feature scaling, supervised MLP training with validation early stopping, local checkpoint handling, and per-horizon regression metrics. Install the optional ML dependency with `pip install -e '.[ml]'`. See [the training and evaluation guide](docs/architecture/training-evaluation.md). These utilities do not imply trained production weights or validated real-market performance.

## Current limitations

- Market-data availability depends on configured providers and local ingestion; the platform must not fabricate live prices or candles.
- The desktop chart area and some market views remain placeholders until suitable data feeds and adapters are integrated.
- The multi-horizon MLP now has generic training/evaluation utilities, but no trained weights, production dataset, calibration evidence, or validated out-of-sample performance are shipped.
- The fundamental trend routine is an experimental historical baseline, not a share-price forecast.
- Pattern scores and harmonic completion levels are algorithmic outputs, not probabilities of profit.
- Backtesting, transaction costs, data quality, look-ahead prevention, and walk-forward validation remain essential before any research output is used for decisions.

## Licensing

No project-wide open-source license has been declared. Third-party components retain their own licenses; vendored HarmonicPatterns source is accompanied by its upstream MIT license in `src/lqie/patterns/_vendor/`.
