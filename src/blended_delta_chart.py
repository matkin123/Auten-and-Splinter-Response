"""
Chart: blended_admin_delta_sweep.png  (ADR-0019)

x-axis: δ_Medicaid swept 0.25 (parity with δ_Medicare) → 0.8.
y-axis: each group's 2000→2019 wedge (pp), so the reader sees exactly whether and
where the Medicaid-heavy bottom quintile (Q1) overtakes the commercially-exposed
middle (Q3) as δ_Medicaid climbs.

Reads outputs/blended_admin_sweep.csv (written by scripts/blended_admin_sensitivity.py
— scipy-free). This renderer needs matplotlib, which is currently broken by the same
NumPy 2.4.4 ABI break as pytest; run once the env is repaired (Makefile `charts`).

Run:  python src/blended_delta_chart.py
"""
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import OUTPUTS_DIR  # noqa: E402
from style import apply_rc, styleify, add_outer_frame, TEXT_DARK, TEXT_MED  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SWEEP_CSV = ROOT / "outputs" / "blended_admin_sweep.csv"
BASE = 2000
GROUPS = ["Q1", "Q2", "Q3", "B50"]
GROUP_COLOR = {"Q1": "#c0392b", "Q2": "#e08a4b", "Q3": "#2c6e8f", "B50": "#5a5a5a"}
GROUP_LABEL = {"Q1": "Q1 (mostly Medicaid)", "Q2": "Q2 (mixed)",
               "Q3": "Q3 (mostly ESI/Medicare)", "B50": "B50 (pop-weighted)"}


def load(base):
    xs, ys = [], {g: [] for g in GROUPS}
    with open(SWEEP_CSV) as f:
        for r in csv.DictReader(f):
            if int(r["base_year"]) != base:
                continue
            xs.append(float(r["delta_medicaid"]))
            for g in GROUPS:
                ys[g].append(float(r[f"gap_{g}"]))
    return xs, ys


def main():
    apply_rc()
    xs, ys = load(BASE)
    fig, ax = plt.subplots(figsize=(8.0, 6.0))
    for g in GROUPS:
        lw = 2.6 if g != "B50" else 1.8
        ls = "-" if g != "B50" else "--"
        ax.plot(xs, ys[g], ls, color=GROUP_COLOR[g], lw=lw, label=GROUP_LABEL[g], zorder=4)
        ax.annotate(g, (xs[-1], ys[g][-1]), xytext=(6, 0), textcoords="offset points",
                    color=GROUP_COLOR[g], fontsize=9, va="center", fontweight="bold")
    ax.axvline(0.25, color=TEXT_MED, lw=0.8, ls=":", zorder=2)
    ax.annotate("parity\n(default headline,\nδ_Medicaid = δ_Medicare)", (0.25, ax.get_ylim()[0]),
                xytext=(0.262, 0.6), textcoords=("data", "axes fraction"),
                fontsize=8, color=TEXT_MED)
    styleify(ax)
    ax.set_xlabel("δ_Medicaid  (pp/yr below BEA all-payer;  δ_Medicare fixed at 0.25)", fontsize=10)
    ax.set_ylabel("2000→2019 wedge (pp of A&S real growth dissolved)", fontsize=10)
    ax.set_title("Letting Medicaid prices grow slower does NOT reopen the bottom as hardest-hit",
                 fontsize=13, fontweight="bold", color=TEXT_DARK, loc="left")
    ax.text(0.0, 1.015,
            "A larger Medicaid discount shrinks the Medicaid-heavy Q1 wedge and widens the "
            "Q3/ESI middle-squeeze.",
            transform=ax.transAxes, fontsize=9.5, style="italic", color=TEXT_MED)
    ax.legend(loc="lower left", fontsize=8.5)
    fig.text(0.5, 0.012,
             "Source: MEPS HC source-of-payment admin sub-shares (2000/2019); ADR-0017 "
             "δ_Medicare = 0.25 from CMS primary series; ADR-0019. α=0.5, dickman_revised.",
             ha="center", fontsize=7.5, style="italic", color=TEXT_MED)
    add_outer_frame(fig)
    fig.subplots_adjust(top=0.88, bottom=0.10, left=0.10, right=0.94)
    out = OUTPUTS_DIR / "blended_admin_delta_sweep.png"
    fig.savefig(out)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
