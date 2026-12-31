import numpy as np
import pandas as pd

from lqie.patterns.base import normalize_ohlcv
from lqie.patterns.trendlines import detect_trendlines


def make_wave_data(n=48):
    x = np.arange(n, dtype=float)
    close = 100.0 + 0.15 * x + 5.0 * np.sin(x / 2.7)
    opened = close + 0.12 * np.cos(x / 1.9)
    high = np.maximum(opened, close) + 0.55
    low = np.minimum(opened, close) - 0.55
    return pd.DataFrame({
        "Date": pd.date_range("2024-01-01", periods=n, freq="D", tz="UTC"),
        "Open": opened, "High": high, "Low": low, "Close": close,
        "Volume": np.full(n, 10000.0),
    })


def test_trendline_detector_runs_on_synthetic_ohlcv():
    frame = normalize_ohlcv(make_wave_data())
    found = detect_trendlines(
        frame, symbol="TEST", timeframe="1d", max_bars=48, max_lines_per_side=3
    )
    assert isinstance(found, list)
    assert all(item.engine == "pytrendline" for item in found)
