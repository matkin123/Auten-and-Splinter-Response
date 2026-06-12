"""
Group-specific blended administered-δ sweep (endpoint-only, scipy-free). ADR-0019.

Question. ADR-0017 pinned δ_Medicare ≈ 0.25 pp/yr (Medicare administered price growth
below BEA all-payer PCE-Health, 2000→2019) from primary CMS series, but the model
applies that *single* δ to the COMBINED admin leg (admin = Medicare + Medicaid + Other),
silently assuming δ_Medicaid = δ_Medicare = 0.25. Under that uniform assumption the
cross-group wedge spread collapsed to ~0.37pp on the 2000 base and the "Q1/Medicaid
hardest" ranking vanished. δ_Medicaid is UNIDENTIFIED (no national annual Medicaid price
series — the Session 3 coverage failure), but institutional mechanics (no statutory
Medicaid escalator; cuts/freezes in the 2001–03 and 2008–12 state-budget crises; MCO
capitation pressure) all point to δ_Medicaid ≥ δ_Medicare, which would load onto the
Medicaid-heavy bottom group and re-open the spread.

This script splits each group's admin leg into Medicare/Medicaid/Other sub-shares
(SP.admin_subshares, MEPS-observed at 2000/2019), forms the group-specific blend
    δ_g = w_med,g·δ_Medicare + w_mcd,g·δ_Medicaid + w_oth,g·δ_Medicare   (Other ≈ Medicare),
and SWEEPS δ_Medicaid from 0.25 (parity) → 0.8, reporting each group's 2000→2019 wedge
and the threshold (if any) at which Q1 overtakes Q3.

ENDPOINT-ONLY (base → 2019), which is EXACT for the headline wedge: the cubic-spline
interpolation in shares_and_payer.build_* moves only intermediate years, never the
anchor years the gap is computed from, and δ_g is a constant per-group differential.
No scipy / pandas / matplotlib needed (all broken in the current conda env, NumPy 2.4.4
ABI break). Emits the sweep CSV + an ASCII chart; the publication PNG is rendered by
src/blended_delta_chart.py once the env is repaired.

Run:  python scripts/blended_admin_sensitivity.py
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

import sys
sys.path.insert(0, str(SRC))

import shares_and_payer as SP          # noqa: E402  (anchor dicts + admin_subshares are scipy-free)
import prices_real as P                # noqa: E402

ln = math.log
exp = math.exp

ANCHOR_YEARS = [1988, 2000, 2019]
ALPHA = 0.50
SCENARIO = "dickman_revised"
GROUPS = ["Q1", "Q2", "Q3", "B50"]
BASE_YEARS = [1988, 2000]

DELTA_MEDICARE = 0.25                   # fixed, primary-series (ADR-0017)
NAMED = [0.25, 0.5, 0.8]                # ADR-0017 Medicaid brackets
SWEEP = [round(0.25 + 0.025 * i, 3) for i in range(int((0.8 - 0.25) / 0.025) + 1)]

# ---- price endpoints (2019 = 100 except pce) ----
def at(series, y):
    return float(series.loc[y])

pce_health = {y: at(P.pce_health, y) for y in ANCHOR_YEARS}
cpi_med = {y: at(P.cpi_med, y) for y in ANCHOR_YEARS}
comm = {y: at(P.commercial_nominal, y) for y in ANCHOR_YEARS}
s_health = {y: at(P.s_health_aggregate, y) for y in ANCHOR_YEARS}


def read_csv_year_map(path, col):
    out = {}
    with open(path) as f:
        for row in csv.DictReader(f):
            out[int(float(row["year"]))] = float(row[col])
    return out

pce = read_csv_year_map(ROOT / "data/raw/pce_deflator.csv", "PCE")
inc = {g: read_csv_year_map(ROOT / "data/raw/income_at.csv", g) for g in GROUPS}

# ---- anchors (endpoints only) ----
hs_src = SP.hs_anchors_dickman if SCENARIO == "dickman_revised" else SP.hs_anchors_transfer_v5
payer_src = SP.payer_anchors_dickman if SCENARIO == "dickman_revised" else SP.payer_anchors_transfer_v5
SUB = SP.admin_subshares(SCENARIO)      # {g: (w_med, w_mcd, w_oth)}


def delta_g(g, delta_mcd):
    w_med, w_mcd, w_oth = SUB[g]
    return w_med * DELTA_MEDICARE + w_mcd * delta_mcd + w_oth * DELTA_MEDICARE


def hs(g, y):
    return hs_src[g][ANCHOR_YEARS.index(y)]

def payer(g, y):
    i = ANCHOR_YEARS.index(y)
    a, c, o = payer_src[g]["admin"][i], payer_src[g]["commercial"][i], payer_src[g]["oop"][i]
    tot = a + c + o
    return a / tot, c / tot, o / tot

def admin_price(y, delta):
    return pce_health[y] * exp((delta / 100.0) * (2019 - y))

def comm_price(y, alpha):
    return exp(ln(comm[2019]) + alpha * (ln(comm[y]) - ln(comm[2019])))

def pce_ex_health(y):
    return exp((ln(pce[y]) - s_health[y] * ln(pce_health[y])) / (1 - s_health[y]))

def ghi(g, y, delta, alpha):
    a, c, o = payer(g, y)
    return exp(a * ln(admin_price(y, delta)) + c * ln(comm_price(y, alpha)) + o * ln(cpi_med[y]))

def alt(g, y, delta, alpha):
    h = hs(g, y)
    return exp(h * ln(ghi(g, y, delta, alpha)) + (1 - h) * ln(pce_ex_health(y)))

def gap_pp(g, base, delta_mcd, alpha=ALPHA):
    d = delta_g(g, delta_mcd)
    a_b, a_e = alt(g, base, d, alpha), alt(g, 2019, d, alpha)
    r_inc = inc[g][2019] / inc[g][base]
    return 100.0 * r_inc * (1 - (pce[2019] / pce[base]) * (a_b / a_e))

def as_growth(g, base):
    return 100.0 * (inc[g][2019] / inc[g][base] - 1)


def crossover_delta(base):
    """Smallest δ_Medicaid in [0.25, 0.8] where Q1's wedge >= Q3's (linear-interp on the
    sweep grid). Returns None if Q1 never overtakes Q3 in range."""
    prev = None
    for d in SWEEP:
        diff = gap_pp("Q1", base, d) - gap_pp("Q3", base, d)
        if diff >= 0:
            if prev is None:
                return d
            pd_, pdiff = prev
            return round(pd_ + (d - pd_) * (-pdiff) / (diff - pdiff), 3)
        prev = (d, diff)
    return None


def main():
    print(f"Blended admin-δ sweep  (α={ALPHA}, scenario={SCENARIO}, δ_Medicare={DELTA_MEDICARE} fixed, "
          f"endpoint-only)\n")
    print("admin sub-shares  (w_Medicare / w_Medicaid / w_Other,  MEPS 2000/2019 window-avg):")
    for g in GROUPS:
        w = SUB[g]
        print(f"   {g:4} {w[0]:.3f} / {w[1]:.3f} / {w[2]:.3f}")

    print("\nblended δ_g (pp/yr) at the three named δ_Medicaid:")
    print(f"   {'group':5}" + "".join(f"  δMcd={d}".rjust(12) for d in NAMED))
    for g in GROUPS:
        print(f"   {g:5}" + "".join(f"{delta_g(g, d):12.3f}" for d in NAMED))

    for base in BASE_YEARS:
        print(f"\n{'='*70}\nBASE {base} -> 2019   wedge gap_pp by δ_Medicaid\n{'='*70}")
        hdr = f"{'group':5}" + "".join(f"  δMcd={d}".rjust(11) for d in NAMED)
        print(hdr)
        for g in GROUPS:
            print(f"{g:5}" + "".join(f"{gap_pp(g, base, d):11.2f}" for d in NAMED))
        print("\nhardest-hit among Q1/Q2/Q3 and Q1-Q3 spread (+ => Q1 harder than Q3):")
        for d in NAMED:
            trio = {g: gap_pp(g, base, d) for g in ["Q1", "Q2", "Q3"]}
            winner = max(trio, key=trio.get)
            print(f"   δMcd={d}: hardest={winner}  (Q1={trio['Q1']:.2f}, Q2={trio['Q2']:.2f}, "
                  f"Q3={trio['Q3']:.2f}; Q1-Q3={trio['Q1']-trio['Q3']:+.2f}pp)")
        x = crossover_delta(base)
        if x is None:
            print(f"   Q1 never overtakes Q3 for δ_Medicaid in [0.25, 0.8].")
        else:
            print(f"   Q1 overtakes Q3 at δ_Medicaid ≈ {x}  (implied δ_Q1 ≈ {delta_g('Q1', x):.3f} pp/yr).")

    # ---- sweep CSV (full grid, both bases) ----
    out_csv = ROOT / "outputs" / "blended_admin_sweep.csv"
    out_csv.parent.mkdir(parents=True, exist_ok=True)
    with open(out_csv, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["base_year", "delta_medicaid"] + [f"gap_{g}" for g in GROUPS]
                   + [f"delta_{g}" for g in GROUPS])
        for base in BASE_YEARS:
            for d in SWEEP:
                w.writerow([base, d] + [f"{gap_pp(g, base, d):.4f}" for g in GROUPS]
                           + [f"{delta_g(g, d):.4f}" for g in GROUPS])
    print(f"\nwrote {out_csv.relative_to(ROOT)}  ({len(SWEEP)} δ_Medicaid x {len(BASE_YEARS)} bases)")

    # ---- ASCII chart (2000 base; the headline window) ----
    ascii_chart(2000)


def ascii_chart(base):
    print(f"\n{'='*70}\nASCII: 2000->2019 wedge (pp) vs δ_Medicaid   [headline window]\n{'='*70}")
    series = {g: [gap_pp(g, base, d) for d in SWEEP] for g in GROUPS}
    lo = min(min(v) for v in series.values())
    hi = max(max(v) for v in series.values())
    rows, width = 18, 56
    marks = {"Q1": "1", "Q2": "2", "Q3": "3", "B50": "B"}
    grid = [[" "] * width for _ in range(rows)]
    def yrow(val):
        return rows - 1 - int(round((val - lo) / (hi - lo) * (rows - 1)))
    def xcol(i):
        return int(round(i / (len(SWEEP) - 1) * (width - 1)))
    for g in GROUPS:
        for i, val in enumerate(series[g]):
            grid[yrow(val)][xcol(i)] = marks[g]
    for r in range(rows):
        yval = hi - (hi - lo) * r / (rows - 1)
        print(f"{yval:6.2f} |" + "".join(grid[r]))
    axis = "       +" + "-" * width
    print(axis)
    print(f"        {SWEEP[0]:<{width-4}.2f}{SWEEP[-1]:.2f}   (δ_Medicaid, pp/yr)")
    print("        legend: 1=Q1  2=Q2  3=Q3  B=B50")


if __name__ == "__main__":
    main()
