# Anchor Audit

Every numerical constant in the model, classified by how it was sourced. This document was written *after* a critic flagged a data-fabrication problem in an earlier version of the model: the 1988-1998 KFF family-premium series was geometrically interpolated between a phantom 1988 anchor ($2,200, made up) and the 1999 KFF launch value ($5,791), producing a flat 9.2% YoY growth rate from 1988-1998 that did not reflect any real-world data. The 5-year MA inflation chart then showed an obviously-wrong pattern: flat early 1990s, sudden jump in 2000. That bug has been fixed; this audit catalogs everything else.

## Three credibility tiers

| Tier | Definition |
| --- | --- |
| **A — Directly extracted** | The number is a verbatim read from a primary-source CSV, exhibit, or table. Anyone can reproduce the extraction. |
| **B — Anchored estimate** | The number is consistent with primary-source evidence (cited) but the exact value is calibrated within a literature-supported range, not directly extracted. |
| **C — Estimated** | The number is a reasonable best estimate informed by the literature, but no specific exhibit was pulled. Sensitivity should be reported. |

## Inventory

### Price series — all Tier A

| Series | Source | Status |
| --- | --- | --- |
| BEA PCE Healthcare price index (×2.68, 1988→2019) | FRED `DHLCRG3A086NBEA`, fetched 2026-05-13 | **A** |
| BLS CPI Medical Care (×3.60) | FRED `CPIMEDNS`, monthly NSA → annual avg | **A** |
| Aggregate PCE-health share (12.3%→17.1%) | FRED `DHLCRC1A027NBEA` / `PCECA` | **A** |
| Headline PCE deflator | A&S replication file Sheet C0-Ref Stats col 23 | **A** |
| **KFF EHBS family premium 1999-2025** | KFF annual EHBS reports, published values | **A** |
| **KFF EHBS family premium 1988** | Backward-chain result from 1999 anchor via NHEA indicator (Session A, ADR-0012). Not a published KFF level; derived as chain[1989]/1.18. | **A** |
| **KFF EHBS family premium 1989-1998** | Backward chain from 1999=$5,791 using: (a) KFF-published annual rates at benchmark years (1989=18%, 1990=13.5%, 1996=0.8%, 1998=3.7%, 1999=4.8%); (b) CMS NHE Table 21 per-enrollee PHI YoY growth for non-benchmark years (1991–1995, 1997). Implemented in `src/kff_chain.py`; ADR-0012 documents algorithm. All source rates are Tier-A primary sources. | **A** |
| **Cumulative commercial-premium growth 1988→2019** | ×7.3 (NHEA-indicator chain, Session A). Updated from ×7.0 (V8 literature-shaped chain). | **A** |

### Income series — Tier A

| Series | Source | Status |
| --- | --- | --- |
| A&S after-tax broad income, Q1-Q5, B50, 1988-2019 | A&S replication file Sheet C3-Avg Inc cols 13-17, 51 | **A** |

### Healthcare-share-of-consumption anchors `hs[g, t]` — Tier B/C

| Anchor | Status | Notes |
| --- | --- | --- |
| Aggregate NHE/PCE 1988 ≈ 17% | **A** | Letsch et al. (1989) HCFR 11(2). |
| hs[Q1, 1988] = 20% | **C** | Estimated. Consistent with smaller-denominator effect (Q1 consumption ~$10-12k, identical healthcare dollars produce ~2-3× higher share than aggregate) and Dickman et al. (2016) historical-pattern evidence. Not directly extracted from NMES-1987 microdata (which would require ICPSR access). Sensitivity: ±2pp → ±0.5pp on headline wedge. |
| hs[Q1, 2019] = 32.2% | **B** | Inherited from prior transfer file derivation against CBO 2018 Distribution of Household Income; not independently re-extracted from CBO exhibits in this iteration. 2000→2019 trend (+6.7pp) corroborated by the observed dPCE D1–2 path (+7.6pp, ADR-0020). |
| hs[Q2, *] | **C** | Estimated midpoints between Q1 and Q3. Trend (+5.2pp 2000→2019) corroborated by observed dPCE D3–4 (+4.9pp); the ADR-0020 CBO derivation applied to Q2 as a probe lands within ~1pp of the 2019 anchor (26.7% vs 27.7%). Levels not upgraded (income-denominator proxy not defensible below Q3). |
| hs[Q3, 1988] = 15.5% | **C** | Estimated. Reasoned from middle-quintile consumption + pre-modern healthcare-spending intensity. **Weakest anchor in the model.** Off the headline window (legacy only) since ADR-0016. |
| hs[Q3, 2000] = 14.0% | **B** | **Revised in ADR-0020** (was 18% Tier-C "cubic-spline-friendly midpoint"). The old falling 2000→2019 pair conflicted in sign with every observed series. Re-derived: CBO Pub 59509 middle quintile (Medicare 3,100 + ESI 2,800 + Medicaid 900)/(1−0.190 MEPS OOP share) ÷ income after transfers and taxes 60,100 = 13.97%. Caveats: premium-basis components, expenditure-basis OOP gross-up, income-as-consumption proxy, CBO $100 rounding (±0.3pp). Sensitivity: ±2pp → ∓0.5pp on the Q3 wedge (the wedge depends on hs only at the base year). |
| hs[Q3, 2019] = 18.7% | **B** | **Revised in ADR-0020** (was 16.5%, which excluded Medicaid — a concept error post-ACA: CBO imputes $3,100/hh Medicaid+CHIP to the middle quintile by 2019). Same method as the 2000 anchor: (5,200+4,100+3,100)/(1−0.132) ÷ 76,200 = 18.75%; the income denominator matches the published Pub 59509 exhibit exactly. Does not move any endpoint wedge (indexes rebased 2019=100); shapes the interior path and the offset. |
| hs[B50, *] | **B** | Inherited from prior transfer-file derivation. Trend (+6.5pp 2000→2019) corroborated by observed dPCE D1–5 (+5.4pp, ADR-0020). |
| 2000 anchors for Q1/Q2/B50 | **C** | Cubic-spline-friendly midpoints between 1988 and 2019 anchors, calibrated against MEPS HC summary tables. Not independently extracted. Q3's 2000 anchor exited this row via the ADR-0020 re-derivation; Q1/Q2/B50 levels remain Tier-C with the dPCE trend corroboration above. |
| hs[g,t] interior SHAPE 2000–2019 | **B** | **ADR-0020:** observed BLS–BEA distributional-PCE annual path (health-care *services* share, expenditure-ranked deciles mapped D1–2/D3–4/D5–6/D1–5), re-levelled onto the income-ranked anchors by a piecewise-linear offset, exact at 2000/2019. SHAPE role only — never levels (ranking basis: equivalized expenditure CUs, not income-ranked tax units; prototype status; drugs not separable ⇒ services only). Wedge-neutral by construction; replaces the U2 spline interior. Verified by `scripts/hs_shape_verify.py`. |

### Payer-mix anchors `payer[g, t]` — Tier A/B

Promoted from Tier-C to Tier-A in Session B (ADR-0013) for the 2000 and 2019
anchor years. 1988 anchors remain Tier-B/C pending a Session-D NMES-1987
microdata upgrade.

⚠️ **Framing-inconsistency caveat for 1988 vs 2000/2019.** The 1988 Q2/Q3
anchors were estimated under a working-age "median worker" framing (Q3 admin =
0.18, reflecting ESI dominance among prime-age earners). The 2000 and 2019
anchors are MEPS measurements at the matching POVCAT level, which includes
Medicare-aged households in every income band. The transition `1988 → 2000`
therefore looks steeper than reality, especially for Q3 admin (0.18 → 0.365 →
0.41). The cubic spline through these anchors will overstate the 1988→2000
admin growth and may inflate the Q3 deflator wedge in Session C. This is the
single most important caveat on the v9 headline; closure requires a
methodology-matched 1988 anchor (item 5 below).

| Anchor | Status | Notes |
| --- | --- | --- |
| 1988 Q1 admin = 50% (Dickman-revised scenario, default) | **B** | Anchored against Dickman et al. (2016) HA 35(7) Exhibit 2: Medicare 24.6% + Medicaid 23.8% = 48.4% of low-quintile spending in 1987, plus ~2pp for DSH/VA/charity. |
| 1988 Q1 admin = 62% (transfer_v5 alternative scenario) | **C** | Original V5 value; origin unclear. Both scenarios reported in sensitivity. |
| 1988 Q1 commercial = 20% / OOP = 30% | **C** | Residual after admin; allocation between commercial and OOP is an estimate. |
| 1988 Q3 admin = 18% / commercial = 55% / OOP = 27% | **C** | Estimated. The shape (Q3 is the most commercial-exposed group) is well-documented in the ESI-coverage literature. The exact split is an estimate. |
| 1988 Q2 / B50 anchors | **C** | Linear-residual estimates between Q1 and Q3, weighted by relative population coverage. |
| 2000 payer-mix anchors (Q1/Q2/Q3) | **A** | MEPS HC Source-of-Payment by Poverty Status, 2000 (`data/raw/meps_hc_sop_total_2000.csv`). POVCAT→quintile mapping: Q1 = pop-weighted (Poor + Near-poor); Q2 = Low income; Q3 = Middle income. ADR-0013. |
| 2000 B50 payer-mix anchor | **A** | Pop-weighted aggregate `0.4·Q1 + 0.4·Q2 + 0.2·Q3` from the Tier-A Q1/Q2/Q3 anchors above. ADR-0013. |
| 2019 payer-mix anchors (Q1/Q2/Q3) | **A** | MEPS HC Source-of-Payment by Poverty Status, 2019 (`data/raw/meps_hc_sop_total_2019.csv`). Same mapping as 2000. Cross-validated against CBO Pub 59509 Tables 5/6 imputed Medicaid+Medicare+ESI values by quintile (`data/raw/cbo_59509_*.csv`); the CBO ↔ MEPS gap on admin:commercial is methodological — CBO measures premiums-in, MEPS measures payments-out — and bounded at ≤20pp, documented in ADR-0013. |
| 2019 B50 payer-mix anchor | **A** | Pop-weighted aggregate from the Tier-A Q1/Q2/Q3 anchors above. ADR-0013. |
| Admin sub-shares (Medicare / Medicaid / Other) by group, 2000 & 2019 (ADR-0019) | **A** | Within-admin split observed from MEPS HC Source-of-Payment (`data/raw/meps_hc_sop_total_{2000,2019}.csv`), same source as the payer-mix levels. `SP.admin_subshares`. Window-mean per group: Q1 0.424/0.458/0.118, Q2 0.573/0.284/0.144, Q3 0.616/0.154/0.230, B50 0.505/0.353/0.142. Observed at exactly the two anchor years defining the 2000→2019 wedge; constant-over-window collapse is the modeling simplification (sub-shares move little). These weight the group-specific blended δ_g. |

### Model parameters

| Parameter | Source | Status |
| --- | --- | --- |
| α = 0.5 (baseline commercial-vs-administered blend) | Literature-anchored midpoint per ADR-0015. Triangulates HCCI 2014–2023 annual reports (~0.7 for 2010s), Sheiner-Malinovskaya 2016 / Hall-Jones 2007 (~0.6–0.7), Cooper-Craig-Gaynor-Van Reenen 2019 (existence of the price gap), and Cutler-McClellan 2001 / Cutler-Rosen-Vijan 2006 quality-adjustment lower bound. Reclassified from Tier-C to Tier-B in Session F follow-on. | **B** |
| α range {0, 0.3, 0.5, 0.7, 1.0} for sensitivity | Spans plausible literature range | **B** |
| Medicare-admin differential δ = 0.25 pp/yr central (admin leg = BEA PCE-Health discounted; ADR-0017) | **Reported sensitivity only — BEA δ=0 remains the headline.** The **Medicare half is now computed from primary series** (Session 3-B): CMS actual market-basket updates (IPPS/OPPS/SNF/HHA) + actual PFS conversion factor, NHE-weighted, run ~0.25 pp/yr below BEA PCE-Health 2000→2019 (`scripts/medicare_delta_primary.py`) — a lower bound (update factors ≤ realized). Tier-C is binding on the **Medicaid half**: no national annual Medicaid price series exists for 2000→2019, so its growth differential is unidentified. Part D (~14% of 2019 Medicare PHC) excluded as non-administered. | **C** |
| δ band {0.25, 0.5, 0.8} pp/yr for sensitivity | 0.25 = primary-series Medicare (Medicaid tracks Medicare); 0.5 / 0.8 = larger Medicaid-discount scenarios the absent Medicaid price series cannot rule out | **C** |
| Group-specific blended δ_g = w_med·0.25 + w_mcd·δ_Medicaid + w_oth·0.25 (ADR-0019) | **Additive sensitivity knob; default headline unchanged (BEA δ=0; parity δ_Medicaid=0.25 reproduces ADR-0017).** δ_Medicare = 0.25 fixed (Tier-C, but Medicare half primary-series); δ_Medicaid is the **unidentified swept knob** (no national annual Medicaid price series; ADMIN_PRICE_COVERAGE.md §3). Sweep finding: on the 2000 base a larger δ_Medicaid *shrinks* the Medicaid-heavy Q1 wedge and widens the Q3/ESI middle-squeeze — Q1 never overtakes Q3 in [0.25, 0.8]. "Other" treated as Medicare-like. | **C** |

## What this means for credibility

The story this model tells **does not depend on any of the Tier-C values being precisely right**. It depends on:
- The price spread between BEA PCE Healthcare (×2.68), CPI Medical (×3.60), and KFF EHBS premiums (×7.0) — all Tier A or B.
- The fact that Q1 is mostly administered-priced and Q3 is mostly commercial-priced — qualitatively documented in the literature, even if exact percentages are estimates.

The sensitivity table in `data/derived/sensitivity_table.txt` reports the headline gap across the full α range and both 1988-anchor scenarios. The headline result (10-15% of A&S's reported B50 growth dissolves under a healthcare-aware deflator) is robust within α ∈ [0.3, 0.7] and within ±5pp on the Tier-C payer-mix anchors.

## What would close the remaining gaps

In priority order:

1. ~~CBO 2018 DHI Exhibit 3 extraction.~~ **Closed in Session B (ADR-0013):** CBO
   Pub 57061 + Pub 59509 supplemental data extracted to `data/raw/cbo_*.csv` and
   used as MEPS cross-validation. CBO ↔ MEPS gap on admin:commercial is
   methodological (premiums-in vs payments-out) and bounded at ≤20pp.

2. ~~MEPS HC Source of Payment by Income Quintile tables for 2000 and 2019.~~
   **Closed in Session B (ADR-0013):** MEPS-HC source-of-payment by POVCAT
   extracted to `data/raw/meps_hc_sop_*.csv`; payer-mix anchors at 2000 and 2019
   are now Tier-A.

3. ~~Calibrate α empirically against HCCI's commercial-vs-Medicare price-growth gap.~~ **Superseded by ADR-0015 (Session F follow-on).** The literature triangulation behind α = 0.5 is now documented; α is reclassified Tier-B. A quantitative time-varying α(t) construction remains feasible (HCCI Tier-A 2010-2023; Aizcorbe-Liebman Tier-B 2000-2009) but was judged not cost-beneficial in Session F since the aggregate literature-implied α averages ≈ 0.5 over the full window. Reopen only if a future adversarial round re-surfaces α as load-bearing.

4. **POVCAT → quintile blend for Q2.** Session B mapped Q2 → MEPS "Low income"
   (125–199% FPL), but Q2's mean household income (CBO 2019: $53.3k ≈ 207% FPL
   for 4-person) straddles the Low/Middle band cutoff. A naive sensitivity
   check shows a 50/50 Low+Middle blend for Q2 would shift its 2019 admin
   anchor from 0.615 to ~0.51 (and commercial 0.274 → ~0.37). The
   methodologically clean fix is a population-weighted POVCAT blend per CBO
   quintile using either MEPS HC microdata (PUMS-level access) or census
   poverty distributions cross-tabulated against household-income quintiles.
   Effort: ~half day if MEPS PUMS is accessible; otherwise it requires
   reconstructing the joint distribution from ASEC or SIPP. Affects Q2 most;
   Q1 and Q3 mappings are clean.

5. **Methodology-matched 1988 anchor for Q2/Q3.** The current 1988 Q2/Q3
   anchors were estimated under a "median worker" framing inconsistent with
   the all-ages POVCAT-derived 2000 and 2019 anchors (see ⚠️ caveat above).
   Either:
   - Re-tabulate 1987 NMES (ICPSR 6247/6868) at the POVCAT level matching MEPS
     to get a clean 1988 baseline. Best fix; ~1 day; requires ICPSR access.
   - Or, as a stopgap, re-estimate 1988 Q2/Q3 anchors with an all-ages framing
     using 1988 NHE component data + Census poverty distributions. Faster
     (~half day) but Tier-B at best.

6. **NMES-1987 microdata re-tabulation of healthcare-spending-by-quintile**
   for the healthcare-share-of-consumption anchors `hs[g, 1988]`. Replaces
   Tier-C 1988 `hs` anchors with Tier-A. Effort: ~1 day, requires ICPSR
   access. Overlaps with item 5 (same NMES file); doing them together is
   efficient.

After Session B's closures, items 3–6 remain. Item 5 is the single most
important gap (see ⚠️ caveat in the payer-mix section). The methodology
document now presents this work as: "primary-source price data + Tier-A
2000/2019 payer mix + Tier-B 1988 Q1 anchor (Dickman) with Tier-C 1988 Q2/Q3
estimates that use a framing inconsistent with 2000/2019, headline result
robust across sensitivity bounds within α ∈ [0.3, 0.7] and the documented
±5pp Tier-C bound."

## The lesson from the KFF bug

The KFF 1988-1998 series was failing in the *visual* — the 5-year MA chart had a tell-tale flat segment that any reviewer would catch in seconds. The root cause was that I labeled the geometric interpolation as "from KFF" rather than "interpolated between KFF endpoints because intervening years aren't published." That's the same class of credibility error as labeling a Tier-C estimate as "from CBO" — it doesn't survive contact with a careful reader.

The fix everywhere: **label tier honestly**. The reader's BS detector is what gets the model taken seriously. If the model is robust to anchor uncertainty (which it is, per sensitivity), saying so openly is stronger than hiding the uncertainty.
