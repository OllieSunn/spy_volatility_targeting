import numpy as np

TARGET = 0.10
FEE = 0.0005
LOOKBACK = 21
START = LOOKBACK + 1


def volatility(returns):
    return np.std(returns, ddof=1) * np.sqrt(252)


def weights(returns):
    positions = []
    for t in range(START, len(returns)):
        # Last known return ends at t-2. Trade at the next close.
        history = returns[t - LOOKBACK - 1 : t - 1]
        risk = volatility(history)
        positions.append(min(1, TARGET / risk) if risk else 1)
    return np.array(positions)


def simulate(returns, positions, fee=FEE):
    held = 0
    pnl = []
    for r, w in zip(returns, positions, strict=True):
        cost = abs(w - held) * fee
        gross = w * r
        pnl.append(gross - cost)
        # Allow for price drift before the next rebalance.
        held = w * (1 + r) / (1 + gross)
    return np.array(pnl)


def drawdown(pnl):
    wealth = np.cumprod(np.r_[1, 1 + np.asarray(pnl)])
    return wealth / np.maximum.accumulate(wealth) - 1
