# Data Provenance

Every value in `data/raw/` is traceable to a primary source. This document is the audit trail.

## Files

### `pce_health_raw.csv`
BEA PCE Healthcare chain-type price index, annual NSA, original index 2017 = 100.
- **Series**: `DHLCRG3A086NBEA` (BEA Account Code DHLCRG)
- **Retrieval**: FRED, https://fred.stlouisfed.org/series/DHLCRG3A086NBEA
- **Endpoint**: https://fred.stlouisfed.org/graph/fredgraph.csv?id=DHLCRG3A086NBEA
- **Refresh**: `python scripts/refresh_fred_data.py`
- **Coverage shipped**: 1988–2019 (32 rows)

### `cpi_med_raw.csv`
BLS Consumer Price Index, Medical Care, NSA, original index 1982-84 = 100. **Monthly source data is averaged here to annual.**
- **Series**: `CPIMEDNS` (BLS series CUUR0000SAM)
- **Retrieval**: FRED, https://fred.stlouisfed.org/series/CPIMEDNS
- **Refresh**: `python scripts/refresh_fred_data.py`
- **Coverage shipped**: 1988–2019 (32 rows, annual avg of 12 monthly obs each)

### `pce_nominal_and_share.csv`
Computed: aggregate healthcare share of consumer expenditures.
- **Numerator**: FRED `DHLCRC1A027NBEA` (BEA Account Code DHLCRC, PCE Healthcare nominal $)
- **Denominator**: FRED `PCECA` (BEA Account Code DPCERC, PCE total nominal $)
- **Refresh**: `python scripts/refresh_fred_data.py`
- **Coverage shipped**: 1988–2019

### `kff_family_premium.csv`
KFF Employer Health Benefits Survey family-coverage annual premium (employer + worker, all firm sizes weighted by covered workers).
- **Source**: KFF EHBS, 1999–2025. https://www.kff.org/series/employer-health-benefits-survey/
- **1988 baseline**: HIAA Employer Coverage Survey baseline value ($2,200) referenced by KFF as the historical anchor.
- **1989–1998**: KFF notes "data not available for all intervening years"; KPMG conducted the survey 1991–1998 but covered only large firms in 1991/1992/1994/1997. The intervening values shipped here are **geometric interpolations** between the 1988 HIAA baseline and the 1999 KFF launch value.
- **Refresh**: see `scripts/README_KFF.md` for the (manual) update procedure.
- **Coverage shipped**: 1988–2025 (38 rows)

### `pce_deflator.csv`
Auten & Splinter's own headline PCE deflator, as published in their replication file.
- **Source**: `AutenSplinter-IncomeIneq.xlsx`, Sheet `C0-Ref Stats`, column 23.
- **Note**: A&S stores PCE in **inverse form** (P[2019] / P[t]). The CSV here has it inverted to a standard index.
- **Refresh**: `python src/step1_extract_as_data.py` (requires the A&S xlsx in `data/raw/`)
- **Coverage shipped**: 1988–2019

### `income_at.csv`
After-tax broad-income series by group, in 2019 dollars (deflated by `pce_deflator.csv`).
- **Source**: `AutenSplinter-IncomeIneq.xlsx`, Sheet `C3-Avg Inc`.
- **Columns**: Q1 (col 13), Q2 (col 14), Q3 (col 15), Q4 (col 16), Q5 (col 17), B50 (col 51).
- **Refresh**: `python src/step1_extract_as_data.py`
- **Coverage shipped**: 1988–2019

## Anchor values used in the model (not shipped as CSVs)

These are constants defined inline in `src/shares_and_payer.py`.

### Healthcare-share-of-consumption, hs[group, year]
1988 and 2019 anchors with cubic-spline interpolation to 2000 and intermediate years.

| Group | 1988 | 2000 | 2019 |
| --- | --- | --- | --- |
| Q1  | 20%  | 26%  | 32% |
| Q2  | 18%  | 22%  | 28% |
| Q3  | 16%  | 18%  | 16% |
| B50 | 18%  | 22%  | 29% |

**Sanity-check source**: Letsch et al. (1989), "National Health Expenditures, 1988," *Health Care Financing Review* 11(2). Reports aggregate NHE/PCE ≈ 17% in 1988.
https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4193038/

### Payer mix, payer[group, year] (admin/commercial/OOP), 1988 anchor (Dickman-revised)

| Group | Admin | Commercial | OOP |
| --- | --- | --- | --- |
| Q1  | 50% | 20% | 30% |
| Q2  | 30% | 45% | 25% |
| Q3  | 18% | 55% | 27% |
| B50 | 34% | 38% | 28% |

**Source**: Dickman, Woolhandler, et al. (2016), "Health Spending For Low-, Middle-, And High-Income Americans, 1963–2012," *Health Affairs* 35(7), Exhibit 2. https://www.healthaffairs.org/doi/10.1377/hlthaff.2015.1024
Specifically: 1987 Medicare 24.6% + Medicaid 23.8% of lowest-quintile spending → ~48% public (+ small DSH/VA share → 50%).

### Payer mix, 2019 anchor

| Group | Admin | Commercial | OOP |
| --- | --- | --- | --- |
| Q1  | 78% |  7% | 15% |
| Q2  | 30% | 55% | 15% |
| Q3  | 13% | 73% | 14% |
| B50 | 45% | 40% | 15% |

**Source**: CBO (2018), *The Distribution of Household Income, 2018*, Exhibit 3 and supplemental tables. https://www.cbo.gov/publication/57061
OOP component from AHRQ MEPS Household Component. https://meps.ahrq.gov/mepsweb/

### α (commercial-vs-administered blend parameter)
Baseline α = 0.5. Calibrated against HCCI 2010–2019 commercial-vs-Medicare price-growth differential reports. https://healthcostinstitute.org/
Sensitivity reported across α ∈ {0, 0.3, 0.5, 0.7, 1.0}.
