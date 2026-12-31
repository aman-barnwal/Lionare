#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"
PYTHON_BIN="${PYTHON_BIN:-python3.12}"
TORCH_MODE="${1:-cpu}"

if ! command -v "$PYTHON_BIN" >/dev/null 2>&1; then
    echo "Python 3.12 is required." >&2
    exit 1
fi
if [[ ! -f venv/pyvenv.cfg ]]; then
    "$PYTHON_BIN" -m venv venv
fi
source venv/bin/activate
python - <<'PY'
import sys
if sys.version_info[:2] != (3, 12):
    raise SystemExit("Lionare currently requires Python 3.12")
PY
python -m pip install --upgrade pip
python -m pip install -e ".[dev,data,patterns,openbb]"
case "$TORCH_MODE" in
    cu130) python -m pip install torch==2.14.1 --index-url https://download.pytorch.org/whl/cu130 ;;
    cpu)   python -m pip install torch==2.14.1 --index-url https://download.pytorch.org/whl/cpu ;;
    *) echo "Usage: bash scripts/install.sh [cpu|cu130]" >&2; exit 2 ;;
esac
python -m pip install -r apps/lionare_desktop/requirements.txt
python -m pip uninstall -y HarmonicPatterns >/dev/null 2>&1 || true
python -m pip check
python - <<'PY'
import numpy, pandas, polars, duckdb, pyarrow, sklearn, torch, PySide6
from openbb import obb
from lqie.patterns._vendor.harmonic_patterns import HarmonicDetector
from lqie.patterns.trendlines import _detect_pytrendline_compatible
print("NumPy:", numpy.__version__)
print("Pandas:", pandas.__version__)
print("PyTorch:", torch.__version__)
print("CUDA available:", torch.cuda.is_available())
print("Polars:", polars.__version__)
print("DuckDB:", duckdb.__version__)
print("PyArrow:", pyarrow.__version__)
print("Scikit-learn:", sklearn.__version__)
print("PySide6:", PySide6.__version__)
print("OpenBB providers:", sorted(obb.coverage.providers))
print("Harmonic detector:", HarmonicDetector.__name__)
print("LQIE dependency verification complete.")
PY
echo "Lionare installation completed."
