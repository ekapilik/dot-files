"""Shared look for eli10deep lecture figures. Import and call setup() once per script."""
import matplotlib.pyplot as plt

NOISE = "0.6"       # noisy/raw samples
TRUTH = "black"      # ground truth (dashed)
PRIMARY = "#1f77b4"  # the technique being taught
BASELINE = "#d95f02" # naive/competing approach
TERTIARY = "#2ca02c" # a third series, if needed

CALLOUT_COLORS = ["#1f5fa8", "#b34700", "#2ca02c"]


def setup():
    plt.rcParams.update({
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "axes.edgecolor": "0.3",
        "axes.grid": True,
        "grid.color": "0.88",
        "grid.linewidth": 0.7,
        "axes.titleweight": "bold",
        "axes.titlesize": 12,
        "axes.labelsize": 10,
        "legend.fontsize": 9,
        "legend.frameon": True,
        "legend.facecolor": "white",
        "legend.edgecolor": "0.8",
        "font.size": 10,
        "savefig.dpi": 200,
    })


def callout(ax, text, xy, xytext, color=None, fontsize=8.5):
    """Annotate a specific point on the plot with a short explanatory label + arrow.

    This in-plot annotation is what separates an eli10deep figure from a plain plot:
    every figure should carry 1-3 of these pointing at the thing the reader should notice.
    """
    color = color or CALLOUT_COLORS[0]
    ax.annotate(
        text, xy=xy, xytext=xytext, color=color, fontsize=fontsize,
        arrowprops=dict(arrowstyle="->", color=color, lw=1.1),
        bbox=dict(boxstyle="round,pad=0.3", fc="white", ec=color, lw=0.8, alpha=0.95),
    )


def save(fig, path):
    fig.savefig(path, bbox_inches="tight")
    plt.close(fig)
