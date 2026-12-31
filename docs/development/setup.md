# Development setup

## Requirements

- Python 3.12 (supported range in `pyproject.toml`: `>=3.12,<3.14`; the unified installer currently targets 3.12)
- Git
- WSL2 Ubuntu/Linux for the recommended development setup
- WSLg or Windows Python for the graphical desktop

## Install

```bash
git clone https://github.com/aman-barnwal/Lionare.git
cd Lionare
bash scripts/install.sh cpu
```

For the CUDA 13.0 PyTorch build use `bash scripts/install.sh cu130`. The installer installs the editable LQIE package, data/pattern/OpenBB extras, PyTorch, and PySide6 desktop requirements.

## Launch

```bash
bash launch.sh
```

This requires a working graphical display. The launcher starts the local API when it is not already healthy, then runs the PySide6 desktop.
