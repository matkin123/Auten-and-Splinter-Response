"""
Window-shift headline verifier (endpoint-only, pure stdlib — NO pandas/numpy/scipy).

ADR-0016 retires 1988->2019 as the headline window and adopts 2000->2019. This
script recomputes the BEA-baseline headline wedge for BOTH windows so the new
CLAUDE.md headline table can be re-pointed with verified numbers.

Why this is exact and needs no scipy: the headline gap is computed only at the
ANCHOR years (1988, 2000, 2019). At an anchor year the cubic-spline payer-mix /
hs series in src/shares_and_payer.py pass exactly through the anchor values — the
spline only moves intermediate years. So the endpoint wedge depends on nothing the
spline touches, and can be reproduced from the anchor dicts + Tier-A price endpoints
with plain arithmetic.

Why pure stdlib (not even the existing scripts/medicare_admin_sensitivity.py): the
conda env has a NumPy 2.4.4 ABI break that takes down not just scipy but pandas /
pyarrow / numexpr, so `import prices_real` (which imports pandas) fails. This script
reads the raw CSVs with the csv module and transcribes the anchor dicts, so it runs
in the broken env. It mirrors src/deflators.build_deflators (admin_price_source='bea',
alpha=0.50, scenario='dickman_revised') at the endpoints exactly.

Run:  python scripts/window_shift_verify.py
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"

ln = math.log
exp = math.exp

ALPHA = 0.50
GROUPS = ["Q1", "Q2", "Q3", "B50"]
ANCHOR_YEARS = [1988, 2000, 2019]
WINDOWS = [1988, 2000]  # base years; 2019 is always the endpoint


# ---- raw CSV readers (csv module only) -------------------------------------
def read_col(path, col):
    out = {}
    with open(path) as f:
        for row in csv.DictReader(f):
            out[int(float(row["year"]))] = float(row[col])
    return out


def rebased_2019(raw):
    """Normalize an index series so 2019 = 100 (matches src/prices_real.py)."""
    k = 100.0 / raw[2019]
    return {y: v * k for y, v in raw.items()}


# Index price series — normalized to 2019 = 100 exactly as prices_real.py does.
pce_health = rebased_2019(read_col(RAW / "pce_health_raw.csv", "pce_health_2017base"))
cpi_med = rebased_2019(read_col(RAW / "cpi_med_raw.csv", "cpi_med_19821984base"))
comm = rebased_2019(read_col(RAW / "kff_family_premium.csv", "family_premium_nominal"))
# Shares, deflator, income are used at native scale.
s_health = read_col(RAW / "pce_nominal_and_share.csv", "s_health_aggregate")
pce = read_col(RAW / "pce_deflator.csv", "PCE")
inc = {g: read_col(RAW / "income_at.csv", g) for g in GROUPS}

# ---- anchor dicts transcribed from src/shares_and_payer.py (dickman_revised) --
# No CSV exists for these; they live only in the module source. Order: [1988, 2000, 2019].
PAYER = {
    "Q1":  {"admin": [0.50, 0.725, 0.802], "commercial": [0.20, 0.127, 0.139], "oop": [0.30, 0.148, 0.059]},
    "Q2":  {"admin": [0.30, 0.569, 0.615], "commercial": [0.45, 0.254, 0.274], "oop": [0.25, 0.177, 0.111]},
    "Q3":  {"admin": [0.18, 0.365, 0.410], "commercial": [0.55, 0.444, 0.458], "oop": [0.27, 0.190, 0.132]},
    "B50": {"admin": [0.36, 0.591, 0.649], "commercial": [0.37, 0.241, 0.257], "oop": [0.27, 0.168, 0.095]},
}
# Q3 2000/2019 revised by ADR-0020 (was [0.155, 0.180, 0.165]): the falling pair
# conflicted in sign with every observed 2000->2019 series; re-derived from CBO
# Pub 59509 + MEPS OOP shares. Q3 wedge moves accordingly (see scripts/hs_shape_verify.py).
HS = {"Q1": [0.200, 0.255, 0.322], "Q2": [0.175, 0.225, 0.277],
      "Q3": [0.155, 0.140, 0.187], "B50": [0.175, 0.225, 0.290]}


def payer(g, y):
    i = ANCHOR_YEARS.index(y)
    a, c, o = PAYER[g]["admin"][i], PAYER[g]["commercial"][i], PAYER[g]["oop"][i]
    tot = a + c + o
    return a / tot, c / tot, o / tot   # renormalize to sum 1 (matches build_payer)


def hs(g, y):
    return HS[g][ANCHOR_YEARS.index(y)]


# ---- model (src/deflators.build_deflators, admin='bea', endpoints only) -----
def comm_price(y):
    return exp(ln(comm[2019]) + ALPHA * (ln(comm[y]) - ln(comm[2019])))


def pce_ex_health(y):
    return exp((ln(pce[y]) - s_health[y] * ln(pce_health[y])) / (1 - s_health[y]))


def ghi(g, y):
    a, c, o = payer(g, y)
    return exp(a * ln(pce_health[y]) + c * ln(comm_price(y)) + o * ln(cpi_med[y]))


def alt(g, y):
    h = hs(g, y)
    return exp(h * ln(ghi(g, y)) + (1 - h) * ln(pce_ex_health(y)))


def gap_pp(g, base):
    # real_pce indexed to base, at 2019:  100 * inc[2019]/inc[base]
    # real_alt indexed to base, at 2019:  100 * (inc19*pce19/alt19) / (incb*pceb/altb)
    r_inc = inc[g][2019] / inc[g][base]
    return 100.0 * r_inc * (1 - (pce[2019] / pce[base]) * (alt(g, base) / alt(g, 2019)))


def as_growth(g, base):
    return 100.0 * (inc[g][2019] / inc[g][base] - 1)


def main():
    print(f"Window-shift verifier  (alpha={ALPHA}, scenario=dickman_revised, "
          f"admin=BEA all-payer, endpoint-only, pure stdlib)\n")
    print("price multipliers -> 2019:")
    print(f"   BEA PCE-Health     x{100/pce_health[1988]:.3f} (1988)   x{100/pce_health[2000]:.3f} (2000)")
    print(f"   commercial @a=0.5  x{100/comm_price(1988):.3f} (1988)   x{100/comm_price(2000):.3f} (2000)")
    print(f"   CPI-Med (OOP)      x{100/cpi_med[1988]:.3f} (1988)   x{100/cpi_med[2000]:.3f} (2000)")

    for base in WINDOWS:
        label = "HEADLINE" if base == 2000 else "legacy sensitivity"
        print(f"\n{'='*60}\nBASE {base} -> 2019   [{label}]\n{'='*60}")
        print(f"{'group':6}{'wedge_pp':>10}{'AS_growth':>11}{'% dissolved':>13}")
        for g in GROUPS:
            gp = gap_pp(g, base)
            ag = as_growth(g, base)
            print(f"{g:6}{gp:10.2f}{ag:11.1f}{gp/ag*100:12.1f}%")


if __name__ == "__main__":
    main()
