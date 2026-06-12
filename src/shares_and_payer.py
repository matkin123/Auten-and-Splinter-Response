"""
Healthcare-share-of-consumption and payer-mix series by income group.

Healthcare share (hs): LEVELS from three anchor years 1988/2000/2019. The annual
2000-2019 SHAPE (time-path) is the observed BLS-BEA prototype Distribution of
Personal Consumption Expenditures (health-care services share by decile of
equivalized expenditure), re-levelled onto the income-ranked anchors by a
piecewise-linear offset that is exact at 2000 and 2019 (ADR-0020, same pattern as
the ADR-0018 payer shape). Pre-2000 (legacy window) stays on the cubic spline.
Ranking-basis caveat: the shape source ranks consumer units by equivalized
EXPENDITURE, not income; it supplies only the time-path, never levels. Drugs are
not separable in the source (services only) — named coverage limit, ADR-0020.

Payer mix: LEVELS from the MEPS anchors at 1988/2000/2019; the annual SHAPE
(time-path) of the admin-vs-commercial split is the observed CBO income distribution
(Pub 59509), re-levelled onto MEPS at each anchor (ADR-0018). CBO is on a
premiums/contributions basis ~20pp off the MEPS expenditure basis, so it supplies
only the shape; a piecewise-linear offset pins it to MEPS at the anchors (exact
there, so the 2000/2019 anchors and the headline wedge are unchanged). OOP, which
CBO does not measure, stays on the MEPS-anchored cubic spline.

Groups: Q1 (P0-20), Q2 (P20-40), Q3 (P40-60), B50 (P0-50 pop-weighted).
`build_payer_extended()` adds Q4, Q5, the within-top-quintile splits (P81_90 /
P91_95 / P96_99) and Top1 — the all-quintiles + top-1% panel CBO unlocks for free.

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

  Interior (non-anchor) years: ADR-0018 promotes CBO Pub 59509 from cross-validation
                 to a model SHAPE input. The admin/commercial split between anchors is
                 now the observed CBO annual path (basis-offset onto MEPS), not a bare
                 cubic spline. This is Tier-A for shape but the LEVEL re-anchoring
                 inherits the MEPS tier at the endpoints.

The two scenarios (`transfer_v5`, `dickman_revised`) differ only in the
1988 Q1 admin anchor (ADR-0005). All 2000 and 2019 anchors are identical
across the two scenarios.
"""
import csv
from pathlib import Path

import pandas as pd
import numpy as np
# scipy is lazy-imported inside build_hs / build_payer so the anchor dicts
# can be imported without dragging scipy into module scope (some test
# environments have a scipy/numpy ABI mismatch). The CBO/MEPS shape inputs are
# read with the stdlib csv module for the same reason.

ANCHOR_YEARS = [1988, 2000, 2019]
YEARS = list(range(1988, 2020))

# ---- CBO / MEPS shape inputs (ADR-0018) ------------------------------------
_RAW = Path(__file__).resolve().parent.parent / "data" / "raw"
_CBO_IBTT = "cbo_59509_comp_ibtt_1979_2020.csv"          # composition of income b.t.t.
_CBO_MTT = "cbo_59509_means_tested_transfers_1979_2020.csv"  # means-tested transfers
_MEPS_FILES = {2000: "meps_hc_sop_total_2000.csv", 2019: "meps_hc_sop_total_2019.csv"}
_DPCE_XLSX = "distributional-pce-2000-2023.xlsx"   # manual download, BLS bot-blocked (ADR-0020)

# model group -> MEPS poverty-status column(s) (ADR-0013 POVCAT->quintile mapping).
# Q1 = pop-weighted (Negative or poor + Near-poor); Q2 = Low income; Q3 = Middle income.
MEPS_GROUP_COLS = {
    'Q1': ['Negative or poor', 'Near-poor'],
    'Q2': ['Low income'],
    'Q3': ['Middle income'],
}

# model group -> CBO income_group label (Pub 59509)
CBO_GROUP = {
    'Q1': 'lowest_quintile', 'Q2': 'second_quintile', 'Q3': 'middle_quintile',
    'Q4': 'fourth_quintile', 'Q5': 'highest_quintile',
    'P81_90': 'percentiles_81_90', 'P91_95': 'percentiles_91_95',
    'P96_99': 'percentiles_96_99', 'Top1': 'top_1_percent',
}

# Extended (all-quintiles + top-1%) panel is a 2000->2019 product: the only MEPS
# level anchor above Q3 is the single "High income" (~top-40%) bucket, which has no
# 1988 reading. Q4 and up therefore share one level anchor (see build_payer_extended).
EXT_YEARS = list(range(2000, 2020))
EXT_TOP_GROUPS = ['Q4', 'Q5', 'P81_90', 'P91_95', 'P96_99', 'Top1']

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
    'Q3':  [0.155, 0.140, 0.187],   # P40-60 — REVISED 2000/2019 (ADR-0020), see note
    'B50': [0.175, 0.225, 0.290],   # transfer file V5
}

# Derivation note for Q3 healthcare share (2000/2019 revised in ADR-0020):
#   The pre-ADR-0020 pair (2000 = 18%, 2019 = 16.5%) had the share FALLING, which
#   conflicts in sign with every observed series (BLS-BEA distributional PCE D5-6
#   +3.3pp, NIPA aggregate s_health +3.6pp, CBO middle-quintile health-value/income
#   +5.3pp, all 2000->2019). Both anchors re-derived with ONE consistent method:
#     hs[Q3,Y] = [(medicare + medicaid_chip + employer_contrib_ESI) / (1 - oop_share)]
#                / inc_after_transfers_taxes
#   CBO Pub 59509 middle quintile (tables 03/05/06, in data/raw/); OOP gross-up from
#   the MEPS ADR-0013 Q3 oop shares (0.190 / 0.132). The old 2019 derivation also
#   EXCLUDED Medicaid — wrong concept post-ACA ($3,100/hh by 2019).
#     2000: (3100+2800+900)/0.810 / 60,100 = 14.0%
#     2019: (5200+4100+3100)/0.868 / 76,200 = 18.7%  (IAT matches published exhibit)
#   Tier-B: premium-basis components grossed up by an expenditure-basis OOP share;
#   income-after-T&T as the consumption proxy (defensible for Q3, NOT for Q1/Q2).
#   1988: unchanged Tier-C estimate (legacy window; pre-modern healthcare inflation).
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

# Expenditure-decile -> model-group mapping for the dPCE shape input (ADR-0020).
# Deciles are of EQUIVALIZED EXPENDITURE per consumer unit, not income-ranked tax
# units — never relabel; the source supplies SHAPE only.
DPCE_GROUP_DECILES = {'Q1': [1, 2], 'Q2': [3, 4], 'Q3': [5, 6], 'B50': [1, 2, 3, 4, 5]}
_DPCE_PCE_LINE, _DPCE_HEALTH_LINE = 1, 16   # table1data linenos: total PCE / Health care (services)


def load_dpce_hs_shape():
    """Observed health-care-services share of consumption per group, annual 2000-2019.

    Source: BLS-BEA prototype Distribution of Personal Consumption Expenditures
    (`data/raw/distributional-pce-2000-2023.xlsx`, sheet `table1data`). Decile columns
    are shares of the category's national total; `Total` is national $B. For group g:
        share[g,y] = (sum_d h_d[y]) * H[y]  /  ((sum_d p_d[y]) * P[y])
    over the group's deciles, where (H, h) are the Health-care line-16 total/decile
    shares and (P, p) the total-PCE line-1 ones. Health care = SERVICES ONLY (drugs
    sit in 'Other nondurable goods' and are not separable) — named coverage limit.
    Returns {g: {year: share}} for 2000-2019. openpyxl is lazy-imported (the broken
    conda env takes down pandas/scipy but not openpyxl).
    """
    import openpyxl
    wb = openpyxl.load_workbook(_RAW / _DPCE_XLSX, read_only=True, data_only=True)
    data = {}
    for r in wb['table1data'].iter_rows(min_row=2, values_only=True):
        if r[0] is None:
            continue
        y, lineno = int(r[0]), int(r[1])
        if lineno in (_DPCE_PCE_LINE, _DPCE_HEALTH_LINE):
            data[(y, lineno)] = (float(r[4]), [float(x) for x in r[5:15]])
    wb.close()
    out = {}
    for g, deciles in DPCE_GROUP_DECILES.items():
        out[g] = {}
        for y in range(2000, 2020):
            H, hsh = data[(y, _DPCE_HEALTH_LINE)]
            P, psh = data[(y, _DPCE_PCE_LINE)]
            out[g][y] = (sum(hsh[d - 1] for d in deciles) * H) / (sum(psh[d - 1] for d in deciles) * P)
    return out


def build_hs(scenario='dickman_revised'):
    """Healthcare share of consumption, annual 1988-2019.

    LEVELS: the three income-ranked anchors (1988/2000/2019). SHAPE 2000-2019: the
    observed dPCE annual path, re-levelled by a piecewise-linear offset that is exact
    at the 2000 and 2019 anchors (ADR-0020; ADR-0018 pattern), so anchor-year values
    — and hence the endpoint wedge — are unchanged by construction relative to the
    anchor dicts. Pre-2000 (legacy window) stays on the cubic spline through the
    three anchors.
    """
    from scipy.interpolate import CubicSpline
    src = hs_anchors_dickman if scenario == 'dickman_revised' else hs_anchors_transfer_v5
    obs = load_dpce_hs_shape()
    out = {}
    for g, anchors in src.items():
        cs = CubicSpline(ANCHOR_YEARS, anchors)
        vals = []
        offset_knots = [anchors[1] - obs[g][2000], anchors[2] - obs[g][2019]]
        for y in YEARS:
            if y < 2000:
                vals.append(float(cs(y)))
            else:
                vals.append(obs[g][y] + _pwlinear(y, [2000, 2019], offset_knots))
        out[g] = pd.Series(vals, index=YEARS).clip(lower=0.01, upper=0.50)
        out[g].index.name = 'year'
    return out

# ---- CBO/MEPS shape-input loaders (stdlib csv; ADR-0018) -------------------

def _pwlinear(x, xs, ys):
    """Linear interpolation across sorted knot years xs. Clamps to the end values
    outside [xs[0], xs[-1]] (the supported year range never needs extrapolation)."""
    if x <= xs[0]:
        return ys[0]
    if x >= xs[-1]:
        return ys[-1]
    for i in range(len(xs) - 1):
        if xs[i] <= x <= xs[i + 1]:
            t = (x - xs[i]) / (xs[i + 1] - xs[i])
            return ys[i] + t * (ys[i + 1] - ys[i])
    return ys[-1]


def _load_cbo():
    """CBO Pub 59509 by (income_group, year). Returns (admin_fraction, ibtt, mtt).

    admin_fraction[g, y] = (medicare + medicaid_and_chip) / (medicare + medicaid_and_chip
    + employer_contrib_health_ins) — the CBO admin-vs-commercial split on a
    premiums/contributions basis (CBO has no OOP; see ADR-0013/0018).
    """
    def _read(fname):
        out = {}
        with open(_RAW / fname) as f:
            for r in csv.DictReader(f):
                if r['household_type'] != 'all_households':
                    continue
                try:
                    y = int(r['year'])
                except (ValueError, KeyError):
                    continue
                out[(r['income_group'], y)] = r
        return out

    ib, mt = _read(_CBO_IBTT), _read(_CBO_MTT)
    frac = {}
    for (label, y), row in ib.items():
        if (label, y) not in mt:
            continue
        admin = float(row['medicare']) + float(mt[(label, y)]['medicaid_and_chip'])
        esi = float(row['employer_contrib_health_ins'])
        if admin + esi:
            frac[(label, y)] = admin / (admin + esi)
    return frac, ib, mt


def _cbo_top40_fraction(ib, mt):
    """CBO admin-fraction for the aggregated top-40% (Q4+Q5) — the CBO counterpart of
    the MEPS 'High income' bucket used as the shared extended-panel level anchor."""
    out = {}
    for y in EXT_YEARS:
        admin = esi = 0.0
        for label in ('fourth_quintile', 'highest_quintile'):
            admin += float(ib[(label, y)]['medicare']) + float(mt[(label, y)]['medicaid_and_chip'])
            esi += float(ib[(label, y)]['employer_contrib_health_ins'])
        out[y] = admin / (admin + esi)
    return out


def _meps_high_income():
    """MEPS 'High income' (~top-40%) admin-ratio and OOP share at 2000/2019, read from
    the raw SoP CSVs. Shared LEVEL anchor for the extended top-of-distribution panel.
    admin = Medicare+Medicaid+Other, commercial = Private (channel collapse, ADR-0013).
    """
    res = {}
    for y, fn in _MEPS_FILES.items():
        rows = {r['source_of_payment']: r for r in csv.DictReader(open(_RAW / fn))}
        col = 'High income'
        any_src = float(rows['Any source'][col])
        admin = sum(float(rows[k][col]) for k in ('Medicare', 'Medicaid', 'Other'))
        commercial = float(rows['Private'][col])
        oop = float(rows['Out of pocket'][col])
        res[y] = {'r': admin / (admin + commercial), 'oop': oop / any_src}
    return res


def _meps_admin_subshares():
    """Within-admin Medicare/Medicaid/Other sub-shares per group at 2000 and 2019.

    The model's admin leg is `admin = Medicare + Medicaid + Other` (channel collapse,
    ADR-0013). This splits that fraction into its three components, observed from MEPS
    HC source-of-payment dollars. Returns {year: {g: (w_medicare, w_medicaid, w_other)}}
    where the three sum to 1 (the composition *of* the admin fraction, not of total
    spend). Tier-A quality (same MEPS SoP source as the payer-mix levels), observed at
    exactly the two anchor years that define the 2000->2019 wedge. See ADR-0019.
    """
    res = {}
    for y, fn in _MEPS_FILES.items():
        rows = {r['source_of_payment']: r for r in csv.DictReader(open(_RAW / fn))}
        res[y] = {}
        for g, cols in MEPS_GROUP_COLS.items():
            med = sum(float(rows['Medicare'][c]) for c in cols)
            mcd = sum(float(rows['Medicaid'][c]) for c in cols)
            oth = sum(float(rows['Other'][c]) for c in cols)
            tot = med + mcd + oth
            res[y][g] = (med / tot, mcd / tot, oth / tot)
    return res


def admin_subshares(scenario='dickman_revised'):
    """Window-averaged (2000/2019) within-admin sub-shares per group (ADR-0019).

    Returns {g: (w_medicare, w_medicaid, w_other)} for g in Q1/Q2/Q3/B50, summing to 1.
    These weight the group-specific blended administered-price differential
    `delta_g = w_medicare*delta_Medicare + w_medicaid*delta_Medicaid + w_other*delta_Medicare`
    (the small "Other" admin slice is treated as Medicare-like; flagged in ADR-0019).

    The constant-over-window treatment (a single delta_g per group) mirrors ADR-0017's
    constant-delta framing, so the sub-shares are collapsed to their 2000/2019 mean. The
    sub-shares move little across the window (Q1 Medicaid 0.45->0.47, Q3 Medicaid
    0.12->0.19) and the 2000->2019 wedge is endpoint-exact regardless. B50 uses the
    admin-dollar-weighted blend of Q1/Q2/Q3 (pop weights 0.4/0.4/0.2 x each group's
    admin fraction), consistent with the build_payer B50 aggregation.
    """
    sub = _meps_admin_subshares()
    src = payer_anchors_dickman if scenario == 'dickman_revised' else payer_anchors_transfer_v5
    out = {}
    for g in ['Q1', 'Q2', 'Q3']:
        s00, s19 = sub[2000][g], sub[2019][g]
        out[g] = tuple((a + b) / 2.0 for a, b in zip(s00, s19))
    # B50: weight each group by pop_weight * window-avg admin fraction (renormalized).
    pw = {'Q1': 0.4, 'Q2': 0.4, 'Q3': 0.2}
    afrac = {}
    for g in ['Q1', 'Q2', 'Q3']:
        a00 = src[g]['admin'][1] / (src[g]['admin'][1] + src[g]['commercial'][1] + src[g]['oop'][1])
        a19 = src[g]['admin'][2] / (src[g]['admin'][2] + src[g]['commercial'][2] + src[g]['oop'][2])
        afrac[g] = (a00 + a19) / 2.0
    wsum = sum(pw[g] * afrac[g] for g in ['Q1', 'Q2', 'Q3'])
    b50 = [sum(pw[g] * afrac[g] * out[g][k] for g in ['Q1', 'Q2', 'Q3']) / wsum for k in range(3)]
    out['B50'] = tuple(b50)
    return out


def build_payer(scenario='dickman_revised'):
    """Payer mix for Q1/Q2/Q3/B50, annual 1988-2019.

    LEVELS from MEPS anchors (the `payer_anchors_*` dicts); the admin-vs-commercial
    SHAPE between anchors is the observed CBO Pub 59509 annual path, re-levelled onto
    MEPS by a piecewise-linear offset that is exact at every anchor year. OOP, which
    CBO does not measure, stays on the MEPS-anchored cubic spline. B50 is the ADR-0013
    pop-weighted blend 0.4·Q1 + 0.4·Q2 + 0.2·Q3 of the annual series. See ADR-0018.
    """
    from scipy.interpolate import CubicSpline
    src = payer_anchors_dickman if scenario == 'dickman_revised' else payer_anchors_transfer_v5
    frac, _ib, _mt = _load_cbo()
    out = {}
    for g in ['Q1', 'Q2', 'Q3']:
        label = CBO_GROUP[g]
        # offset[anchor] = MEPS target admin-ratio - CBO admin-fraction (cancels the
        # basis gap exactly at each anchor); interior offset is piecewise-linear.
        offset = []
        for ai, ky in enumerate(ANCHOR_YEARS):
            a, c = src[g]['admin'][ai], src[g]['commercial'][ai]
            offset.append(a / (a + c) - frac[(label, ky)])
        oop_cs = CubicSpline(ANCHOR_YEARS, src[g]['oop'])
        df = pd.DataFrame(index=YEARS, columns=['admin', 'commercial', 'oop'], dtype=float)
        for y in YEARS:
            r = min(1.0, max(0.0, frac[(label, y)] + _pwlinear(y, ANCHOR_YEARS, offset)))
            oop = max(0.0, float(oop_cs(y)))
            non_oop = max(0.0, 1.0 - oop)
            df.loc[y] = [non_oop * r, non_oop * (1.0 - r), oop]
        df = df.div(df.sum(axis=1), axis=0)
        df.index.name = 'year'
        out[g] = df
    b50 = 0.4 * out['Q1'] + 0.4 * out['Q2'] + 0.2 * out['Q3']
    out['B50'] = b50.div(b50.sum(axis=1), axis=0)
    out['B50'].index.name = 'year'
    return out


def build_payer_extended(scenario='dickman_revised'):
    """Full distributional payer-mix panel CBO unlocks, 2000-2019.

    Q1/Q2/Q3/B50: identical to build_payer (each individually MEPS-anchored).
    Q4, Q5, P81_90, P91_95, P96_99, Top1: CBO shape, re-levelled onto a SINGLE shared
    MEPS level anchor — the 'High income' (~top-40%) bucket, the finest MEPS resolves
    above Q3. CBO therefore supplies both their time-path AND their inter-group spread,
    so the spread among Q4+ is on the CBO premium/contribution basis and is NOT
    MEPS-validated (two-axis caveat, ADR-0018). Use for the distributional gradient
    panel, not as per-group Tier-A levels above Q3.
    """
    core = build_payer(scenario)
    frac, ib, mt = _load_cbo()
    high = _meps_high_income()
    f_top40 = _cbo_top40_fraction(ib, mt)
    knots = [2000, 2019]
    offset = [high[y]['r'] - f_top40[y] for y in knots]      # shared top-40% re-level
    oop_anchor = [high[y]['oop'] for y in knots]

    out = {g: core[g].loc[EXT_YEARS].copy() for g in ('Q1', 'Q2', 'Q3', 'B50')}
    for g in EXT_TOP_GROUPS:
        label = CBO_GROUP[g]
        df = pd.DataFrame(index=EXT_YEARS, columns=['admin', 'commercial', 'oop'], dtype=float)
        for y in EXT_YEARS:
            r = min(1.0, max(0.0, frac[(label, y)] + _pwlinear(y, knots, offset)))
            oop = max(0.0, _pwlinear(y, knots, oop_anchor))
            non_oop = max(0.0, 1.0 - oop)
            df.loc[y] = [non_oop * r, non_oop * (1.0 - r), oop]
        df = df.div(df.sum(axis=1), axis=0)
        df.index.name = 'year'
        out[g] = df
    return out

# ============================================================
# Verify time-varying weights at intermediate years
# ============================================================
def verify_time_varying():
    """Critical critique-3 check: confirm the time-varying hs path is actually firing.

    Post-ADR-0020 the 2000-2019 interior is the observed dPCE shape (re-levelled), so
    interior years are NOT constrained to lie between the anchor values (the observed
    Q1 path dips mid-decade before the ACA-era rise). The invariants are: anchor-year
    exactness, and a non-constant interior.
    """
    hs = build_hs('transfer_v5')
    for g, anchors in hs_anchors_transfer_v5.items():
        for ay, av in zip(ANCHOR_YEARS, anchors):
            got = hs[g].loc[ay]
            assert abs(got - av) < 1e-9, f"{g} anchor {ay}: {got} != {av}"
    q1_2005 = hs['Q1'].loc[2005]
    q1_2010 = hs['Q1'].loc[2010]
    assert abs(q1_2005 - q1_2010) > 0.005, "Q1 hs is suspiciously constant 2005-2010"
    print(f"✓ Time-varying weights confirmed firing (anchors exact, interior non-constant).")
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
