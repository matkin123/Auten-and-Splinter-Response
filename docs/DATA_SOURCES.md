# Data Sources

Authoritative list of every input series used in the model. For tier classification, see
`ANCHOR_AUDIT.md`. For deflator construction, see `decisions/0002-tornqvist-decomposition.md`
and `decisions/0003-alpha-blend-kff-toward-bea.md`.

## Primary income data

### A&S replication file
- **Source:** Auten & Splinter (2024) JPE 132(7), DOI 10.1086/728741
- **Archive:** https://github.com/johniselin-econ/evasion_inequality
- **Local path (post-clone):** `data/raw/AutenSplinter-IncomeIneq.xlsx`
- **Key sheet:** `C3-Avg Inc` (after-tax broad real income, 2019$)

### Verified column mappings (pandas header=None, 0-indexed)

| Series | Column |
| --- | --- |
| PCE deflator (sheet `C0-Ref Stats`) | 23 |
| AT Q1 (P0–20) | 13 |
| AT Q2 (P20–40) | 14 |
| AT Q3 (P40–60) | 15 |
| AT Q4 (P60–80) | 16 |
| AT Q5 (P80–100) | 17 |
| AT B50 (P0–50) | 51 |
| AT Top 10 | 80 |
| AT Top 5 | 81 |

PCE deflator stored as inverse form P_2019 / P_t. Convert via:

```
pce[yr] = 100 * (col23_at_2019) / (col23_at_yr)
```

## Price series (Tier-A, FRED)

| Series | FRED code | Coverage | Use |
| --- | --- | --- | --- |
| BEA PCE Healthcare price index | `DHLCRG3A086NBEA` | 1929– | Commercial-price α-blend (ADR-0003) |
| BLS CPI Medical Care (annualized) | `CPIMEDNS` | 1947– | Out-of-pocket healthcare price |
| BEA aggregate PCE-health share | `DHLCRC1A027NBEA` / `PCECA` | 1929– | Sanity check on group hs anchors |

## Commercial premiums (KFF EHBS)

- **1999–2025:** KFF EHBS annual reports, family-premium published values. Tier-A.
- **1988, 1989, 1990, 1993, 1996, 1998:** KFF 2002 EHBS Exhibit 1.2, *growth rates only*.
  Tier-A as growth rates; level chain via NHEA-indicator interpolation (ADR-0009,
  Session A).
- **Not comparable:** 1991, 1992, 1994, 1995, 1997 (per ADR-0008).

## Payer-mix anchors

- **1988:** Dickman et al. (2016) *Health Affairs*, Q1 admin share 50%. Tier-B (ADR-0004).
- **2000:** AHRQ MEPS HC Source-of-Payment by Poverty Status (POVCAT). Tier-A
  after Session B (ADR-0013).
  - URL: https://datatools.ahrq.gov/meps-hc/ → Use, Expenditures, and Population →
    Cross-sectional → Year 2000 → Estimates "Total expenditures ($)" → Primary
    Groups "Source of payment" → Secondary Groups "Poverty status" → download CSV.
  - File path (post-download): `data/raw/meps_hc_sop_total_2000.csv`
- **2019:** AHRQ MEPS HC Source-of-Payment by Poverty Status (POVCAT). Tier-A
  after Session B (ADR-0013). Cross-validated against CBO Pub 59509 imputed
  Medicaid+Medicare+ESI by quintile.
  - URL: same as 2000, with year 2019.
  - File path: `data/raw/meps_hc_sop_total_2019.csv`
- **CBO cross-validation:** Congressional Budget Office *Distribution of
  Household Income* — Pub 57061 (1979–2018) and Pub 59509 (1979–2020). Imputed
  Medicaid+CHIP, Medicare, and employer-paid health-insurance premiums by
  household-income quintile. Tier-A.
  - URLs: https://www.cbo.gov/publication/57061 and
    https://www.cbo.gov/publication/59509 (look for "Additional data for
    researchers" zip).
  - File paths: `data/raw/cbo_57061_*.csv` and `data/raw/cbo_59509_*.csv` (tables
    05 and 06 from each zip, "households ranked by inc before trans tax" view).

## Healthcare-share shape and Q3 anchors (ADR-0020; Session 4-B)

- **BLS–BEA Distributional PCE prototype** — annual PCE by expenditure decile,
  2000–2023; supplies the hs[g,t] interior SHAPE 2000–2019 (Tier-B, SHAPE-only:
  expenditure-ranked equivalized CU deciles, not income-ranked tax units; health =
  line 16 "Health care" SERVICES ONLY — prescription drugs sit inside Other
  nondurable goods and are not separable). See `docs/HS_COVERAGE.md`.
  - URL: https://www.bls.gov/cex/dpce.htm (bls.gov bot-blocks scripted access —
    manual browser download).
  - File path: `data/raw/distributional-pce-2000-2023.xlsx` (sheet `table1data`;
    columns year, lineno, pce_mp, pce_title, Total $B, Decile1..Decile10 shares
    of category total). Loader: `src/shares_and_payer.load_dpce_hs_shape()`.
  - Decile map: Q1=D1–2, Q2=D3–4, Q3=D5–6, B50=D1–5 (expenditure-ranked; state
    the ranking-basis caveat wherever used).
- **CBO Pub 59509 table 03** (average household income by quintile, 1979–2020,
  2020$) — denominator for the revised hs[Q3,2000/2019] anchors (ADR-0020).
  Same researchers' zip as the tables 05/06 already registered above; cbo.gov
  bot-blocks scripted access — retrieved via Wayback Machine
  (web.archive.org/web/20250222163256/ → additional-data-for-researchers.zip).
  - File path: `data/raw/cbo_59509_avg_household_income_1979_2020.csv`
    (household_type, income_group, year, market_inc, social_insurance_benefits,
    inc_before_transfers_taxes, means_tested_transfers, federal_taxes,
    inc_after_transfers_taxes).

## Indicator series

- **CMS NHE Table 21**, *Per-Enrollee Estimates of Private Health Insurance* — YoY growth
  as indicator for KFF 1988–1998 (ADR-0009, Session A). Tier-A after extraction.
  - URL: https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data
  - File path (post-download): `data/raw/Table_21_*.xlsx`

## Administered-price series (ADR-0017, δ_Medicare; Session 3-B)

Used by `scripts/medicare_delta_primary.py` to compute the primary-series Medicare
administered differential δ_Medicare ≈ 0.25 pp/yr vs BEA PCE-Health, 2000→2019.
See `docs/ADMIN_PRICE_COVERAGE.md` §5–§6 for the recipe and the full coverage map.

- **CMS "Actual Regulation Market Basket Updates"** — final-rule payment updates by
  Medicare setting and year (IPPS, OPPS, SNF, HHA, IRF/LTCH/IPF, ESRD, MEI, FQHC).
  Tier-A quality, ~85% of 2019 Medicare PHC coverage; Medicaid uncovered.
  - URL: https://www.cms.gov/data-research/statistics-trends-and-reports/medicare-program-rates-statistics/market-basket-data
    (file `actual-regulation-market-basket-updates.zip`)
  - File paths: `data/raw/actual-regulation-market-basket-updates.zip`,
    extracted to `data/raw/mbu_extract/Summary Web Table -- Actual (YYYYQq).csv`.
  - Convention: raw "Market Basket Update" pre-FY2012; "Market Basket Update less
    Productivity Adjustment" from FY2012 (ACA §3401); documented forecast-error
    finals folded in. HHA productivity adjustment begins CY2015.
- **AMA, *History of the Medicare Conversion Factor Under the SGR*** — actual PFS
  conversion-factor (CF) updates, the administered physician price (Table 10-3 +
  narrative). NOT the MEI (input-cost index).
  - URL: https://www.ama-assn.org/system/files/history-of-medicare-conversion-factor-under-the-sgr.pdf
  - File path: `data/raw/ama_medicare_conversion_factor_history.pdf`
- **CMS NHE2024** (National Health Expenditures by type of service and source of
  funds, CY 1960–2024) — Medicare/Medicaid PHC-by-setting weights.
  - URL: https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data/historical
  - Setting weights extracted in `docs/ADMIN_PRICE_COVERAGE.md` §1 (file not
    re-stored; the ~$M-by-setting table is transcribed in the coverage doc).
- **BEA PCE-Health** comparison series: `data/raw/pce_health_raw.csv` (FRED
  `DHLCRG3A086NBEA`), the all-payer index δ_Medicare is measured against.

## Literature counterweights (used in ADRs, not in model directly)

- HCCI annual *Health Care Cost and Utilization Reports* — α upper bound
- Cutler, D. (various) — α lower bound via hedonic adjustment
- Sheiner & Malinovskaya — administered vs commercial price divergence
- Cooper et al. (2019) *QJE* — hospital pricing dispersion supporting α upward
