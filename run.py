import csv
import sys

import numpy as np
from charts import draw
from prices import read_spy, sample
from strategy import START, drawdown, simulate, volatility, weights


def compare(prices):
    r = prices[1:] / prices[:-1] - 1
    w = weights(r)
    test = r[START:]
    series = {
        "Full exposure": simulate(test, np.ones(len(w))),
        "Fixed 60%": simulate(test, np.full(len(w), 0.60)),
        "10% target": simulate(test, w),
    }
    return series, w


if __name__ == "__main__":
    prices, label = (
        read_spy(sys.argv[1])
        if len(sys.argv) > 1
        else (sample(), "Synthetic prices from prices.py  /  seed 27")
    )
    series, w = compare(prices)
    with open("summary.csv", "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(
            ["source", "strategy", "days", "annual_vol", "max_drawdown", "end_value"]
        )
        for name, pnl in series.items():
            out.writerow(
                [
                    label,
                    name,
                    len(w),
                    volatility(pnl),
                    drawdown(pnl).min(),
                    100 * np.prod(1 + pnl),
                ]
            )
    draw(series, w, label)
