#!/usr/bin/env python3
"""
build_rag_chart.py - generalised R/A/G dimension-score bar chart for the
GPS-AI report-video-pipeline skill.

Validated design (July 2026): reserves explicit headroom for the overall-
score reference line and a separate legend band, so neither ever collides
with axis labels or bar-end score labels. See references/chart-standards.md
for the full rationale and the overlap bug this fixes.

Usage:
    from build_rag_chart import build_rag_chart

    build_rag_chart(
        dimensions=[
            ("Data & Technology", 5.33, "Ready"),
            ("Risk, Ethics, Governance", 4.00, "Emerging"),
            ...
        ],
        overall_score=4.00,
        overall_band="Emerging (top of band)",
        client_name="Growth & Profit Solutions AI",
        instrument_label="GPS AI 2026 Diagnostic (Mindshop)",
        out_path="dimension_scores_chart.png",
        low_max=3.0,      # confirm against the actual instrument's band table
        high_min=4.8,     # do not assume these thresholds apply universally
        scale_max=6.0,
    )
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

# Canonical GPS-AI brand tokens - gps-ai-document-style-system is the
# single source of truth. Do not hardcode different values here; if these
# ever drift, fix the source-of-truth skill first, then this file.
# Copied from gps-ai-document-style-system (brand.js); keep in step if it changes.
NAVY = "#1F3864"
TEAL = "#007C8A"      # R/A/G "High" equivalent
AMBER = "#F5A623"     # R/A/G "Medium" equivalent
DANGER = "#C0392B"    # R/A/G "Low" equivalent
WHITE = "#FFFFFF"
GREY_TEXT = "#666666"


def rag_color(score, low_max, high_min):
    if score <= low_max:
        return DANGER
    elif score < high_min:
        return AMBER
    else:
        return TEAL


def build_rag_chart(dimensions, overall_score, overall_band, client_name,
                     instrument_label, out_path, low_max, high_min,
                     scale_max=6.0, title="AI Readiness - Dimension Scores"):
    """
    dimensions: list of (label, score, band_name) tuples, ordered strongest
        to weakest (the chart does not re-sort - order is a deliberate
        editorial choice matching the report's own structure).
    """
    labels = [d[0] for d in dimensions]
    scores = [d[1] for d in dimensions]
    bands = [d[2] for d in dimensions]
    colors = [rag_color(s, low_max, high_min) for s in scores]

    fig, ax = plt.subplots(figsize=(13, 7.2), dpi=200)
    fig.patch.set_facecolor(WHITE)
    ax.set_facecolor(WHITE)

    y_pos = range(len(labels))
    ax.barh(y_pos, scores, color=colors, height=0.55, zorder=3)

    for i, (score, band) in enumerate(zip(scores, bands)):
        ax.text(score + 0.10, i, f"{score:.2f}  ({band})", va="center",
                fontsize=13, color=NAVY, fontweight="bold")

    ax.axvline(overall_score, color=NAVY, linestyle="--", linewidth=1.6,
               zorder=2, alpha=0.55)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, fontsize=13.5, color=NAVY, fontweight="bold")
    ax.invert_yaxis()
    ax.set_xlim(0, scale_max * 1.1)
    # Reserved headroom above the bars for the overall-score label - this
    # is the fix for the July 2026 overlap bug. Do not remove.
    ax.set_ylim(len(labels) - 0.3, -1.05)
    ax.text(overall_score, -0.85, f"Overall {overall_score:.2f}", ha="center",
            va="bottom", fontsize=12.5, color=NAVY, fontweight="bold")

    ax.set_xticks([low_max, high_min if high_min < scale_max else scale_max, scale_max])
    ax.spines[['top', 'right', 'left']].set_visible(False)
    ax.spines['bottom'].set_color("#CCCCCC")
    ax.tick_params(left=False)
    ax.grid(axis="x", color="#ECECEC", zorder=0)

    ax.set_title(title, fontsize=19, fontweight="bold", color=NAVY,
                 loc="left", pad=54)
    fig.text(0.085, 0.925, f"{client_name}  |  {instrument_label}",
             fontsize=11.5, color=GREY_TEXT)

    # Legend reserved in its own band below the axis - never overlapping
    # tick labels. See chart-standards.md.
    legend_elements = [
        Patch(facecolor=DANGER, label=f"Not Ready (\u2264{low_max})"),
        Patch(facecolor=AMBER, label=f"Emerging / Developing ({low_max}-{high_min})"),
        Patch(facecolor=TEAL, label=f"Ready / Leading (\u2265{high_min})"),
    ]
    ax.legend(handles=legend_elements, loc="upper center",
              bbox_to_anchor=(0.5, -0.16), ncol=3, frameon=False,
              fontsize=11, labelcolor=NAVY)

    plt.tight_layout(rect=[0, 0.04, 1, 0.90])
    plt.savefig(out_path, facecolor=WHITE, bbox_inches="tight")
    return out_path
