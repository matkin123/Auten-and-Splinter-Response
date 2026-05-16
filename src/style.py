"""
Shared style constants and helpers for all charts.
Verbatim from Transfer File V5 Section 9.1.

Spacing model anchored on charts 1 & 2 (figure height 10.5 in):
  - Title → Subtitle line 1:    0.263 in
  - Subtitle line 1 → line 2:   0.200 in
  - Last subtitle line → Legend: 0.420 in
  - Legend → next content line:  0.410 in
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

# ---- Colors ----
PCE_COLOR  = '#5a5a5a'    # dark grey (PCE-deflated)
ALT_COLOR  = '#c0392b'    # brick red (alt-deflated, commercial)
WEDGE_FILL = '#f4cb8a'    # warm amber/orange
GRID_GRAY  = '#e8e8e8'
TEXT_DARK  = '#2b2b2b'
TEXT_MED   = '#555555'
TEXT_LIGHT = '#888888'
FRAME      = '#2b2b2b'

# Greyscale (charts 3 & 4)
GREY_DARK   = '#2b2b2b'
GREY_MED    = '#777777'
GREY_LIGHT  = '#b0b0b0'
ADMIN_GREY  = '#5a5a5a'
OOP_GREY    = '#a8a8a8'

# ---- Typography ----
TITLE_SIZE = 14
LEFT_X     = 0.060

# ---- Spacing model (in absolute inches) ----
SP_TITLE_TO_SUB1   = 0.263
SP_SUB1_TO_SUB2    = 0.200
SP_SUB_TO_LEGEND   = 0.420
SP_LEGEND_TO_NEXT  = 0.410


def apply_rc():
    plt.rcParams.update({
        'font.family': ['DejaVu Sans', 'Liberation Sans', 'sans-serif'],
        'font.size': 10,
        'axes.edgecolor': TEXT_DARK,
        'axes.labelcolor': TEXT_DARK,
        'xtick.color': TEXT_DARK,
        'ytick.color': TEXT_DARK,
        'savefig.dpi': 200,
        'legend.frameon': False,
    })


def styleify(ax):
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color(TEXT_DARK)
    ax.spines['bottom'].set_color(TEXT_DARK)
    ax.tick_params(axis='both', length=3, width=0.6, colors=TEXT_DARK, labelsize=9)
    ax.grid(True, axis='y', color=GRID_GRAY, lw=0.8, zorder=0)
    ax.set_axisbelow(True)


def add_outer_frame(fig, pad=0.005, lw=0.9, color=FRAME):
    rect = mpatches.Rectangle(
        (pad, pad), 1 - 2*pad, 1 - 2*pad,
        transform=fig.transFigure, fill=False,
        edgecolor=color, linewidth=lw, zorder=1000,
    )
    fig.patches.append(rect)


def to_frac(inches, fig_height_in):
    return inches / fig_height_in
