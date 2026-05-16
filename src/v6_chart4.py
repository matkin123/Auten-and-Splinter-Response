"""
Chart 4: AS_healthcare_mix_bottom50_v6.png

Updated for the Q1/Q2/Q3/B50 redesign (was D5/D3+D4/D1+D2 in V5).

Story (FT/Silver Bulletin sensibility): the visualization is the argument.
Q3's healthcare bill is 73% commercial premiums in 2019 — a category that grew
9.4× since 1988. Q1's is 78% administered — a category that grew 2.7×. A single
deflator buries this divergence under the aggregate.
"""
import pickle
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from paths import DATA_PKL, INCOME_DATA_PKL, OUTPUTS_DIR
from style import (
    ALT_COLOR, ADMIN_GREY, OOP_GREY,
    TEXT_DARK, TEXT_MED, TEXT_LIGHT, FRAME,
    TITLE_SIZE, LEFT_X,
    SP_TITLE_TO_SUB1, SP_SUB1_TO_SUB2, SP_SUB_TO_LEGEND, SP_LEGEND_TO_NEXT,
    apply_rc, add_outer_frame, to_frac,
)

apply_rc()

with open(DATA_PKL, 'rb') as f:
    D = pickle.load(f)
payer = D['payer']

# ---- 2019 data, top-to-bottom from poorest to median ----
groups = ['Q1', 'Q2', 'Q3', 'B50']
labels = [
    'Bottom quintile\n(P0\u201320)',
    'Second quintile\n(P20\u201340)',
    'Middle quintile\n(P40\u201360)',
    'Bottom 50%\n(pop-weighted)',
]
admin = [round(payer[g].loc[2019, 'admin']      * 100) for g in groups]
comm  = [round(payer[g].loc[2019, 'commercial'] * 100) for g in groups]
oop   = [round(payer[g].loc[2019, 'oop']        * 100) for g in groups]
# Make rows sum to exactly 100
for i in range(len(groups)):
    diff = 100 - (admin[i] + comm[i] + oop[i])
    if diff != 0:
        oop[i] += diff

# ---- Figure ----
FIG_W, FIG_H = 13.0, 7.6
fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor='white')
fH = FIG_H

# ---- Layout: top stack uses absolute fractions so the extra subtitle line
# doesn't collide with the legend below. ----
TITLE_Y    = 0.935
SUB_Y0     = 0.890   # "How each group's..."
SUB_Y1     = 0.858   # "The poorest quintile..."  line 1
SUB_Y2     = 0.835   # ".. through commercial premiums (9.4×)" line 2
SUB_Y3     = 0.808   # italic disclaimer
LEGEND_Y   = 0.770
PANEL_TOP  = 0.720

PANEL_LEFT   = 0.215
PANEL_RIGHT  = 0.965
PANEL_BOTTOM = 0.225
ax = fig.add_axes([PANEL_LEFT, PANEL_BOTTOM,
                   PANEL_RIGHT - PANEL_LEFT, PANEL_TOP - PANEL_BOTTOM])

for s in ['top', 'right', 'bottom', 'left']:
    ax.spines[s].set_visible(False)
ax.tick_params(axis='both', length=0, pad=10)
ax.set_xticks([])
n = len(groups)
ax.set_yticks(range(n))
ax.set_yticklabels(labels, fontsize=10.8, color=TEXT_DARK)
ax.set_xlim(0, 100)
ax.set_ylim(-0.6, n - 1 + 0.6)
ax.invert_yaxis()

BAR_HEIGHT = 0.62
for i in range(n):
    y = i
    ax.barh(y, admin[i], left=0,
            height=BAR_HEIGHT, color=ADMIN_GREY, edgecolor='white', linewidth=1.5, zorder=3)
    ax.barh(y, comm[i], left=admin[i],
            height=BAR_HEIGHT, color=ALT_COLOR, edgecolor='white', linewidth=1.5, zorder=3)
    ax.barh(y, oop[i], left=admin[i] + comm[i],
            height=BAR_HEIGHT, color=OOP_GREY, edgecolor='white', linewidth=1.5, zorder=3)

    def label_seg(x_center, val):
        if val >= 5:
            ax.text(x_center, y, f'{val}%', ha='center', va='center',
                    fontsize=12, fontweight='bold', color='white', zorder=5)
    label_seg(admin[i] / 2, admin[i])
    label_seg(admin[i] + comm[i] / 2, comm[i])
    label_seg(admin[i] + comm[i] + oop[i] / 2, oop[i])

# ---- Title block ----
fig.text(LEFT_X, TITLE_Y,
         "Same word, different price tag",
         fontsize=TITLE_SIZE, fontweight='bold', color=TEXT_DARK, ha='left', va='top')

fig.text(LEFT_X, SUB_Y0,
         "How each group's 2019 healthcare bill breaks down by payer.",
         fontsize=11.5, color=TEXT_MED, ha='left', va='top')

fig.text(LEFT_X, SUB_Y1,
         "The poorest quintile is paid for almost entirely through administered prices (Medicare/Medicaid,",
         fontsize=10.8, color=TEXT_MED, ha='left', va='top')

fig.text(LEFT_X, SUB_Y2,
         "up 2.7\u00d7 since 1988). The middle quintile pays through commercial premiums (7.0\u00d7).",
         fontsize=10.8, color=TEXT_MED, ha='left', va='top')

fig.text(LEFT_X, SUB_Y3,
         "Imputed Medicare/Medicaid value and full employer-paid premiums included, per A&S broad-income definition.",
         fontsize=10.8, color=TEXT_LIGHT, ha='left', va='top', style='italic')

# ---- Legend (compact labels so all three fit on one row) ----
legend_items = [
    ('Administered prices  (Medicare/Medicaid)',    ADMIN_GREY),
    ('Commercial premiums  (employer-sponsored)',   ALT_COLOR),
    ('Out-of-pocket  (deductibles, copays)',        OOP_GREY),
]
handles = [mpatches.Patch(color=c) for (_, c) in legend_items]
labels_leg = [t for (t, _) in legend_items]
leg = fig.legend(handles=handles, labels=labels_leg, loc='center left',
                 bbox_to_anchor=(LEFT_X, LEGEND_Y), ncol=3,
                 frameon=False, handlelength=1.4, handletextpad=0.6, columnspacing=2.8,
                 fontsize=10.0)
for txt in leg.get_texts():
    txt.set_color(TEXT_DARK)

# ---- Footer ----
footer_lines = [
    ("Note: Shares are of *total* group healthcare value (including imputed third-party payments), not household out-of-pocket.",
     TEXT_MED, 'italic'),
    ("Sources: Dickman et al. (Health Affairs 2016) 1987 NMES quintile payer mix; AHRQ MEPS HC 2000; CBO (2018) DHI exhibit 3 for 2019 anchors.",
     TEXT_MED, 'italic'),
    ("Weights interpolated by cubic spline between 1988, 2000, 2019 anchors. B50 is the population-weighted aggregate.",
     TEXT_LIGHT, 'normal'),
    ("Price ratios from FRED DHLCRG3A086NBEA (BEA PCE Healthcare), CPIMEDNS (BLS CPI Medical), and KFF EHBS family premiums (HIAA 1988).",
     TEXT_LIGHT, 'normal'),
    ("Auten, G. & Splinter, D. (2024), \u201cIncome Inequality in the United States,\u201d Journal of Political Economy 132(7), 2179\u20132227.",
     TEXT_LIGHT, 'normal'),
]
y_cursor = 0.030
LINE_GAP = 0.020
for (text, color, style_) in footer_lines[::-1]:
    fig.text(LEFT_X, y_cursor, text, fontsize=8.0,
             color=color, style=style_, ha='left', va='bottom')
    y_cursor += LINE_GAP

add_outer_frame(fig)
out_path = str(OUTPUTS_DIR / 'AS_healthcare_mix_bottom50_v6.png')
fig.savefig(out_path, dpi=200, facecolor='white', bbox_inches=None)
plt.close(fig)
print(f'Saved: {out_path}')
