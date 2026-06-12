"""
Primary-series estimate of delta_Medicare (ADR-0017 upgrade, Session 3-B).

Per docs/ADMIN_PRICE_COVERAGE.md Section 5: the Medicare slice of the administered
leg is now PRICEABLE from primary CMS series, so delta for the Medicare portion no
longer has to be literature-anchored. This script builds a Medicare administered-
price composite 2000->2019 from:

  - CMS "Actual Regulation Market Basket Updates" (final-rule payment updates):
    raw Market Basket Update pre-FY2012, "Market Basket Update less Productivity
    Adjustment" from FY2012 onward (ACA s.3401), with documented forecast-error
    finals. Source file:
      data/raw/mbu_extract/Summary Web Table -- Actual (2025Q3).csv
  - PFS physician CONVERSION FACTOR actual updates (NOT the MEI) from the AMA
    "History of the Medicare Conversion Factor Under the SGR", Table 10-3 +
    narrative. Source file: data/raw/ama_medicare_conversion_factor_history.pdf
  - NHE Medicare-by-setting weights (docs/ADMIN_PRICE_COVERAGE.md Section 1,
    from CMS NHE2024.csv), 4 priced legs renormalized, Part D excluded.

It then compares the composite to BEA PCE-Health (FRED DHLCRG3A086NBEA, the
all-payer index the model uses as the admin proxy) over 2000->2019 and reports
  delta_Medicare = (ln(BEA_mult) - ln(Medicare_mult)) / 19   (pp/yr).

scipy-free / pandas-free (pure csv + math): runs in the broken-scipy conda env.

Run:  python scripts/medicare_delta_primary.py
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

YEARS = list(range(2001, 2020))   # updates applied to a 2000=100 index

# ----------------------------------------------------------------------
# 1) Payment-update series per priced setting (percent/yr), 2001..2019.
#    raw Market Basket Update pre-2012 (pre-2015 for HHA, no productivity adj
#    existed then), "less Productivity Adjustment" thereafter; documented
#    forecast-error finals folded in (SNF FY11->1.7, FY14->1.3, FY16->1.2).
# ----------------------------------------------------------------------
# Inpatient (IPPS) and Outpatient (OPPS) hospital MB updates are identical in
# every window year, so the IPPS+OPPS hospital leg == this single series.
hospital = {
    2001: 3.4, 2002: 3.3, 2003: 3.5, 2004: 3.4, 2005: 3.3, 2006: 3.7,
    2007: 3.4, 2008: 3.3, 2009: 3.6, 2010: 2.1, 2011: 2.6,
    2012: 2.0, 2013: 1.9, 2014: 2.0, 2015: 2.4, 2016: 1.9, 2017: 2.4,
    2018: 2.1, 2019: 2.1,
}
# SNF PPS (nursing). FY04 carries an ambiguous +3.26 forecast-error footnote
# with no stated final; table value 3.0 used and the ambiguity flagged (5% leg,
# sub-0.01pp/yr effect on delta).
nursing = {
    2001: 3.161, 2002: 3.3, 2003: 3.1, 2004: 3.0, 2005: 2.8, 2006: 3.1,
    2007: 3.1, 2008: 3.3, 2009: 3.4, 2010: 2.2, 2011: 1.7,
    2012: 1.7, 2013: 1.8, 2014: 1.3, 2015: 2.0, 2016: 1.2, 2017: 2.4,
    2018: 2.0, 2019: 2.0,
}
# Home Health PPS (eff. Oct 2000; table starts FY02). 2001 backfilled with the
# hospital MB per the statutory basis of the era (ADR-0011 estimate flag).
# Productivity adjustment begins CY2015 (ACA, later phase-in than the others).
home_health = {
    2001: 3.4, 2002: 3.6, 2003: 3.2, 2004: 3.3, 2005: 3.1, 2006: 3.6,
    2007: 3.3, 2008: 3.0, 2009: 2.9, 2010: 2.0, 2011: 2.1,
    2012: 2.4, 2013: 2.3, 2014: 2.3, 2015: 2.1, 2016: 1.9, 2017: 2.5,
    2018: 1.9, 2019: 2.2,
}
# Physician: ACTUAL PFS conversion-factor updates (AMA Table 10-3 + narrative),
# excluding budget-neutrality / misvalued-code adjustments. NOT the MEI.
physician = {
    2001: 4.5, 2002: -5.4, 2003: 1.6, 2004: 1.5, 2005: 1.5, 2006: 0.0,
    2007: 0.0, 2008: 0.5, 2009: 1.1, 2010: 2.2, 2011: 0.0,
    2012: 0.0, 2013: 0.0, 2014: 0.5, 2015: 0.5, 2016: 0.5, 2017: 0.5,
    2018: 0.5, 2019: 0.5,
}

LEGS = {
    "hospital": hospital,
    "physician": physician,
    "nursing": nursing,
    "home_health": home_health,
}

# ----------------------------------------------------------------------
# 2) NHE Medicare-by-setting weights ($M), 4 priced legs, Part D excluded.
#    docs/ADMIN_PRICE_COVERAGE.md Section 1 (from CMS NHE2024.csv).
# ----------------------------------------------------------------------
nhe_2000 = {"hospital": 123032, "physician": 59549, "nursing": 10910, "home_health": 8650}
nhe_2019 = {"hospital": 337181, "physician": 180861, "nursing": 38059, "home_health": 43315}


def norm(d):
    tot = sum(d.values())
    return {k: v / tot for k, v in d.items()}


w2000 = norm(nhe_2000)
w2019 = norm(nhe_2019)
wavg = {k: 0.5 * (w2000[k] + w2019[k]) for k in LEGS}


def leg_log_growth(series):
    """Cumulative log price growth 2000->2019 for one leg (2000=100)."""
    return sum(math.log1p(series[y] / 100.0) for y in YEARS)


def composite_mult(weights):
    g = sum(weights[k] * leg_log_growth(LEGS[k]) for k in LEGS)
    return math.exp(g), g


# ----------------------------------------------------------------------
# 3) BEA PCE-Health 2000->2019 (the all-payer index being corrected).
# ----------------------------------------------------------------------
def read_pce_health():
    p = ROOT / "data/raw/pce_health_raw.csv"
    out = {}
    with open(p) as f:
        for row in csv.DictReader(f):
            out[int(row["year"])] = float(row["pce_health_2017base"])
    return out


def main():
    pceh = read_pce_health()
    bea_mult = pceh[2019] / pceh[2000]
    bea_log = math.log(bea_mult)
    n = 2019 - 2000

    print("Primary-series Medicare administered composite  (2000->2019, 2000=100)\n")
    print(f"{'leg':12} {'mult':>7} {'ann%':>7}   w2000   w2019   wavg")
    for k in LEGS:
        g = leg_log_growth(LEGS[k])
        print(f"{k:12} {math.exp(g):7.3f} {100*g/n:7.2f}   "
              f"{w2000[k]:.3f}   {w2019[k]:.3f}   {wavg[k]:.3f}")

    print(f"\nBEA PCE-Health (all-payer):  mult {bea_mult:.3f}   ann {100*bea_log/n:.2f}%/yr")

    print("\nMedicare composite under three weighting choices:")
    rows = []
    for label, w in [("2000 weights", w2000), ("2019 weights", w2019), ("avg weights", wavg)]:
        m, g = composite_mult(w)
        delta = 100.0 * (bea_log - g) / n
        rows.append((label, m, 100 * g / n, delta))
        print(f"   {label:13} mult {m:6.3f}   ann {100*g/n:5.2f}%/yr   "
              f"delta_Medicare = {delta:.2f} pp/yr")

    central = rows[2][3]  # avg weights
    lo = min(r[3] for r in rows)
    hi = max(r[3] for r in rows)
    print(f"\ndelta_Medicare central (avg weights) = {central:.2f} pp/yr "
          f"(weight-choice range {lo:.2f}-{hi:.2f})")
    print("This is a LOWER bound on the realized gap (update factors <= realized "
          "price growth).")
    print("Adopted as the ADR-0017 central delta=0.25; Medicaid half stays "
          "bracketed (0.5 / 0.8 upper scenarios).")


if __name__ == "__main__":
    main()
