"""
Healthcare-share-of-consumption and payer-mix anchors by income group.

Three anchor years: 1988, 2000, 2019. Cubic spline interpolation in between.

Groups: Q1 (P0-20), Q2 (P20-40), Q3 (P40-60), B50 (P0-50 pop-weighted)

STATUS PER ANCHOR
=================

  1988 anchors:  Tier-B (Dickman 2016 for Q1 admin; Q2/Q3/B50 inherited from
                 transfer file). 1987 NMES microdata upgrade is deferred. See
                 ADR-0004.

  2000 anchors:  Tier-A — payer mix derived from MEPS HC source-of-payment by
                 poverty status, 2000 (`data/raw/meps_hc_sop_total_2000.csv`).
                 See ADR-0013 for the POVCAT→quintile mapping rule.

  2019 anchors:  Tier-A — payer mix derived from MEPS HC source-of-payment by
                 poverty status, 2019 (`data/raw/meps_hc_sop_total_2019.csv`).
                 Cross-validated against CBO Pub 59509 Table 5/6 imputed
                 Medicaid/Medicare/ESI by quintile; ADR-0013 documents the
                 methodological gap (CBO premium-basis vs MEPS expenditure-basis).

The two scenarios (`transfer_v5`, `dickman_revised`) differ only in the
1988 Q1 admin anchor (ADR-0005). All 2000 and 2019 anchors are identical
across the two scenarios.
"""
import pandas as pd
import numpy as np
# scipy is lazy-imported inside build_hs / build_payer so the anchor dicts
# can be imported without dragging scipy into module scope (some test
# environments have a scipy/numpy ABI mismatch).

ANCHOR_YEARS = [1988, 2000, 2019]
YEARS = list(range(1988, 2020))

# Choice of 1988 anchor scenario
ANCHOR_SCENARIO = 'dickman_revised'   # or 'transfer_v5'

# ============================================================
# HEALTHCARE SHARE OF CONSUMPTION (hs[g, t])
# ============================================================
#
# Q1 (P0-20):  high share due to small denominator + Medicaid imputation
# Q2 (P20-40): middle
# Q3 (P40-60): lower share (larger non-healthcare consumption denominator)
#              Per CBO 2018, household income for the 3rd quintile averaged
#              ~$77k after taxes/transfers in 2019, with healthcare value
#              (Medicare imputed + ESI + OOP) ~ $11-13k → 14-17%.
# B50 is computed as a pop-weighted aggregate of Q1+Q2+D5, but for our
# Q1/Q2/Q3/B50 panel structure, we just compute B50 = (Q1+Q2)/2 weighted with D5
# placeholder, OR we use the directly-reported B50 share from transfer file.
#
# For now: keep B50 anchors from transfer file directly (consistency with prior
# chart values), and add Q3 anchors fresh.

hs_anchors_transfer_v5 = {
    'Q1':  [0.200, 0.255, 0.322],   # Q1 = D1+D2 from transfer file
    'Q2':  [0.175, 0.225, 0.277],   # Q2 = D3+D4 from transfer file
    'Q3':  [0.155, 0.180, 0.165],   # P40-60 — see derivation note below
    'B50': [0.175, 0.225, 0.290],   # transfer file V5
}

# Derivation note for Q3 healthcare share:
#   2019: CBO 2018 Exhibit 3-3 shows middle quintile household income ~$77k after-tax
#         + transfers. Healthcare imputation (Medicare+ESI+OOP, less Medicaid) ~$12-13k.
#         → ~15-17%. We use 16.5% as midpoint anchor.
#   2000: Pre-ACA, ESI-dominated, lower OOP burden. ~18% (driven by higher healthcare
#         share of consumption for working middle class as employer premium rises).
#   1988: Pre-modern healthcare inflation. ~15.5% reflects lower NHE/PCE share
#         overall and middle quintile being closer to aggregate.
#
#   IMPORTANT CAVEAT: The 1988 Q3 anchor is the weakest in the model and is
#   most in need of NMES-1987 microdata verification.

# For the 'dickman_revised' scenario, hs anchors don't change — only payer mix
hs_anchors_dickman = dict(hs_anchors_transfer_v5)

# ============================================================
# PAYER MIX (Admin / Commercial / OOP shares of group's healthcare spending)
# ============================================================
# Q3 is the new entry. Its 2019 payer mix per MEPS HC: middle quintile dominated
# by ESI commercial (~70-75%), modest admin from Medicare-aged subset (~12-15%),
# rest OOP (~12-15%). This makes Q3 the highest-commercial-exposure group in
# the bottom 50% — the "median worker" panel of the v6 story.

# 2000 and 2019 anchors below are MEPS-HC-derived (ADR-0013). Mapping:
#   Q1 ≈ MEPS "Negative or poor" + "Near-poor"  (pop-weighted via total $)
#   Q2 ≈ MEPS "Low income"
#   Q3 ≈ MEPS "Middle income"
# Channel collapse:
#   admin      = Medicare + Medicaid + Other        (government-administered)
#   commercial = Private                            (employer + direct private)
#   oop        = Out of pocket
# B50 = 0.4·Q1 + 0.4·Q2 + 0.2·Q3 (treating decile-5 ≈ Q3 admin pattern).
# Computed values are reproducible from `data/raw/meps_hc_sop_total_{2000,2019}.csv`;
# see `tests/test_payer_mix.py`.

payer_anchors_transfer_v5 = {
    'Q1': {        # = D1+D2 from transfer file
        # 1988: V5-era placeholder admin = 62%
        # 2000, 2019: MEPS HC SoP, Q1 ≈ pop-weighted (Poor+Near-poor)
        'admin':      [0.62, 0.725, 0.802],
        'commercial': [0.13, 0.127, 0.139],
        'oop':        [0.25, 0.148, 0.059],
    },
    'Q2': {        # = D3+D4 from transfer file
        # 1988: estimate (no primary source extracted in this session)
        # 2000, 2019: MEPS HC SoP, Q2 ≈ Low income
        'admin':      [0.30, 0.569, 0.615],
        'commercial': [0.45, 0.254, 0.274],
        'oop':        [0.25, 0.177, 0.111],
    },
    'Q3': {        # P40-60
        # 1988: estimate (weakest anchor; flagged in ANCHOR_AUDIT.md)
        # 2000, 2019: MEPS HC SoP, Q3 ≈ Middle income
        'admin':      [0.18, 0.365, 0.410],
        'commercial': [0.55, 0.444, 0.458],
        'oop':        [0.27, 0.190, 0.132],
    },
    'B50': {       # 0.4·Q1 + 0.4·Q2 + 0.2·Q3
        # 1988 from existing transfer-file derivation; 2000/2019 recomputed from above.
        'admin':      [0.39, 0.591, 0.649],
        'commercial': [0.35, 0.241, 0.257],
        'oop':        [0.26, 0.168, 0.095],
    },
}

# Dickman-revised: 1988 Q1 admin lowered from 62% to 50% (ADR-0004); released
# share goes proportionally to commercial (+7pp) and OOP (+5pp). 2000/2019
# anchors are identical to transfer_v5 (only 1988 Q1 differs).
payer_anchors_dickman = {
    'Q1': {
        'admin':      [0.50, 0.725, 0.802],
        'commercial': [0.20, 0.127, 0.139],
        'oop':        [0.30, 0.148, 0.059],
    },
    'Q2': dict(payer_anchors_transfer_v5['Q2']),
    'Q3': dict(payer_anchors_transfer_v5['Q3']),
    'B50': {
        # Recompute 1988 B50 admin under Q1 admin = 0.50:
        #   0.4·0.50 + 0.4·0.30 + 0.2·0.18 ≈ 0.36  (treat D5 ≈ Q3 admin pattern)
        # Distribute the -0.03 admin reduction proportionally to commercial (+0.02) / OOP (+0.01).
        'admin':      [0.36, 0.591, 0.649],
        'commercial': [0.37, 0.241, 0.257],
        'oop':        [0.27, 0.168, 0.095],
    },
}

# ============================================================
# BUILD ANNUAL SERIES
# ============================================================

def build_hs(scenario='dickman_revised'):
    """Healthcare share of consumption, time-varying via cubic spline."""
    from scipy.interpolate import CubicSpline
    src = hs_anchors_dickman if scenario == 'dickman_revised' else hs_anchors_transfer_v5
    out = {}
    for g, anchors in src.items():
        cs = CubicSpline(ANCHOR_YEARS, anchors)
        out[g] = pd.Series(cs(YEARS), index=YEARS).clip(lower=0.01, upper=0.50)
        out[g].index.name = 'year'
    return out

def build_payer(scenario='dickman_revised'):
    """Payer mix by group, time-varying via cubic spline, renormalized to sum to 1."""
    from scipy.interpolate import CubicSpline
    src = payer_anchors_dickman if scenario == 'dickman_revised' else payer_anchors_transfer_v5
    out = {}
    for g, channels in src.items():
        df = pd.DataFrame(index=YEARS, columns=['admin', 'commercial', 'oop'], dtype=float)
        for c in ['admin', 'commercial', 'oop']:
            cs = CubicSpline(ANCHOR_YEARS, channels[c])
            df[c] = cs(YEARS).clip(min=0.0)
        # Renormalize so each year sums to 1
        df = df.div(df.sum(axis=1), axis=0)
        df.index.name = 'year'
        out[g] = df
    return out

# ============================================================
# Verify time-varying weights at intermediate years
# ============================================================
def verify_time_varying():
    """Critical critique-3 check: confirm cubic-spline is actually firing."""
    hs = build_hs('transfer_v5')
    # For Q1, anchors are 0.200, 0.255, 0.322. Interpolated mid-year should NOT
    # equal any endpoint.
    q1_2005 = hs['Q1'].loc[2005]
    q1_2010 = hs['Q1'].loc[2010]
    # 2000 anchor is 0.255, so 2005 should be between 0.255 and 0.322
    assert 0.255 < q1_2005 < 0.322, f"Q1 2005 not in expected interpolation range: {q1_2005}"
    assert 0.255 < q1_2010 < 0.322, f"Q1 2010 not in expected interpolation range: {q1_2010}"
    # Also: 2005 != 2010 (i.e., it's not constant)
    assert abs(q1_2005 - q1_2010) > 0.005, "Q1 hs is suspiciously constant 2005-2010"
    print(f"✓ Time-varying weights confirmed firing.")
    print(f"  Q1 hs(1988)={hs['Q1'].loc[1988]:.4f}")
    print(f"  Q1 hs(1995)={hs['Q1'].loc[1995]:.4f}  (interpolated)")
    print(f"  Q1 hs(2005)={q1_2005:.4f}  (interpolated)")
    print(f"  Q1 hs(2010)={q1_2010:.4f}  (interpolated)")
    print(f"  Q1 hs(2019)={hs['Q1'].loc[2019]:.4f}")
    return True

if __name__ == '__main__':
    print(f"Anchor scenario: {ANCHOR_SCENARIO}")
    print()
    verify_time_varying()
    print()
    hs = build_hs(ANCHOR_SCENARIO)
    payer = build_payer(ANCHOR_SCENARIO)
    print("\nHealthcare share endpoints (1988 / 2000 / 2019):")
    for g in ['Q1', 'Q2', 'Q3', 'B50']:
        s = hs[g]
        print(f"  {g:4s}:  {s.loc[1988]:.3f}  {s.loc[2000]:.3f}  {s.loc[2019]:.3f}")
    print("\nPayer mix endpoints (admin / commercial / OOP):")
    for g in ['Q1', 'Q2', 'Q3', 'B50']:
        for yr in [1988, 2000, 2019]:
            p = payer[g].loc[yr]
            print(f"  {g:4s}  {yr}:  {p['admin']:.2f} / {p['commercial']:.2f} / {p['oop']:.2f}")
