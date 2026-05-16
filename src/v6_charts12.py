"""
Charts 1 & 2: AS_AT_1988_indexed_v6.png / AS_AT_2000_indexed_v6.png

Q1/Q2/Q3/B50 panel structure (was D1+D2/D3+D4/D5/B50 in V5).
Real FRED + KFF data (was placeholder values).

Story emphasis (per data journalist sensibility):
  - Q3 is the new headline panel: "median worker", most commercial-price exposure
  - Q1 shows the biggest absolute gap (Medicaid recipients face fastest admin inflation)
  - Subtitle is direct about what changed and what it means
"""
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from matplotlib.lines import Line2D
import matplotlib.patches as mpatches

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from paths import DATA_PKL, INCOME_DATA_PKL, OUTPUTS_DIR
from style import (
    PCE_COLOR, ALT_COLOR, WEDGE_FILL, GRID_GRAY,
    TEXT_DARK, TEXT_MED, TEXT_LIGHT, FRAME,
    TITLE_SIZE, LEFT_X,
    SP_TITLE_TO_SUB1, SP_SUB1_TO_SUB2, SP_SUB_TO_LEGEND, SP_LEGEND_TO_NEXT,
    apply_rc, styleify, add_outer_frame, to_frac,
)

apply_rc()

with open(DATA_PKL, 'rb') as f:
    D = pickle.load(f)
with open(INCOME_DATA_PKL, 'rb') as f:
    I = pickle.load(f)

YEARS = D['YEARS']
pce_d = D['pce']
alt   = D['alt']
payer = D['payer']
hs    = D['hs']
at    = I['at'].astype(float)
real_alt = I['real_alt'].astype(float)

PANEL_TITLES = {
    'Q1':  'Bottom quintile (P0\u201320)\u2002\u2014\u2002mostly Medicaid',
    'Q2':  'Second quintile (P20\u201340)\u2002\u2014\u2002mixed coverage',
    'Q3':  'Middle quintile (P40\u201360)\u2002\u2014\u2002mostly employer plans',
    'B50': 'Bottom 50% (population-weighted aggregate)',
}


def panel_subtitle_lines(g, base_year):
    hs_b, hs_e = hs[g].loc[base_year], hs[g].loc[2019]
    p_b = payer[g].loc[base_year]
    p_e = payer[g].loc[2019]
    l1 = (f'Healthcare share of consumption {base_year} → 2019: '
          f'{hs_b:.0%} → {hs_e:.0%}')
    l2 = (f'Payer mix (Admin / Commercial / OOP) {base_year} → 2019: '
          f'{p_b["admin"]:.0%} / {p_b["commercial"]:.0%} / {p_b["oop"]:.0%}'
          f'  →  {p_e["admin"]:.0%} / {p_e["commercial"]:.0%} / {p_e["oop"]:.0%}')
    return l1, l2


def make_indexed_chart(base_year, out_path):
    years = at.loc[base_year:2019].index
    pce_idx = at.loc[years].div(at.loc[base_year]).mul(100)
    alt_idx = real_alt.loc[years].div(real_alt.loc[base_year]).mul(100)

    FIG_W, FIG_H = 13.5, 10.5
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor='white')

    fH = FIG_H
    TITLE_Y   = 0.965
    SUB_Y1    = TITLE_Y - to_frac(SP_TITLE_TO_SUB1, fH)
    SUB_Y2    = SUB_Y1  - to_frac(SP_SUB1_TO_SUB2,  fH)
    LEGEND_Y  = SUB_Y2  - to_frac(SP_SUB_TO_LEGEND, fH)
    PT_TOP_Y  = LEGEND_Y - to_frac(SP_LEGEND_TO_NEXT, fH)
    PS_TOP_Y1 = PT_TOP_Y - to_frac(0.180, fH)
    PS_TOP_Y2 = PS_TOP_Y1 - to_frac(0.160, fH)

    AX_TOP_TOP = PS_TOP_Y2 - to_frac(0.16, fH)
    AX_TOP_BOT = 0.500
    PT_BOT_Y   = AX_TOP_BOT - to_frac(0.55, fH)
    PS_BOT_Y1  = PT_BOT_Y - to_frac(0.180, fH)
    PS_BOT_Y2  = PS_BOT_Y1 - to_frac(0.160, fH)
    AX_BOT_TOP = PS_BOT_Y2 - to_frac(0.16, fH)
    AX_BOT_BOT = 0.155

    PANEL_WIDTH  = 0.395
    PANEL_HGAP   = 0.07
    COL_LEFT_X   = LEFT_X + 0.025
    COL_RIGHT_X  = COL_LEFT_X + PANEL_WIDTH + PANEL_HGAP

    if base_year == 1988:
        y_lo, y_hi = 95, 165
        y_ticks = [100, 110, 120, 130, 140, 150, 160]
        xticks = [1988, 1995, 2000, 2005, 2010, 2015, 2019]
    else:
        y_lo, y_hi = 95, 130
        y_ticks = [100, 105, 110, 115, 120, 125, 130]
        xticks = [2000, 2005, 2010, 2015, 2019]

    panels = [
        ('Q1',  COL_LEFT_X,  AX_TOP_BOT, AX_TOP_TOP, PT_TOP_Y, PS_TOP_Y1, PS_TOP_Y2),
        ('Q2',  COL_RIGHT_X, AX_TOP_BOT, AX_TOP_TOP, PT_TOP_Y, PS_TOP_Y1, PS_TOP_Y2),
        ('Q3',  COL_LEFT_X,  AX_BOT_BOT, AX_BOT_TOP, PT_BOT_Y, PS_BOT_Y1, PS_BOT_Y2),
        ('B50', COL_RIGHT_X, AX_BOT_BOT, AX_BOT_TOP, PT_BOT_Y, PS_BOT_Y1, PS_BOT_Y2),
    ]

    ylabel = f'After-tax real income ({base_year} = 100)'

    for (g, x_left, y_bot, y_top, pt_y, ps_y1, ps_y2) in panels:
        h = y_top - y_bot
        ax = fig.add_axes([x_left, y_bot, PANEL_WIDTH, h])
        styleify(ax)

        x = years.values
        y_pce = pce_idx[g].values
        y_alt = alt_idx[g].values

        ax.fill_between(x, y_alt, y_pce, where=(y_pce >= y_alt),
                        color=WEDGE_FILL, alpha=0.95, zorder=2, edgecolor='none')
        ax.plot(x, y_pce, color=PCE_COLOR, lw=2.2, zorder=4)
        ax.plot(x, y_alt, color=ALT_COLOR, lw=2.2, zorder=5)

        ax.scatter([2019], [y_pce[-1]], s=42, color=PCE_COLOR,
                   edgecolor='white', linewidth=1.0, zorder=6)
        ax.scatter([2019], [y_alt[-1]], s=42, color=ALT_COLOR,
                   edgecolor='white', linewidth=1.0, zorder=7)

        ax.set_xlim(base_year - 0.5, 2019 + 4.4)
        ax.set_ylim(y_lo, y_hi)
        ax.set_yticks(y_ticks)
        ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f'{int(v)}'))
        ax.set_xticks(xticks)
        ax.set_xticklabels([str(x) for x in xticks])
        ax.axhline(100, color=TEXT_LIGHT, lw=0.6, ls=(0, (3, 3)), zorder=1)

        ax.set_ylabel(ylabel, fontsize=9.0, color=TEXT_DARK, labelpad=4)

        pce_end = y_pce[-1]
        alt_end = y_alt[-1]
        offset = 0
        if abs(pce_end - alt_end) < (y_hi - y_lo) * 0.04:
            offset = (y_hi - y_lo) * 0.025
        ax.text(2019 + 0.6, pce_end + offset, f'{pce_end:.0f}',
                ha='left', va='center', color=PCE_COLOR, fontsize=10, fontweight='bold')
        ax.text(2019 + 0.6, alt_end - offset, f'{alt_end:.0f}',
                ha='left', va='center', color=ALT_COLOR, fontsize=10, fontweight='bold')

        fig.text(x_left, pt_y, PANEL_TITLES[g],
                 fontsize=11.5, fontweight='bold', color=TEXT_DARK, ha='left', va='bottom')
        l1, l2 = panel_subtitle_lines(g, base_year)
        fig.text(x_left, ps_y1, l1, fontsize=8.8, color=TEXT_MED,
                 ha='left', va='bottom')
        fig.text(x_left, ps_y2, l2, fontsize=8.8, color=TEXT_MED,
                 ha='left', va='bottom')

        gap_pp = pce_end - alt_end
        pce_growth = pce_end - 100
        share_dissolved = (gap_pp / pce_growth) * 100 if pce_growth > 0 else 0

        ax.text(0.038, 0.950,
                f'Gap at 2019:  +{gap_pp:.1f} pp,  {share_dissolved:.0f}% of A&S growth',
                transform=ax.transAxes, ha='left', va='top',
                fontsize=10.2, color=TEXT_DARK, fontweight='bold', zorder=9,
                bbox=dict(
                    boxstyle='round,pad=0.38',
                    facecolor=WEDGE_FILL,
                    edgecolor='#9a7820',
                    linewidth=1.5,
                    alpha=0.50,
                ))

    # Title block — lead with the number; name the mechanism
    if base_year == 1988:
        title_text = (
            "Roughly one dollar in ten of Auten\u2013Splinter's bottom-50% real-income gain disappears"
        )
        sub1 = ("\u2026when each group is deflated by the prices it actually faced. After-tax real income, "
                f"indexed to {base_year} = 100.")
        sub2 = ("Each panel replaces A&S's single PCE deflator with a group-specific basket of "
                "administered, commercial, and out-of-pocket prices, weighted by payer mix.")
    else:
        title_text = (
            "Since 2000, roughly a fifth of the bottom 50%'s reported real-income growth vanishes"
        )
        sub1 = ("\u2026once healthcare prices are matched to who pays them. After-tax real income, "
                f"indexed to {base_year} = 100.")
        sub2 = ("Each panel replaces A&S's single PCE deflator with a group-specific basket of "
                "administered, commercial, and out-of-pocket prices, weighted by payer mix.")
    fig.text(LEFT_X, TITLE_Y, title_text,
             fontsize=TITLE_SIZE, fontweight='bold', color=TEXT_DARK, ha='left', va='top')

    fig.text(LEFT_X, SUB_Y1, sub1,
             fontsize=10.8, color=TEXT_MED, ha='left', va='top')

    fig.text(LEFT_X, SUB_Y2, sub2,
             fontsize=10.8, color=TEXT_MED, ha='left', va='top')

    legend_items = [
        ('PCE-deflated (A&S method)',                          PCE_COLOR, 'line'),
        ("Healthcare-adjusted (group-specific price basket)",  ALT_COLOR, 'line'),
        ("A&S overstatement of real-income growth",            WEDGE_FILL, 'patch'),
    ]
    handles = []
    for (_, c, kind) in legend_items:
        if kind == 'line':
            handles.append(Line2D([0], [0], color=c, lw=2.2, marker='o',
                                  markersize=6, markeredgecolor='white', markeredgewidth=1.0))
        else:
            handles.append(mpatches.Patch(color=c))
    labels = [lbl for (lbl, _, _) in legend_items]
    leg = fig.legend(handles, labels, ncol=3, loc='center left',
                     bbox_to_anchor=(LEFT_X, LEGEND_Y),
                     frameon=False, handlelength=2.2, handletextpad=0.6,
                     columnspacing=2.4, fontsize=10)
    for txt in leg.get_texts():
        txt.set_color(TEXT_DARK)

    footer_lines = [
        ("Method: the group deflator is a Tornqvist blend of headline non-healthcare PCE and a group-specific healthcare price index — a geometric mean of administered, commercial, and OOP prices weighted by the group's payer mix.",
         TEXT_MED, 'italic'),
        ("Commercial premiums are α-blended toward administered prices to remove utilization and quality drift; α = 0.50 baseline. Robust across α ∈ [0.3, 0.7]; see sensitivity panel.",
         TEXT_MED, 'italic'),
        ("Payer-mix anchors at 1988 / 2000 / 2019 from Dickman et al. (Health Affairs 2016), AHRQ MEPS, CBO Distribution of Household Income 2018, and Letsch (HCFR 1989). Cubic-spline interpolation.",
         TEXT_MED, 'italic'),
        ("Sources — Income: Auten & Splinter (2024) replication file, after-tax broad income, Sheet C3-Avg Inc. Prices: FRED DHLCRG3A086NBEA (BEA), CPIMEDNS (BLS), KFF EHBS family premiums 1999–2025, HIAA 1988 baseline.",
         TEXT_LIGHT, 'normal'),
        ("Auten, G. & Splinter, D. (2024), \u201cIncome Inequality in the United States: Using Tax Data to Measure Long-Term Trends,\u201d Journal of Political Economy 132(7), 2179\u20132227.",
         TEXT_LIGHT, 'normal'),
    ]
    y_cursor = 0.030
    LINE_GAP = 0.017
    for (text, color, style_) in footer_lines[::-1]:
        fig.text(LEFT_X, y_cursor, text, fontsize=8.0,
                 color=color, style=style_, ha='left', va='bottom')
        y_cursor += LINE_GAP

    add_outer_frame(fig)
    fig.savefig(out_path, dpi=200, facecolor='white', bbox_inches=None)
    plt.close(fig)
    print(f'Saved: {out_path}')


if __name__ == '__main__':
    make_indexed_chart(1988, str(OUTPUTS_DIR / 'AS_AT_1988_indexed_v6.png'))
    make_indexed_chart(2000, str(OUTPUTS_DIR / 'AS_AT_2000_indexed_v6.png'))
