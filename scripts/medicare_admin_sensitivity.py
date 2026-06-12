"""
Medicare-administered-price sensitivity (endpoint-only, scipy-free).

Question (ADR-0017): the baseline uses BEA PCE-Healthcare (DHLCRG, all-payer,
x2.68 1988->2019) as the *administered* price proxy. But BEA PCE-Healthcare is
an ALL-PAYER index — it embeds commercial prices — so it overstates the growth
of genuinely administered (Medicare/Medicaid fee-schedule) prices. A true
Medicare price index grew SLOWER (ACA productivity adjustments, statutory
updates, near-flat physician conversion factor). See ADR-0017 / critique U10.

This script re-prices the *admin* leg of each group's healthcare basket with a
Medicare-specific path = BEA discounted by a constant differential delta (pp/yr),
holding everything else fixed, and reports the headline wedge. It is ENDPOINT-ONLY
(1988/2000 -> 2019), which is exact for the headline because the cubic-spline
interpolation in shares_and_payer.build_* affects only intermediate years, never
the anchor years that the 1988->2019 / 2000->2019 gap is computed from. It
therefore needs no scipy and runs in the broken-scipy conda env.

It is a verification artifact. The permanent wiring is in
prices_real.medicare_admin_price() + deflators.build_deflators(admin_price_source=).

Run:  python scripts/medicare_admin_sensitivity.py
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

import sys
sys.path.insert(0, str(SRC))

# Anchor dicts are plain module-level dicts; scipy is lazy-imported inside the
# build_* functions, so importing the module does NOT trigger the broken scipy.
import shares_and_payer as SP          # noqa: E402
import prices_real as P                # noqa: E402

ln = math.log
exp = math.exp

ANCHOR_YEARS = [1988, 2000, 2019]
ALPHA = 0.50
SCENARIO = "dickman_revised"
GROUPS = ["Q1", "Q2", "Q3", "B50"]
BASE_YEARS = [1988, 2000]

# Medicare-vs-BEA-all-payer administered-price growth differential (pp/yr).
# delta = 0.0 reproduces the BEA baseline exactly. delta = 0.25 is the
# PRIMARY-SERIES Medicare estimate (CMS actual market-basket updates + PFS
# conversion factor x NHE weights vs BEA PCE-Health; see ADR-0017 and
# scripts/medicare_delta_primary.py). 0.5 / 0.8 are upper sensitivities that
# the absent national Medicaid price series cannot rule out (Medicaid-discount
# scenarios). See ADR-0017.
DELTAS = [0.0, 0.25, 0.5, 0.8]

# ---- price endpoints (2019 = 100 except pce) ----
def at(series, y):
    return float(series.loc[y])

pce_health = {y: at(P.pce_health, y) for y in ANCHOR_YEARS}        # BEA all-payer admin proxy
cpi_med = {y: at(P.cpi_med, y) for y in ANCHOR_YEARS}             # OOP proxy
comm = {y: at(P.commercial_nominal, y) for y in ANCHOR_YEARS}     # KFF premiums (nominal)
s_health = {y: at(P.s_health_aggregate, y) for y in ANCHOR_YEARS}

# pce deflator + A&S income from the raw CSVs (csv module; no pandas needed)
def read_csv_year_map(path, col):
    out = {}
    with open(path) as f:
        r = csv.DictReader(f)
        for row in r:
            out[int(float(row["year"]))] = float(row[col])
    return out

pce = read_csv_year_map(ROOT / "data/raw/pce_deflator.csv", "PCE")
inc = {g: read_csv_year_map(ROOT / "data/raw/income_at.csv", g) for g in GROUPS}

# ---- anchors (endpoints only) ----
hs_src = SP.hs_anchors_dickman if SCENARIO == "dickman_revised" else SP.hs_anchors_transfer_v5
payer_src = SP.payer_anchors_dickman if SCENARIO == "dickman_revised" else SP.payer_anchors_transfer_v5

def hs(g, y):
    return hs_src[g][ANCHOR_YEARS.index(y)]

def payer(g, y):
    i = ANCHOR_YEARS.index(y)
    a = payer_src[g]["admin"][i]
    c = payer_src[g]["commercial"][i]
    o = payer_src[g]["oop"][i]
    tot = a + c + o
    return a / tot, c / tot, o / tot     # renormalize to 1 (matches build_payer)

# ---- admin price path: BEA, or Medicare = BEA discounted by delta pp/yr ----
def admin_price(y, delta):
    # admin_med[y] = pce_health[y] * exp((delta/100)*(2019 - y)); 2019 anchored = 100
    return pce_health[y] * exp((delta / 100.0) * (2019 - y))

def comm_price(y, alpha):
    return exp(ln(comm[2019]) + alpha * (ln(comm[y]) - ln(comm[2019])))

def pce_ex_health(y):
    # aggregate (national) ex-health decomposition — always BEA-based, unaffected
    # by the group admin proxy choice.
    return exp((ln(pce[y]) - s_health[y] * ln(pce_health[y])) / (1 - s_health[y]))

def ghi(g, y, delta, alpha):
    a, c, o = payer(g, y)
    return exp(a * ln(admin_price(y, delta)) + c * ln(comm_price(y, alpha)) + o * ln(cpi_med[y]))

def alt(g, y, delta, alpha):
    h = hs(g, y)
    return exp(h * ln(ghi(g, y, delta, alpha)) + (1 - h) * ln(pce_ex_health(y)))

def gap_pp(g, base, delta, alpha=ALPHA):
    a_b = alt(g, base, delta, alpha)
    a_e = alt(g, 2019, delta, alpha)
    r_inc = inc[g][2019] / inc[g][base]
    return 100.0 * r_inc * (1 - (pce[2019] / pce[base]) * (a_b / a_e))

def as_growth(g, base):
    return 100.0 * (inc[g][2019] / inc[g][base] - 1)


def main():
    print(f"Medicare-admin sensitivity  (alpha={ALPHA}, scenario={SCENARIO}, endpoint-only)\n")
    print("admin-price multiplier 1988->2019 by delta:")
    for d in DELTAS:
        tag = "BEA all-payer" if d == 0.0 else f"Medicare, -{d}pp/yr"
        print(f"   delta={d}: x{100/admin_price(1988, d):.3f}   ({tag})")
    print(f"   commercial @alpha={ALPHA}: x{100/comm_price(1988, ALPHA):.3f}")
    print(f"   OOP (CPI-Med):            x{100/cpi_med[1988]:.3f}")

    for base in BASE_YEARS:
        print(f"\n{'='*64}\nBASE {base} -> 2019\n{'='*64}")
        # gap_pp table
        hdr = f"{'group':5}" + "".join(f"  d={d:>3}".rjust(9) for d in DELTAS) + "   hardest?"
        print("\nwedge gap_pp:")
        print(hdr)
        for g in GROUPS:
            gaps = [gap_pp(g, base, d) for d in DELTAS]
            print(f"{g:5}" + "".join(f"{v:9.2f}" for v in gaps))
        # who is hit hardest among Q1/Q2/Q3 at each delta
        print("\nhardest-hit among Q1/Q2/Q3 (max gap):")
        for d in DELTAS:
            trio = {g: gap_pp(g, base, d) for g in ["Q1", "Q2", "Q3"]}
            winner = max(trio, key=trio.get)
            spread = trio["Q3"] - trio["Q1"]   # +ve => middle harder than bottom
            print(f"   delta={d}: hardest={winner}  "
                  f"(Q1={trio['Q1']:.2f}, Q2={trio['Q2']:.2f}, Q3={trio['Q3']:.2f}; "
                  f"Q3-Q1={spread:+.2f}pp)")
        # % dissolved at the primary-series Medicare central scenario delta=0.25
        print("\n% of A&S real growth dissolved (delta=0.25, primary-series Medicare):")
        for g in GROUPS:
            g25 = gap_pp(g, base, 0.25)
            print(f"   {g:4} {g25:5.2f}pp / {as_growth(g, base):5.1f}pp = {g25/as_growth(g, base)*100:4.1f}%")


if __name__ == "__main__":
    main()
