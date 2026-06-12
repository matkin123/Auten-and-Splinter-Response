"""
prices_real.py — Price series from PRIMARY OFFICIAL SOURCES (FRED + KFF), 
retrieved on 2026-05-13.

Replaces prices_placeholder.py. All series cover 1988-2019 inclusive,
all normalized so 2019 = 100 (except s_health_aggregate which is a share, not index).

SOURCES:
- pce_health:         FRED DHLCRG3A086NBEA (BEA Account Code DHLCRG). Annual NSA.
                      Original index 2017=100; rebased here to 2019=100.
- cpi_med:            FRED CPIMEDNS (BLS CUUR0000SAM). Monthly NSA averaged to
                      annual. Original index 1982-84=100; rebased here to 2019=100.
- commercial_nominal: KFF EHBS 1999-2019 family premiums (full table from 2014
                      release slides + subsequent year reports). 1988 anchor from
                      KFF historical reference ($2,200 HIAA 1988). 1989-1998
                      interpolated geometrically (KFF notes data not available
                      for those intervening years). Rebased to 2019=100.
- s_health_aggregate: PCE-health-nominal / PCE-total-nominal, BOTH from FRED
                      (DHLCRC1A027NBEA / PCECA). This is the *aggregate* share
                      of consumer expenditures on healthcare. Note this is
                      lower than NHE/PCE (the "broad concept" that includes
                      capital, public health, R&D) — Letsch (1989) reports
                      NHE/PCE≈17% in 1988 vs our PCE-health/PCE=12.3%. The
                      group-level hs[g] anchors are calibrated against the
                      broader concept (CBO market income definition).
"""

import numpy as np
import pandas as pd
from pathlib import Path

YEARS = list(range(1988, 2020))

# ============================================================
# 1) BEA PCE Healthcare Chain-Type Price Index (Index 2017=100)
#    FRED DHLCRG3A086NBEA — saved to pce_health_raw.csv
# ============================================================
_pce_health_raw = pd.Series({
    1988: 38.745, 1989: 42.152, 1990: 45.749, 1991: 49.284, 1992: 52.749,
    1993: 55.568, 1994: 57.826, 1995: 59.935, 1996: 61.346, 1997: 62.575,
    1998: 63.755, 1999: 65.154, 2000: 66.989, 2001: 69.236, 2002: 71.015,
    2003: 73.712, 2004: 76.444, 2005: 78.874, 2006: 81.270, 2007: 84.278,
    2008: 86.553, 2009: 88.909, 2010: 91.152, 2011: 92.818, 2012: 94.485,
    2013: 95.793, 2014: 96.878, 2015: 97.427, 2016: 98.556, 2017: 100.000,
    2018: 101.865, 2019: 103.688,
})
pce_health = (_pce_health_raw / _pce_health_raw.loc[2019]) * 100.0
pce_health.name = 'pce_health'
pce_health.index.name = 'year'

# ============================================================
# 2) BLS CPI Medical Care (Index 1982-84=100)
#    FRED CPIMEDNS — annual averages of monthly NSA data
# ============================================================
_cpi_med_raw = pd.Series({
    1988: 138.642, 1989: 149.917, 1990: 162.800, 1991: 177.017, 1992: 190.075,
    1993: 201.408, 1994: 211.183, 1995: 220.475, 1996: 228.225, 1997: 234.250,
    1998: 242.133, 1999: 250.583, 2000: 260.750, 2001: 272.758, 2002: 285.642,
    2003: 296.708, 2004: 309.300, 2005: 323.225, 2006: 336.150, 2007: 351.054,
    2008: 364.065, 2009: 375.613, 2010: 388.444, 2011: 400.258, 2012: 415.179,
    2013: 425.135, 2014: 435.296, 2015: 446.671, 2016: 463.508, 2017: 475.207,
    2018: 484.541, 2019: 498.408,
})
cpi_med = (_cpi_med_raw / _cpi_med_raw.loc[2019]) * 100.0
cpi_med.name = 'cpi_med'
cpi_med.index.name = 'year'

# ============================================================
# 3) Commercial (KFF EHBS family premium, nominal $)
#    BUILT FROM PRIMARY SOURCES — see build_kff_premium_series.py for full
#    derivation. The 1988-1998 segment uses growth rates from:
#      * GAO HEHS-97-122 Table 3.1 (KPMG/HIAA real growth, 1987-1996)
#      * Gabel et al. (1991) Health Affairs "Tracing the Cycle" (1989 peak)
#      * KFF EHBS Exhibit 2.1 (1996, 1998, 1999 published values)
#    The shape preserves the well-documented historical pattern: 1989 peak
#    of ~17%, gradual moderation, managed-care dip 1995-1996 (~1%),
#    re-acceleration 1998. The 1988 anchor of $2,930 is the HIAA Employer
#    Coverage Survey baseline (historical range $2,800-3,000 per multiple
#    KFF references; NOT the $2,200 figure used earlier — that was a
#    fabricated placeholder).
#
#    1999-2025 values are KFF EHBS published annual levels.
# ============================================================
_kff_csv_path = Path(__file__).resolve().parent.parent / "data" / "raw" / "kff_family_premium.csv"
_kff_df = pd.read_csv(_kff_csv_path)
_kff_family = pd.Series(
    _kff_df.set_index('year')['family_premium_nominal'].loc[1988:2019].values,
    index=range(1988, 2020),
    dtype=float,
)
commercial_nominal = (_kff_family / _kff_family.loc[2019]) * 100.0
commercial_nominal.name = 'commercial_nominal'
commercial_nominal.index.name = 'year'

# ============================================================
# 4) Aggregate s_health: PCE-health / PCE-total (both nominal)
#    From FRED DHLCRC1A027NBEA / PCECA
# ============================================================
_pce_health_nom = pd.Series({
    1988: 410.052, 1989: 451.208, 1990: 506.201, 1991: 555.760, 1992: 612.785,
    1993: 648.809, 1994: 680.461, 1995: 719.885, 1996: 752.066, 1997: 790.948,
    1998: 832.045, 1999: 863.589, 2000: 918.425, 2001: 996.564, 2002: 1082.872,
    2003: 1154.049, 2004: 1238.873, 2005: 1320.533, 2006: 1391.892, 2007: 1478.209,
    2008: 1555.346, 2009: 1632.737, 2010: 1699.559, 2011: 1757.146, 2012: 1821.293,
    2013: 1863.771, 2014: 1945.460, 2015: 2059.765, 2016: 2164.634, 2017: 2245.306,
    2018: 2344.740, 2019: 2472.390,
})
_pce_total_nom = pd.Series({
    1988: 3330.012, 1989: 3576.758, 1990: 3808.994, 1991: 3943.449, 1992: 4197.559,
    1993: 4451.984, 1994: 4720.965, 1995: 4962.590, 1996: 5244.596, 1997: 5536.790,
    1998: 5877.248, 1999: 6283.758, 2000: 6767.179, 2001: 7073.801, 2002: 7348.941,
    2003: 7740.749, 2004: 8231.960, 2005: 8769.066, 2006: 9277.236, 2007: 9746.594,
    2008: 10050.083, 2009: 9891.218, 2010: 10260.256, 2011: 10698.857, 2012: 11047.363,
    2013: 11388.233, 2014: 11874.450, 2015: 12297.438, 2016: 12726.849, 2017: 13290.626,
    2018: 13934.442, 2019: 14437.543,
})
s_health_aggregate = _pce_health_nom / _pce_total_nom
s_health_aggregate.name = 's_health_aggregate'
s_health_aggregate.index.name = 'year'


# ============================================================
# 5) Medicare-specific administered price path (ADR-0017, Tier-C)
# ============================================================
def medicare_admin_price(delta_pp=0.25):
    """BEA PCE-Healthcare discounted by a constant differential `delta_pp` (pp/yr).

    BEA PCE-Healthcare (`pce_health`) is an ALL-PAYER index: it embeds commercial
    prices and therefore overstates the growth of genuinely *administered*
    (Medicare/Medicaid fee-schedule) prices. A Medicare-specific price index grew
    SLOWER over the window — ACA hospital productivity adjustment, near-flat
    physician conversion factor (SGR/MACRA statutory updates), hospital
    market-basket net of productivity. This returns the BEA path discounted by a
    constant differential, holding 2019 anchored at 100:

        medicare_admin[y] = pce_health[y] * exp((delta_pp / 100) * (2019 - y))

    `delta_pp = 0.0` reproduces the BEA all-payer path exactly.

    Tier-C. The Medicare portion of `delta_pp` is now COMPUTED from primary
    series (Session 3-B): a 2000->2019 Medicare administered composite built from
    CMS actual market-basket updates (IPPS/OPPS/SNF/HHA) + the actual PFS
    conversion-factor path, weighted by NHE Medicare-by-setting shares, runs
    ~0.25 pp/yr below BEA PCE-Health (scripts/medicare_delta_primary.py; ADR-0017).
    That is a LOWER bound on the realized gap (update factors <= realized price
    growth). The Medicaid portion stays bracketed — no national annual Medicaid
    price series exists for 2000->2019 (ADMIN_PRICE_COVERAGE.md) — so the combined
    admin-leg differential is reported over a band:
      - delta_pp = 0.25 : primary-series Medicare estimate, Medicaid assumed to
        track Medicare (best-identified scenario; the default).
      - delta_pp = 0.5 / 0.8 : upper sensitivities the absent Medicaid price
        series cannot rule out (progressively larger Medicaid-specific discount).
    Headline stays BEA (delta=0); Medicare is a named sensitivity.

    Returns a pandas Series indexed 1988-2019, 2019 = 100.
    """
    factor = np.exp((delta_pp / 100.0) * (2019 - pce_health.index.to_numpy()))
    out = pce_health * factor
    out.name = f'medicare_admin_price_d{delta_pp}'
    out.index.name = 'year'
    return out


def verify():
    for name, s in [('pce_health', pce_health),
                    ('cpi_med', cpi_med),
                    ('commercial_nominal', commercial_nominal)]:
        assert abs(s.loc[2019] - 100.0) < 1e-6, f"{name} 2019 != 100"
        assert s.index.min() == 1988 and s.index.max() == 2019
        assert s.notna().all()
    assert 0.11 < s_health_aggregate.loc[1988] < 0.13
    assert 0.16 < s_health_aggregate.loc[2019] < 0.18
    print("✓ Real-price series pass sanity checks.")


if __name__ == '__main__':
    verify()
    print("\nGrowth ratios 1988→2019 (REAL DATA, FRED + KFF):")
    for name, s in [('BEA PCE Healthcare (DHLCRG)', pce_health),
                    ('BLS CPI Medical (CUUR0000SAM)', cpi_med),
                    ('KFF EHBS Family Premium', commercial_nominal)]:
        ratio = s.loc[2019] / s.loc[1988]
        cagr = (ratio ** (1/31) - 1) * 100
        print(f"  {name:38s} ×{ratio:.3f}  (CAGR {cagr:.2f}%)")
    print(f"\nAggregate PCE-health share:")
    print(f"  1988: {s_health_aggregate.loc[1988]*100:.2f}%")
    print(f"  2000: {s_health_aggregate.loc[2000]*100:.2f}%")
    print(f"  2019: {s_health_aggregate.loc[2019]*100:.2f}%")
