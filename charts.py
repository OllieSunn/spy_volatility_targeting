import matplotlib
import numpy as np

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
from strategy import TARGET, drawdown, volatility


def plot_strategy(axes, pnl, name, colour):
    wealth = 100 * np.cumprod(np.r_[1, 1 + pnl])
    axes[0].plot(wealth, label=name, color=colour)
    risk = [volatility(pnl[i - 21 : i]) for i in range(21, len(pnl) + 1)]
    axes[1].plot(range(21, len(pnl) + 1), risk, color=colour, lw=1.2)
    axes[3].plot(drawdown(pnl), color=colour, lw=1.2)


def draw(series, w, label):
    fig, axes = plt.subplots(4, 1, figsize=(10, 10), sharex=True)
    fig.subplots_adjust(left=0.11, right=0.97, bottom=0.12, top=0.81, hspace=0.40)
    fig.text(
        0.06,
        0.94,
        "What happens when volatility jumps?",
        fontsize=21,
        weight="bold",
        color="#142e46",
    )
    fig.text(0.06, 0.902, label + "   /   Daily observations", fontsize=11)
    for (name, pnl), colour in zip(series.items(), ["#8296ab", "#c36936", "#00786d"]):
        plot_strategy(axes, pnl, name, colour)
    axes[1].axhline(TARGET, color="#243e54", ls="--", lw=1)
    axes[2].plot(range(1, len(w) + 1), w, color="#00786d")
    axes[0].legend(frameon=False, ncol=3, loc="lower left", bbox_to_anchor=(0, 1.13))
    style_axes(axes)
    add_source(fig, label)
    fig.savefig("path.png", dpi=160)
    plt.close(fig)


def style_axes(axes):
    titles = [
        "Value of 100 invested",
        "21-day realised volatility, annualised  /  dashed line at 10%",
        "Equity allocation of the targeting rule",
        "Drawdown from previous peak",
    ]
    for i, ax in enumerate(axes):
        ax.set_title(titles[i], loc="left", fontsize=11, pad=5)
        ax.spines[:].set_visible(False)
        ax.grid(axis="y", alpha=0.15)
        ax.margins(x=0)
        if i:
            ax.yaxis.set_major_formatter(PercentFormatter(1, 0))
    axes[3].set_xlabel("Trading days since first allocation")


def add_source(fig, label):
    fig.text(
        0.06,
        0.035,
        "Source  /  "
        + label
        + "\n21-day estimate, two-session lag, no borrowing, zero cash yield. Costs estimated at 5 bp of turnover.",
        fontsize=9,
    )
