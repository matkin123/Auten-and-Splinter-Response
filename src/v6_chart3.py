"""
Chart 3: AS_deflator_2views_v6.png

Updated with REAL FRED + KFF data.
  - Commercial premiums: ×9.4 (was ×8.1 placeholder)
  - PCE healthcare: ×2.7 (was ×2.5 placeholder)
  - CPI medical: ×3.6
  - Headline PCE: ×1.9

Story (data journalist sensibility): the dispersion is the point. A single deflator
treating "healthcare" as one price is hiding a 3.5× spread between the slowest-growing
component (administered prices, ×2.7) and the fastest (commercial premiums, ×9.4).
"""
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from matplotlib.lines import Line2D

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from paths import DATA_PKL, INCOME_DATA_PKL, OUTPUTS_DIR
from style import (
    PCE_COLOR, ALT_COLOR, GRID_GRAY,
    TEXT_DARK, TEXT_MED, TEXT_LIGHT, FRAME,
    GREY_DARK, GREY_MED, GREY_LIGHT,
    TITLE_SIZE, LEFT_X,
    SP_TITLE_TO_SUB1, SP_SUB_TO_LEGEND, SP_LEGEND_TO_NEXT,
    apply_rc, styleify, add_outer_frame, to_frac,
)

apply_rc()

with open(DATA_PKL, 'rb') as f:
    D = pickle.load(f)

YEARS = D['YEARS']
pce = D['pce']
pce_health = D['pce_health']
cpi_med = D['cpi_med']
commercial_nominal = D['commercial_nominal']

def rebase(s, base=1988):
    return s / s.loc[base] * 100

p_pce  = rebase(pce)
p_pceh = rebase(pce_health)
p_cpim = rebase(cpi_med)
p_kff  = rebase(commercial_nominal)

def yoy_pct(s):
    return (s / s.shift(1) - 1) * 100

def ma(s, k=5):
    return s.rolling(window=k, center=True, min_periods=3).mean()

i_pce  = ma(yoy_pct(pce))
i_pceh = ma(yoy_pct(pce_health))
i_cpim = ma(yoy_pct(cpi_med))
i_kff  = ma(yoy_pct(commercial_nominal))

# ---- Figure ----
FIG_W, FIG_H = 14.0, 8.5
fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor='white')

fH = FIG_H
TITLE_Y    = 0.935
SUB_Y      = TITLE_Y - to_frac(SP_TITLE_TO_SUB1, fH)
SUB_Y2     = SUB_Y   - to_frac(0.200, fH)
LEGEND_Y   = SUB_Y2  - to_frac(SP_SUB_TO_LEGEND, fH)
PT_Y       = LEGEND_Y - to_frac(SP_LEGEND_TO_NEXT, fH)
AX_TOP     = PT_Y - to_frac(0.18, fH)
AX_BOT     = 0.180

PANEL_WIDTH = 0.405
PANEL_GAP   = 0.06
PANEL_A_X   = LEFT_X
PANEL_B_X   = PANEL_A_X + PANEL_WIDTH + PANEL_GAP

axA = fig.add_axes([PANEL_A_X, AX_BOT, PANEL_WIDTH, AX_TOP - AX_BOT])
axB = fig.add_axes([PANEL_B_X, AX_BOT, PANEL_WIDTH, AX_TOP - AX_BOT])
styleify(axA); styleify(axB)

# ---- Title block (shortened to fit; pre-wrapped) ----
fig.text(LEFT_X, TITLE_Y,
         'One word, four prices: how a single "healthcare deflator" hides a 2.6\u00d7 spread',
         fontsize=TITLE_SIZE, fontweight='bold', color=TEXT_DARK, ha='left', va='top')

ratios = {
    'kff':  p_kff.loc[2019]  / 100,
    'pceh': p_pceh.loc[2019] / 100,
    'cpim': p_cpim.loc[2019] / 100,
    'pce':  p_pce.loc[2019]  / 100,
}

fig.text(LEFT_X, SUB_Y,
         f'Cumulative growth 1988\u20132019: commercial premiums {ratios["kff"]:.1f}\u00d7  \u2022  '
         f'CPI medical (OOP) {ratios["cpim"]:.1f}\u00d7  \u2022  '
         f'PCE healthcare (administered) {ratios["pceh"]:.1f}\u00d7  \u2022  '
         f'headline PCE {ratios["pce"]:.1f}\u00d7.',
         fontsize=10.8, color=TEXT_MED, ha='left', va='top')

fig.text(LEFT_X, SUB_Y2,
         "Auten & Splinter deflate every group's nominal income by the bottom-most line. "
         "The bottom 50% spends 18\u201332% of consumption on the top three.",
         fontsize=10.8, color=TEXT_LIGHT, ha='left', va='top', style='italic')

# ---- Legend ----
legend_items = [
    ('Commercial premiums (KFF EHBS family)',           ALT_COLOR,  2.4),
    ('Headline PCE (A&S deflator)',                     GREY_DARK,  2.0),
    ('PCE Healthcare (administered prices)',            GREY_MED,   2.0),
    ('CPI Medical (out-of-pocket prices)',              GREY_LIGHT, 2.0),
]
handles = [Line2D([0], [0], color=c, lw=lw) for (_, c, lw) in legend_items]
labels  = [t for (t, _, _) in legend_items]
leg = fig.legend(handles, labels, ncol=4, loc='center left',
                 bbox_to_anchor=(LEFT_X, LEGEND_Y),
                 frameon=False, handlelength=2.2, handletextpad=0.5,
                 columnspacing=2.4, fontsize=10)
for txt in leg.get_texts():
    txt.set_color(TEXT_DARK)

# Panel titles
fig.text(PANEL_A_X, PT_Y, 'Cumulative price growth, 1988–2019 (1988 = 100)',
         fontsize=11, fontweight='bold', color=TEXT_DARK, ha='left', va='bottom')
fig.text(PANEL_B_X, PT_Y, 'Inflation rate, 5-year moving average (% per year)',
         fontsize=11, fontweight='bold', color=TEXT_DARK, ha='left', va='bottom')

# Panel A — cumulative
axA.plot(YEARS, p_kff,  color=ALT_COLOR,  lw=2.4, zorder=5)
axA.plot(YEARS, p_pce,  color=GREY_DARK,  lw=2.0, zorder=4)
axA.plot(YEARS, p_pceh, color=GREY_MED,   lw=2.0, zorder=3)
axA.plot(YEARS, p_cpim, color=GREY_LIGHT, lw=2.0, zorder=2)

axA.set_xlim(1988, 2022.5)
axA.set_ylim(80, 1000)
axA.set_yticks([100, 200, 300, 400, 500, 600, 700, 800, 900])
axA.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'{int(x)}'))
axA.set_xticks([1988, 1995, 2000, 2005, 2010, 2015, 2019])
axA.set_xticklabels(['1988', '1995', '2000', '2005', '2010', '2015', '2019'])
axA.axhline(100, color=TEXT_LIGHT, lw=0.6, ls=(0, (3, 3)), zorder=1)

endpoints_A = [
    (p_kff.loc[2019],  ALT_COLOR,  'bold'),
    (p_cpim.loc[2019], GREY_LIGHT, 'normal'),
    (p_pceh.loc[2019], GREY_MED,   'normal'),
    (p_pce.loc[2019],  GREY_DARK,  'normal'),
]
for (yv, c, w) in endpoints_A:
    axA.scatter([2019], [yv], s=36, color=c, edgecolor='white', linewidth=1.0, zorder=6)
sorted_A = sorted(endpoints_A, key=lambda x: -x[0])
prev_y = None
for (yv, c, w) in sorted_A:
    yshow = yv
    if prev_y is not None and prev_y - yshow < 50:
        yshow = prev_y - 50
    axA.text(2019.6, yshow, f'{int(round(yv))}', ha='left', va='center',
             color=c, fontsize=9.5, fontweight=w)
    prev_y = yshow

# Panel B — inflation rate MA
axB.plot(YEARS, i_kff,  color=ALT_COLOR,  lw=2.4, zorder=5)
axB.plot(YEARS, i_pce,  color=GREY_DARK,  lw=2.0, zorder=4)
axB.plot(YEARS, i_pceh, color=GREY_MED,   lw=2.0, zorder=3)
axB.plot(YEARS, i_cpim, color=GREY_LIGHT, lw=2.0, zorder=2)

axB.set_xlim(1988, 2022.5)
axB.set_ylim(0, 14.0)
axB.set_yticks([0, 2, 4, 6, 8, 10, 12, 14])
axB.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'{int(x)}%'))
axB.set_xticks([1988, 1995, 2000, 2005, 2010, 2015, 2019])
axB.set_xticklabels(['1988', '1995', '2000', '2005', '2010', '2015', '2019'])

def last_valid(s):
    return s.dropna().iloc[-1], s.dropna().index[-1]

ep = []
for s, c, w in [
    (i_kff,  ALT_COLOR,  'bold'),
    (i_pceh, GREY_MED,   'normal'),
    (i_cpim, GREY_LIGHT, 'normal'),
    (i_pce,  GREY_DARK,  'normal'),
]:
    val, yr = last_valid(s)
    ep.append((val, yr, c, w))

for (val, yr, c, w) in ep:
    axB.scatter([yr], [val], s=36, color=c, edgecolor='white', linewidth=1.0, zorder=6)

ep.sort(key=lambda x: -x[0])
prev_y = None
for (val, yr, c, w) in ep:
    yshow = val
    if prev_y is not None and prev_y - yshow < 0.55:
        yshow = prev_y - 0.55
    axB.text(yr + 0.6, yshow, f'{val:.1f}%', ha='left', va='center',
             color=c, fontsize=9.5, fontweight=w)
    prev_y = yshow

# Footer
footer_lines = [
    ("Note: KFF EHBS measures family-coverage premiums, which bundle price growth with utilization, quality, mandates, and admin/profit loading.",
     TEXT_MED, 'italic'),
    ("BEA PCE Healthcare is price-only and weighted toward administered (Medicare/Medicaid) prices. The alpha-blend parameter (alpha=0.5) splits the difference for commercial premiums.",
     TEXT_MED, 'italic'),
    ("Sources: FRED DHLCRG3A086NBEA (BEA PCE Healthcare); FRED CPIMEDNS (BLS CPI Medical); KFF Employer Health Benefits Survey 1999-2025; HIAA Employer Survey 1988.",
     TEXT_LIGHT, 'normal'),
    ("Auten & Splinter (2024), \"Income Inequality in the United States,\" Journal of Political Economy 132(7).",
     TEXT_LIGHT, 'normal'),
]
y_cursor = 0.040
LINE_GAP = 0.024
for (text, color, style_) in footer_lines[::-1]:
    fig.text(LEFT_X, y_cursor, text, fontsize=8.0,
             color=color, style=style_, ha='left', va='bottom')
    y_cursor += LINE_GAP

add_outer_frame(fig)
out_path = str(OUTPUTS_DIR / 'AS_deflator_2views_v6.png')
fig.savefig(out_path, dpi=200, facecolor='white', bbox_inches=None)
plt.close(fig)
print(f'Saved: {out_path}')
