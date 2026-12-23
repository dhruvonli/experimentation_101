"""Shared visual style and effect-interval plotting helpers."""

import matplotlib.pyplot as plt
import numpy as np

CONTROL_COLOR = "#4C78A8"
TREATMENT_COLOR = "#F58518"

VARIANT_COLORS = {
    "Variant A": "#54A24B",
    "Variant B": "#E45756",
    "Variant C": "#72B7B2",
    "Variant D": "#B279A2",
    "Buy Now": "#54A24B",
    "Get Started": "#E45756",
    "Group A": "#54A24B",
    "Group B": "#E45756",
    "Before": "#4C78A8",
    "After": "#F58518",
    "Pre": "#4C78A8",
    "Post": "#F58518",
    "T-learner": "#54A24B",
    "X-learner": "#E45756",
    "Oracle (simulation truth)": "#72B7B2",
    "Naive daily peeking": "#E45756",
    "Bonferroni": "#4C78A8",
    "Pocock Lan-DeMets": "#54A24B",
    "OBrien-Fleming Lan-DeMets": "#B279A2",
    "Bernoulli mSPRT": "#F58518",
    "Blue + Buy Now": CONTROL_COLOR,
    "Blue + Get Started": TREATMENT_COLOR,
    "Red + Buy Now": "#54A24B",
    "Red + Get Started": "#E45756",
}

FIGSIZE_SINGLE = (8, 5)
FIGSIZE_WIDE = (12, 5)
FIGSIZE_TALL = (7, 5)
FIGSIZE_TRIPLE = (15, 5)


def set_plot_style():
    """Apply shared font sizes and a stable categorical color cycle."""
    plt.rcParams.update(
        {
            "figure.figsize": FIGSIZE_SINGLE,
            "font.size": 10,
            "axes.titlesize": 13,
            "axes.labelsize": 11,
            "xtick.labelsize": 10,
            "ytick.labelsize": 10,
            "legend.fontsize": 9,
            "axes.prop_cycle": plt.cycler(
                color=[
                    CONTROL_COLOR,
                    TREATMENT_COLOR,
                    *VARIANT_COLORS.values(),
                ]
            ),
        }
    )


def plot_effect_ci(
    ax,
    estimates,
    ci_low,
    ci_high,
    labels,
    *,
    xlabel,
    title,
    colors=None,
    reference=0,
):
    """Draw labeled effect estimates with asymmetric confidence intervals."""
    estimates = np.asarray(estimates)
    ci_low = np.asarray(ci_low)
    ci_high = np.asarray(ci_high)
    positions = np.arange(len(estimates))
    colors = colors or [CONTROL_COLOR] * len(estimates)

    for position, estimate, low, high, color in zip(
        positions, estimates, ci_low, ci_high, colors
    ):
        ax.errorbar(
            estimate,
            position,
            xerr=[[estimate - low], [high - estimate]],
            fmt="o",
            color=color,
            capsize=4,
        )

    ax.axvline(reference, color="gray", linestyle="--", label="No effect")
    ax.set(
        yticks=positions,
        yticklabels=labels,
        xlabel=xlabel,
        title=title,
    )
    ax.legend()
    return ax
