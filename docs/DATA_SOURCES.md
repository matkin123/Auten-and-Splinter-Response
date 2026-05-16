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
- **2000:** AHRQ MEPS HC Source-of-Payment by Income Quintile. Tier-C → Tier-A after
  Session B.
- **2019:** CBO 2018 DHI Exhibit 3 + MEPS HC 2019 cross-check. Tier-C → Tier-A after
  Session B.

## Indicator series

- **CMS NHE Table 21**, *Per-Enrollee Estimates of Private Health Insurance* — YoY growth
  as indicator for KFF 1988–1998 (ADR-0009, Session A). Tier-A after extraction.
  - URL: https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data
  - File path (post-download): `data/raw/Table_21_*.xlsx`

## Literature counterweights (used in ADRs, not in model directly)

- HCCI annual *Health Care Cost and Utilization Reports* — α upper bound
- Cutler, D. (various) — α lower bound via hedonic adjustment
- Sheiner & Malinovskaya — administered vs commercial price divergence
- Cooper et al. (2019) *QJE* — hospital pricing dispersion supporting α upward
