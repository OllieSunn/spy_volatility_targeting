import csv
from datetime import date

import numpy as np


def sample():
    rng = np.random.default_rng(27)
    daily_vol = np.repeat([0.007, 0.024, 0.009, 0.015, 0.006], [170, 75, 170, 60, 145])
    returns = 0.00025 + rng.normal(size=len(daily_vol)) * daily_vol
    return 100 * np.cumprod(np.r_[1, 1 + returns])


def read_spy(path):
    with open(path, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    dates = [date.fromisoformat(r["date"]) for r in rows]
    prices = np.array([float(r["adjusted_close"]) for r in rows])
    if len(prices) < 100 or dates != sorted(set(dates)):
        raise ValueError("Need 100+ unique dates in ascending order.")
    if not np.all(np.isfinite(prices) & (prices > 0)):
        raise ValueError("Check adjusted closes.")
    return prices, f"SPY  /  {dates[0]} to {dates[-1]}"
