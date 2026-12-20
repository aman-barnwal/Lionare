#!/usr/bin/env bash
set -Eeuo pipefail

ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd "$ROOT"

PYTHON="$ROOT/venv/bin/python"
API_URL="http://127.0.0.1:8765"
API_LOG="${TMPDIR:-/tmp}/lionare-api.log"

if [[ ! -x "$PYTHON" ]]; then
    echo "Lionare environment not found."
    echo "Run: bash scripts/install.sh"
    exit 1
fi

export PYTHONPATH="$ROOT/src${PYTHONPATH:+:$PYTHONPATH}"
export LIONARE_DATA_LAKE="${LIONARE_DATA_LAKE:-$HOME/lionare-data}"
export LIONARE_API_URL="$API_URL"

if [[ -z "${DISPLAY:-}" && -z "${WAYLAND_DISPLAY:-}" ]]; then
    echo "No graphical display detected."
    echo "Lionare Desktop requires WSLg or an X11 display."
    exit 1
fi

api_ready() {
    "$PYTHON" -c '
import sys
from urllib.request import urlopen
urlopen(sys.argv[1], timeout=1).read()
' "$API_URL/api/health" >/dev/null 2>&1
}

SERVER_PID=""

cleanup() {
    if [[ -n "$SERVER_PID" ]] && kill -0 "$SERVER_PID" 2>/dev/null; then
        echo "Stopping Lionare internal API..."
        kill "$SERVER_PID" 2>/dev/null || true
        wait "$SERVER_PID" 2>/dev/null || true
    fi
}

trap cleanup EXIT INT TERM

if api_ready; then
    echo "Using existing Lionare API."
else
    echo "Starting Lionare internal API..."

    "$PYTHON" apps/lionare_terminal/server.py > "$API_LOG" 2>&1 &
    SERVER_PID=$!

    READY=0

    for attempt in {1..30}; do
        if api_ready; then
            READY=1
            break
        fi

        if ! kill -0 "$SERVER_PID" 2>/dev/null; then
            break
        fi

        sleep 1
    done

    if [[ "$READY" -ne 1 ]]; then
        echo "Lionare API failed to start."
        cat "$API_LOG"
        exit 1
    fi
fi

echo "Lionare API ready."
echo "Launching Lionare Professional Terminal..."

"$PYTHON" -m apps.lionare_desktop.main
