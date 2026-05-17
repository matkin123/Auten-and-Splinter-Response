"""
src/kff_chain.py — KFF family-premium series, 1988–2025.

Session A (v9): replaces build_kff_premium_series.py's literature-shaped
chain (Tier-B) with a benchmark-and-NHEA-indicator chain (Tier-A).

Algorithm: backward chain from 1999 = $5,791.  For each year y going
backward from 1998 to 1988, compute chain[y] from chain[y+1] via:

  KFF-rate rule (benchmark transition years):
      chain[y] = chain[y+1] / (1 + KFF_ANNUAL_RATES[y+1])

  NHEA-indicator rule (non-benchmark years):
      chain[y] = chain[y+1] * nhea[y] / nhea[y+1]

KFF-benchmark transition years (y+1): 1989, 1990, 1996, 1998, 1999.
NHEA-indicator years: 1991, 1992, 1993, 1994, 1995, 1997.

See ADR-0012 for chaining-direction decision and per-segment scaling factors.

NHEA source: CMS NHE Table 21, "Per Enrollee Estimates of Private Health
Insurance" → "Total Private Health Insurance", data/raw/nhea_table_21.xlsx.
"""
import csv
import sys
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import KFF_FAMILY_CSV, NHEA_TABLE_21_XLSX

# ---------------------------------------------------------------------------
# KFF-published annual growth rates (growth FROM year y-1 TO year y).
# Sources:
#   1989, 1990 : HIAA Employer Coverage Survey; KFF 2002 EHBS Exhibit 1.2.
#   1996       : KPMG 1996 Survey; KFF 2002 EHBS Exhibit 2.1.
#   1998       : KPMG 1998 Survey; KFF 2002 EHBS Exhibit 2.1.
#   1999       : KFF/HRET 1999 EHBS launch report.
# ---------------------------------------------------------------------------
KFF_ANNUAL_RATES = {
    1989: 0.1800,   # HIAA: +18.0% nominal, 1988→1989 (peak year)
    1990: 0.1350,   # HIAA: +13.5% nominal, 1989→1990
    1996: 0.0080,   # KPMG: +0.8% nominal, 1995→1996 (managed-care dip bottom)
    1998: 0.0370,   # KPMG: +3.7% nominal, 1997→1998
    1999: 0.0480,   # KFF/HRET: +4.8% nominal, 1998→1999
}

# ---------------------------------------------------------------------------
# KFF EHBS published annual levels 2000–2025.
# Source: each year's EHBS Summary of Findings / Exhibit 2 / KFF interactive.
# ---------------------------------------------------------------------------
KFF_POST_1999 = {
    2000:  6438,
    2001:  7061,
    2002:  8003,
    2003:  9068,
    2004:  9950,
    2005: 10880,
    2006: 11480,
    2007: 12106,
    2008: 12680,
    2009: 13375,
    2010: 13770,
    2011: 15073,
    2012: 15745,
    2013: 16351,
    2014: 16834,
    2015: 17545,
    2016: 18142,
    2017: 18764,
    2018: 19616,
    2019: 20576,
    2020: 21342,
    2021: 22221,
    2022: 22463,
    2023: 23968,
    2024: 25572,
    2025: 26993,
}


def _load_nhea_phi():
    """Read per-enrollee Total PHI levels from nhea_table_21.xlsx.

    Returns dict {year: level_dollars} for 1987–2024.

    Row layout in 'Table 21' sheet (1-indexed):
      Row 2  — year headers (integers 1987–2024)
      Row 24 — "Total Private Health Insurance" per-enrollee levels (dollars)
    """
    wb = openpyxl.load_workbook(NHEA_TABLE_21_XLSX, read_only=True, data_only=True)
    ws = wb["Table 21"]
    rows = list(ws.iter_rows(values_only=True))
    year_row = rows[1]   # row 2 (0-indexed row 1)
    phi_row  = rows[23]  # row 24 (0-indexed row 23)
    years = [c for c in year_row if isinstance(c, int)]
    vals  = [c for c in phi_row  if c is not None and isinstance(c, (int, float))]
    return dict(zip(years, vals))


def build_kff_chain():
    """Build the 1988–2025 KFF family-premium series.

    Returns dict {year: level_dollars}.

    1988–1998  — backward chain from 1999 anchor using NHEA indicator
                 and KFF benchmark rates (see ADR-0012).
    1999       — KFF published level $5,791 (exact anchor).
    2000–2025  — KFF EHBS published levels.
    """
    nhea = _load_nhea_phi()

    chain = {1999: 5791}   # anchor: KFF 1999 EHBS launch report (exact, Tier-A)

    # Backward chain 1998 → 1988.
    for y in range(1998, 1987, -1):
        y1 = y + 1
        if y1 in KFF_ANNUAL_RATES:
            # KFF-rate rule: chain[y] = chain[y+1] / (1 + rate[y+1])
            chain[y] = chain[y1] / (1.0 + KFF_ANNUAL_RATES[y1])
        else:
            # NHEA-indicator rule: chain[y] = chain[y+1] * nhea[y] / nhea[y+1]
            chain[y] = chain[y1] * nhea[y] / nhea[y1]

    chain.update(KFF_POST_1999)
    return chain


if __name__ == "__main__":
    chain = build_kff_chain()

    # Verify sanity checks from ADR-0012 before writing.
    r_89_88 = chain[1989] / chain[1988]
    r_90_89 = chain[1990] / chain[1989]
    assert 1.17 <= r_89_88 <= 1.19, f"chain[1989]/chain[1988]={r_89_88:.4f} outside [1.17,1.19]"
    assert 1.13 <= r_90_89 <= 1.15, f"chain[1990]/chain[1989]={r_90_89:.4f} outside [1.13,1.15]"
    assert chain[1999] == 5791, f"chain[1999]={chain[1999]} != 5791"

    with open(KFF_FAMILY_CSV, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "family_premium_nominal"])
        for y in sorted(chain):
            w.writerow([y, round(chain[y])])

    print(f"Wrote {KFF_FAMILY_CSV}")
    print("\nYear-over-year growth 1988–1999 (NHEA-indicator chain):")
    prev = chain[1988]
    for y in range(1989, 2000):
        cur = chain[y]
        g = (cur / prev - 1) * 100
        tag = "  ← KFF" if (y in KFF_ANNUAL_RATES) else "  ← NHEA"
        print(f"  {y}: ${cur:7.0f}   {g:+5.1f}%{tag}")
        prev = cur
    print(f"\n1988 → 2019 cumulative: ×{chain[2019]/chain[1988]:.2f}")
