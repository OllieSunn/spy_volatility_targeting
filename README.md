# How quickly can a 10% volatility target react?

**Reconstructed SPY exercise with synthetic prices.** I wanted to see what happens between a large price move and the first opportunity to reduce the position.

## Two lines that determine the timing

```python
history = returns[t - LOOKBACK - 1 : t - 1]
risk = volatility(history)
```

Python excludes the right endpoint. The last observation is therefore at t−2. In [test_lag](test_run.py), I insert a 20% fall at t−1. The weight for t stays unchanged and the following weight falls.

Read [strategy.py](strategy.py) for the weights and turnover, [prices.py](prices.py) for the fictional series and [run.py](run.py) for the three comparisons. The [plotting code](charts.py) runs after the calculations.

## Results

![Equity exposure, realised risk and drawdown](path.png)

The first jump in volatility catches the strategy close to fully invested. It then cuts exposure. On this path the fixed 60% allocation has a smaller drawdown, even though its overall volatility is higher.

| Rule | Annualised volatility | Maximum drawdown | End value from 100 |
|---|---:|---:|---:|
| Fully invested | 19.15% | −10.80% | 136.53 |
| Fixed 60% | 11.49% | −6.54% | 121.73 |
| Target 10% | 10.37% | −8.35% | 116.08 |

## Follow one decision

1. At Monday’s close, estimate daily volatility from 21 close-to-close returns and multiply by √252.
2. Divide 10% by the estimate. At 20% estimated volatility that gives a 50% position. Cap the position at 100%.
3. Trade at Tuesday’s close. The new weight earns the return from Tuesday’s close to Wednesday’s close. This example assumes consecutive trading days.

Cash earns zero. Each trade costs five basis points per unit of turnover, including entry. The next pre-trade weight allows for price drift and ignores the small effect of fees on that weight. All three rules share 598 evaluation days.

## Reproduce with Python 3.12

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python run.py
.venv/bin/python -m unittest
```

[Prices](prices.py) · [Trading rule](strategy.py) · [Comparison](run.py) · [Results](summary.csv)

To use SPY, run `.venv/bin/python run.py /path/to/spy.csv` in a separate copy. Supply at least 100 trading sessions with columns `date,adjusted_close`, ISO dates in ascending order. Verify splits, dividends and missing sessions with your provider. Keep the file outside Git. Local runs replace the example chart and table.

The parameters and fixed comparison here belong to this AI-assisted reconstruction. The chart does not show historical SPY results or replicate an official index.
