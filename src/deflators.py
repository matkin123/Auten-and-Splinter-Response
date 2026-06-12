"""
Core model: construct group-specific alternative deflators.

This is the engine. Given:
  - PCE deflator, PCE healthcare, CPI medical, commercial premiums (price series)
  - Healthcare share of consumption (hs[g, t])
  - Payer mix (admin/commercial/OOP)[g, t]
  - α (commercial-vs-administered wedge parameter)

it produces alt[g, t] — the group-specific deflator — and real_alt[g, t]:
A&S's nominal income divided by alt[g, t] rather than PCE[t].

Model spec (v2, α=0.50 baseline) — from Transfer File V5 Section 4.

Step 1: PCE decomposition (Tornqvist log-share)
    log(pce_ex_health[t]) = (log(pce[t]) − s_health[t]·log(pce_health[t]))
                            / (1 − s_health[t])

Step 2: α-blended commercial price
    log(commercial_price[t]) = log(commercial_nominal[2019])
                              + α · (log(commercial_nominal[t]) − log(commercial_nominal[2019]))

Step 3: Group-specific healthcare index (geometric mean)
    log(GHI[g,t]) = w_admin[g,t]·log(pce_health[t])
                   + w_commercial[g,t]·log(commercial_price[t])
                   + w_oop[g,t]·log(cpi_med[t])

Step 4: Alternative deflator (Tornqvist blend with non-healthcare PCE)
    log(alt[g,t]) = hs[g,t]·log(GHI[g,t]) + (1 − hs[g,t])·log(pce_ex_health[t])

Step 5: Real income under alt
    real_alt[g,t] = at[g,t] · pce[t] / alt[g,t]
"""
import numpy as np
import pandas as pd
from pathlib import Path

import prices_real as P  # REAL FRED+KFF data; replaces placeholder
import shares_and_payer as SP
from paths import PCE_DEFLATOR_CSV, INCOME_AT_CSV


def build_deflators(alpha=0.50, anchor_scenario='dickman_revised',
                    admin_price_source='bea', medicare_delta_pp=0.25,
                    medicaid_delta_pp=None, verbose=True):
    """Construct alt-deflator series for all groups for a given α and anchor scenario.

    admin_price_source : {'bea', 'medicare', 'blended'}
        Price proxy for the *administered* (Medicare/Medicaid) leg of each group's
        healthcare basket (Step 3 GHI only).
          'bea'      — BEA PCE-Healthcare all-payer index (baseline; ADR-0017
                       keeps this as the headline).
          'medicare' — BEA discounted by `medicare_delta_pp` pp/yr, the SAME single
                       differential for every group (reported sensitivity, ADR-0017).
          'blended'  — group-specific blended differential δ_g (ADR-0019): the admin
                       leg is split into Medicare/Medicaid/Other sub-shares per group
                       (SP.admin_subshares) and discounted by
                       δ_g = w_medicare·medicare_delta_pp + w_medicaid·medicaid_delta_pp
                       + w_other·medicare_delta_pp. Lets Medicaid carry its own
                       (unidentified, swept) differential, which loads onto the
                       Medicaid-heavy bottom group.
        The ex-health decomposition (Step 1) ALWAYS uses BEA PCE-Health: it is a
        national-accounts identity (PCE-total minus PCE-health), independent of
        the group admin proxy choice.
    medicare_delta_pp : float
        Medicare-vs-BEA growth differential (pp/yr). 0.25 is the primary-series
        Medicare estimate (ADR-0017, scripts/medicare_delta_primary.py). Used by
        both 'medicare' and 'blended' (kept fixed in the blend).
    medicaid_delta_pp : float or None
        Medicaid-vs-BEA growth differential (pp/yr), used only when
        admin_price_source='blended'. δ_Medicaid is UNIDENTIFIED (no national annual
        Medicaid price series; ADMIN_PRICE_COVERAGE.md §3) and is therefore a swept
        scenario knob, not a computed value. None defaults to medicare_delta_pp
        (parity: δ_g collapses to the single Medicare differential for every group, so
        'blended' reproduces 'medicare' exactly — the ADR-0019 central case).

    Returns:
        dict with keys 'pce', 'pce_ex_health', 'commercial_price', 'admin_price',
                       'ghi' (dict by group), 'alt' (dict by group),
                       'hs' (dict by group), 'payer' (dict by group),
                       'alpha', 'scenario', 'admin_price_source'
    """
    # ---- Load price series ----
    pce_csv = pd.read_csv(PCE_DEFLATOR_CSV, index_col='year')
    pce = pce_csv['PCE']
    pce_health = P.pce_health
    cpi_med = P.cpi_med
    commercial_nominal = P.commercial_nominal
    s_health = P.s_health_aggregate

    # ---- Build time-varying weights ----
    hs = SP.build_hs(anchor_scenario)
    payer = SP.build_payer(anchor_scenario)

    # ---- Administered-leg price proxy (Step 3 only; Step 1 stays BEA) ----
    # admin_price_g maps each group to its admin price series. For 'bea'/'medicare'
    # the series is identical across groups; for 'blended' it is group-specific.
    GROUPS = ['Q1', 'Q2', 'Q3', 'B50']
    delta_g = None
    if admin_price_source == 'bea':
        admin_price_g = {g: pce_health for g in GROUPS}
    elif admin_price_source == 'medicare':
        admin_price_g = {g: P.medicare_admin_price(medicare_delta_pp) for g in GROUPS}
    elif admin_price_source == 'blended':
        d_mcd = medicare_delta_pp if medicaid_delta_pp is None else medicaid_delta_pp
        sub = SP.admin_subshares(anchor_scenario)
        delta_g = {}
        admin_price_g = {}
        for g in GROUPS:
            w_med, w_mcd, w_oth = sub[g]
            delta_g[g] = w_med * medicare_delta_pp + w_mcd * d_mcd + w_oth * medicare_delta_pp
            admin_price_g[g] = P.medicare_admin_price(delta_g[g])
    else:
        raise ValueError(
            f"admin_price_source must be 'bea', 'medicare' or 'blended', got {admin_price_source!r}")

    # ---- Step 1: PCE ex-healthcare via Tornqvist log-share decomposition ----
    pce_ex_health = np.exp(
        (np.log(pce) - s_health * np.log(pce_health)) / (1 - s_health)
    )
    pce_ex_health.name = 'pce_ex_health'

    # ---- Step 2: α-blended commercial price ----
    log_2019 = np.log(commercial_nominal.loc[2019])
    log_nom = np.log(commercial_nominal)
    commercial_price = np.exp(log_2019 + alpha * (log_nom - log_2019))
    commercial_price.name = 'commercial_price'

    # ---- Step 3: GHI for each group ----
    ghi = {}
    for g in ['Q1', 'Q2', 'Q3']:
        log_ghi = (
            payer[g]['admin']      * np.log(admin_price_g[g]) +
            payer[g]['commercial'] * np.log(commercial_price) +
            payer[g]['oop']        * np.log(cpi_med)
        )
        ghi[g] = np.exp(log_ghi)
        ghi[g].name = f'ghi_{g}'

    # B50 GHI: build by pop-weighted aggregation of Q1, Q2, and D5-equivalent.
    # In the Q1/Q2/Q3 redesign, B50 = (2*Q1 + 2*Q2 + D5)/5, where D5 is derived
    # internally and never shown. For deflator purposes, B50's GHI is built from
    # B50's own payer-mix anchors directly (consistent with transfer file V5).
    log_ghi_b50 = (
        payer['B50']['admin']      * np.log(admin_price_g['B50']) +
        payer['B50']['commercial'] * np.log(commercial_price) +
        payer['B50']['oop']        * np.log(cpi_med)
    )
    ghi['B50'] = np.exp(log_ghi_b50)
    ghi['B50'].name = 'ghi_B50'

    # ---- Step 4: alt deflator for each group ----
    alt = {}
    for g in ['Q1', 'Q2', 'Q3', 'B50']:
        log_alt = hs[g] * np.log(ghi[g]) + (1 - hs[g]) * np.log(pce_ex_health)
        alt[g] = np.exp(log_alt)
        alt[g].name = f'alt_{g}'

    if verbose:
        print(f"\n=== Deflators built (α={alpha}, scenario={anchor_scenario}, "
              f"admin={admin_price_source}"
              + (f" δ={medicare_delta_pp}pp" if admin_price_source == 'medicare' else "")
              + (f" δ_Mcd={medicare_delta_pp if medicaid_delta_pp is None else medicaid_delta_pp}pp"
                 if admin_price_source == 'blended' else "")
              + ") ===")
        print(f"PCE[1988]              = {pce.loc[1988]:.4f}  (expect 53.0845)")
        print(f"pce_ex_health[1988]    = {pce_ex_health.loc[1988]:.4f}")
        if delta_g is not None:
            print("blended δ_g (pp/yr):  " + "  ".join(f"{g}={delta_g[g]:.3f}" for g in GROUPS))
        ap_q1 = admin_price_g['Q1']
        print(f"admin_price[Q1,1988]   = {ap_q1.loc[1988]:.4f}  "
              f"(×{100/ap_q1.loc[1988]:.3f} to 2019)")
        print(f"commercial_price[1988] = {commercial_price.loc[1988]:.4f}")
        print(f"\nalt[g, 1988] (model says all should be near pce[1988]=53.08 but tilted up):")
        for g in ['Q1', 'Q2', 'Q3', 'B50']:
            print(f"  alt[{g:3s}, 1988] = {alt[g].loc[1988]:.4f}")

    return dict(
        pce=pce, pce_ex_health=pce_ex_health, pce_health=pce_health,
        admin_price=admin_price_g['B50'], admin_price_g=admin_price_g, delta_g=delta_g,
        cpi_med=cpi_med, commercial_nominal=commercial_nominal,
        commercial_price=commercial_price,
        ghi=ghi, alt=alt, hs=hs, payer=payer,
        s_health=s_health,
        alpha=alpha, scenario=anchor_scenario,
        admin_price_source=admin_price_source,
        medicare_delta_pp=medicare_delta_pp, medicaid_delta_pp=medicaid_delta_pp,
    )


def compute_real_income(deflators):
    """Apply alt-deflators to A&S after-tax income series."""
    inc = pd.read_csv(INCOME_AT_CSV, index_col='year')
    pce = deflators['pce']
    alt = deflators['alt']

    real_pce = inc.copy()   # A&S's published series (PCE-deflated, already)

    # Apply alt deflator: real_alt = at * pce / alt
    real_alt = {}
    for g in ['Q1', 'Q2', 'Q3', 'B50']:
        real_alt[g] = inc[g] * pce / alt[g]
        real_alt[g].name = f'real_alt_{g}'
    real_alt_df = pd.DataFrame(real_alt)

    return real_pce, real_alt_df


def index_to_base(series_or_df, base_year=2000):
    """Index a series/dataframe to base_year = 100.

    Default base 2000 per ADR-0016 (headline window 2000->2019). Pass
    base_year=1988 for the legacy 1988-base sensitivity.
    """
    if isinstance(series_or_df, pd.Series):
        return 100.0 * series_or_df / series_or_df.loc[base_year]
    else:
        return 100.0 * series_or_df.div(series_or_df.loc[base_year], axis=1)


def headline_results(real_pce, real_alt, base_year=2000):
    """Compute the headline gap at 2019 for each group, vs. base year.

    Default base 2000 per ADR-0016. The 2000 and 2019 payer-mix anchors are both
    Tier-A (MEPS, ADR-0013); 1988 carries the Tier-B/C anchors and the framing-
    inconsistency caveat (ANCHOR_AUDIT item 5). Pass base_year=1988 for the legacy
    sensitivity.
    """
    pce_indexed = index_to_base(real_pce, base_year)
    alt_indexed = index_to_base(real_alt, base_year)

    rows = []
    for g in ['Q1', 'Q2', 'Q3', 'B50']:
        pce_end = pce_indexed.loc[2019, g]
        alt_end = alt_indexed.loc[2019, g]
        gap_pp = pce_end - alt_end
        # share of A&S growth dissolved: gap / (pce_end - 100)
        as_growth = pce_end - 100
        share_dissolved = gap_pp / as_growth if as_growth > 0 else float('nan')
        rows.append({
            'group': g, 'base_year': base_year,
            'pce_2019': pce_end, 'alt_2019': alt_end,
            'gap_pp': gap_pp, 'as_growth': as_growth,
            'share_dissolved': share_dissolved,
        })
    return pd.DataFrame(rows)


if __name__ == '__main__':
    # Baseline build
    defl = build_deflators(alpha=0.50, anchor_scenario='dickman_revised')
    real_pce, real_alt = compute_real_income(defl)

    print("\n=== Headline 2000→2019 results (ADR-0016 primary window) ===")
    res2000 = headline_results(real_pce, real_alt, base_year=2000)
    print(res2000.to_string(index=False, float_format='%.3f'))

    print("\n=== Legacy 1988→2019 sensitivity (Tier-B/C 1988 anchors; ADR-0016) ===")
    res1988 = headline_results(real_pce, real_alt, base_year=1988)
    print(res1988.to_string(index=False, float_format='%.3f'))
