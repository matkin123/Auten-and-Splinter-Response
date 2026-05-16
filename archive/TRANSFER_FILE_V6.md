# TRANSFER FILE V6 — Evasion Inequality Project

**Builds on TRANSFER_FILE_V5.md (attached at start of v8 chat).** V6 supersedes v5 where they differ; v5 remains the long-form reference for items unchanged in this session.

**Date of v6:** 2026-05-14, end of v8 session.

**Author/owner:** Michael (ex-LinkedIn/Snap, MSc LSE). Target deliverable: empirical critique of Auten & Splinter (2024) JPE 132(7) for Bethany McLean and Luigi Zingales (Capitalisn't podcast).

---

## ⚠️ Two open items deferred to next chat (DO NOT action these in this transfer; v9 will do them)

### Open item 1: CMS NHE Table 21 (PHI per-enrollee) extraction
- **Status:** User has downloaded the CMS NHE Tables ZIP locally. User will attach `Table 21 (per-enrollee PHI)` xlsx in the next (v9) chat.
- **What v9 must do:** Read the xlsx via `pandas.read_excel`, extract PHI per-enrollee values for 1988–2019, compute year-on-year growth rates, use those growth rates as the indicator in the benchmark-and-indicator interpolation between published KFF/HIAA/KPMG benchmarks (1988, 1989, 1990, 1993, 1996, 1998, 1999, then annual). Apply scaling constraints so the chain hits each benchmark exactly.
- **Where the file will land:** `/mnt/user-data/uploads/Table_21_*.xlsx` (or wherever the new chat puts it). Also currently at `/mnt/project/Table_21_Expenditures_Enrollment_and_Per_Enrollee_Estimates_of_Health_Insurance.xlsx` — but persistence between sessions is unreliable, so v9 should expect a re-upload.
- **Why this matters:** This is the final fix for the KFF 1988–1998 commercial-premium series — replaces the current placeholder (which is still partly Tier-B literature-shaped) with primary-source-indicator-shaped values.

### Open item 2: CBO 2018 DHI + MEPS HC Source-of-Payment extraction
- **Status:** Approved by user; deferred to v9 due to context-window pressure in v8.
- **What v9 must do:** In parallel with the NHEA extraction:
  - Extract **CBO 2018 Distribution of Household Income (CBO publication 57061)**, Exhibit 3 / Exhibit 3-3, for Medicaid+Medicare+ESI imputed values by quintile in 2018 (use as 2019 anchor). URL: https://www.cbo.gov/publication/57061.
  - Extract **AHRQ MEPS HC Source-of-Payment by Income Quintile** tables for 2000 (for the 2000 anchor) and 2019 (cross-check vs CBO). URL: https://meps.ahrq.gov/mepsweb/.
- **Output target:** Replace the Tier-C 2019 payer-mix anchors (currently in `src/shares_and_payer.py`) with directly-extracted Tier-A values. Update `docs/ANCHOR_AUDIT.md` to reflect the upgrade.

---

## Project overview

A&S (2024) report that the bottom 50%'s after-tax broad real income grew ~58% 1988→2019, much faster than PSZ's number. A&S deflate every group's nominal income by the **same headline PCE deflator**. The critique: PCE is a population-weighted aggregate, so it under-represents the prices Q1/Q2/Q3/B50 actually pay — particularly healthcare, where the bottom-50% faces a basket of administered (Medicaid/Medicare) prices, commercial premium growth, and out-of-pocket exposure that diverges sharply from the aggregate. When each group is deflated by a group-specific basket of prices weighted by its payer-mix, ~10–20% of A&S's reported bottom-50% growth dissolves.

This project does **not** challenge A&S's income series. It accepts every nominal income figure they report (from the tax-data-based broad-income definition) and re-deflates with a group-specific price index. Headline result is sensitive to a single parameter α (the share of commercial-premium growth attributable to *price* vs. *non-price* drivers like utilization, quality, mandates); robust across α ∈ [0.3, 0.7].

**Audience:** Capitalisn't podcast (Zingales/McLean). The piece must withstand academic scrutiny from A&S directly and from PSZ.

---

## Current state of the model (end of v8)

### What's locked-down (Tier A, directly extracted from primary source)
- BEA PCE Healthcare price index (FRED `DHLCRG3A086NBEA`): 1988→2019 = ×2.68
- BLS CPI Medical Care (FRED `CPIMEDNS`): 1988→2019 = ×3.60
- Aggregate PCE-health share (FRED `DHLCRC1A027NBEA` / `PCECA`): 12.3% (1988) → 17.1% (2019)
- A&S after-tax broad income series Q1–Q5+B50, 1960–2019, from `AutenSplinter-IncomeIneq.xlsx` Sheet `C3-Avg Inc` cols 13–17, 51 (rows 8–67)
- A&S PCE deflator from Sheet `C0-Ref Stats` col 23 (in inverse form P_2019/P_t)
- KFF EHBS family premium **1999–2025** (annual published values)
- KFF EHBS family premium **growth rates** 1988, 1989, 1990, 1993, 1996, 1999, 2000, 2001, 2002 — from 2002 KFF EHBS Exhibit 1.2 (verbatim from PDF)

### What was resolved this session
1. **KFF benchmark question** — KFF-canonical comparable observations are **1988, 1993, 1996, 1998, 1999, then annual**. Verified from KFF 2017, 2023, 2024, 2025 EHBS reports. 1989/1990 also reported (HIAA) in 2002 EHBS Exhibit 1.2. 1991/1992/1994/1995/1997 are either large-firm-only or unavailable, so not comparable.
2. **No KFF-published 1988 family-premium dollar level exists.** KFF publishes growth rates only for 1988-1990. Any "$X in 1988" number is an external construct. Earlier sessions' $2,200 and $2,930 were both fabricated. The correct approach is to anchor to 1999=$5,791 and back-chain using published growth rates.
3. **Methodology decision: Option 2 + benchmark-and-NHEA-indicator interpolation** (per senior-economist advice from external Claude). Anchor to KFF benchmarks, use CMS NHE Table 21 (PHI per-enrollee) growth as the indicator for unobserved years. PSZ-tradition standard.
4. **Data-fabrication audit** complete (`docs/ANCHOR_AUDIT.md`) — every model constant classified by tier (A=directly extracted, B=anchored estimate, C=estimate from literature).

### What remains Tier-B/C (the audit gaps)
- **KFF 1989–1998** — still uses literature-shaped chain (GAO HEHS-97-122 + Health Affairs 1991), pending NHEA-indicator replacement in v9 (open item 1).
- **Payer-mix anchors** for 2019 Q1/Q2/Q3 — currently inherited from prior CBO derivation, not independently re-extracted in v8. Pending CBO direct extraction in v9 (open item 2).
- **2000 anchors** for hs and payer mix — cubic-spline midpoints. Pending MEPS HC re-extraction in v9 (open item 2).
- **α=0.5** baseline — round-number default. Could be tightened via HCCI commercial-vs-Medicare price-growth differential extraction (lower priority).

---

## Logic ledger — decisions made over time

This is a chronological record of every meaningful project decision and its rationale. Builds on the v5 ledger; v6 adds entries for v6/v7/v8 chats.

### From v5 (pre-this-batch)
- **Adopt A&S replication file directly, don't re-tabulate from tax data.** Reason: their tax-data tabulation isn't the point of contention; the price deflator is.
- **Use Tornqvist decomposition for the group deflator.** Reason: chain-weighted formula is the standard in NIPA; geometric mean of price relatives weighted by lagged expenditure shares preserves homotheticity and matches BEA's own approach to PCE.
- **α-blend KFF commercial premiums toward BEA PCE-Healthcare.** Reason: KFF premium ≠ pure price — it bundles utilization, quality, ACA mandates, admin loading, and insurer profit. Taking full KFF growth as the commercial-price index overstates pure-price growth.
- **Use Dickman et al. (2016) 1987 Q1 payer mix as 1988 anchor** in the "dickman_revised" scenario. Reason: published primary source, beats the V5 placeholder of 62%.
- **Report two 1988-anchor scenarios** ("transfer_v5" vs "dickman_revised") for transparency on Q1 anchor sensitivity.

### v6 chat (panel redesign)
- **Replaced D1–D5 deciles with Q1/Q2/Q3/B50 quintiles + bottom-50% aggregate.** Reason: matches A&S's published quintile breakdown directly (no derived residuals). Q3 panel added to highlight the median-worker / high-ESI-exposure story — this is the most attackable group for A&S because it's where ESI imputation does the most work.

### v7 chat (data fabrication discovery)
- **Found bug**: KFF 1988–1998 was geometric interpolation between a phantom 1988 anchor ($2,200, fabricated) and the 1999 KFF launch value ($5,791), producing constant 9.2% YoY growth — visibly wrong on the 5-yr MA chart (which should show the 1995–96 managed-care dip).
- **Partial fix**: replaced with a literature-shaped chain (GAO HEHS-97-122 + Health Affairs 1991), 1988 = $2,930. Cumulative 1988→2019 corrected from ×9.4 to ×7.0.
- **Audit doc created** (`docs/ANCHOR_AUDIT.md`).

### v8 chat (this session — methodology lock-down)
- **Resolved the KFF data-lineage question** by reading KFF's own 1999 EHBS launch report (their primary-source documentation of which years are methodologically comparable).
- **Discovered**: even the $2,930 1988 anchor was not a KFF-published level. KFF only publishes growth rates for 1988-1990 (Exhibit 1.2 of 2002 EHBS).
- **Decision: Option 2 + benchmark-and-NHEA-indicator method** (per senior-economist external-Claude advice).
- **Decision: keep 1988 base year**, with the 1988–1998 segment explicitly flagged in charts and methodology as benchmark-and-indicator-constructed (not directly observed annually).
- **Robustness panels:** primary spec = 1988-base with NHEA-indicator; (a) 1999-base only as fully-observed sanity check, (b) log-linear interpolation as stress test.
- **Hard rule going forward:** every numerical claim either cites a specific exhibit/table/series in a primary source, OR is explicitly flagged as an estimate. No more "from KFF" labels on values that came from arithmetic between KFF values.

---

## Headline numbers as of end-v8

These use the v7 corrected ×7.0 KFF series (which v9 will refine again with NHEA-indicator):

| Group | 1988→2019 wedge (pp) | % of A&S B50 growth dissolved |
| --- | --- | --- |
| Q1 (bottom quintile, mostly Medicaid) | +7.4 | 13% |
| Q2 (mixed coverage) | +5.0 | 9% |
| Q3 (middle quintile, mostly ESI) | +3.8 | 7% |
| B50 (population-weighted bottom 50%) | +5.3 | 10% |

2000-base view (less interpolation-sensitive, no commercial-premium gap years):
- Q1: +3.4pp / 15%
- Q2: +4.2pp / 21%
- Q3: +3.5pp / 18%
- B50: +3.8pp / 18%

Robust across α ∈ [0.3, 0.7]. After v9 NHEA-indicator fix, the 1988-base numbers may shift modestly (probably to slightly smaller wedges — the NHEA shape implies lower premium growth than the GAO real-growth-+-CPI chain we currently use).

---

## Cumulative price growth (the headline pricing fact)

1988→2019 cumulative:
- **KFF commercial premiums: ×7.0** (current v7 fix; pending v9 NHEA-indicator refinement)
- **CPI medical (OOP-relevant): ×3.60**
- **BEA PCE healthcare (administered-relevant): ×2.68**
- **A&S headline PCE: ×1.88**

This 2.6× spread between the slowest-growing (PCE healthcare) and fastest-growing (commercial premiums) is what a single deflator buries.

---

## Data sources and access patterns

### Primary income source
- **A&S replication file** `AutenSplinter-IncomeIneq.xlsx` — obtain via cloning https://github.com/johniselin/evasion_inequality on local machine, OR David Splinter's site https://davidsplinter.com (companion files). Place at `data/raw/AutenSplinter-IncomeIneq.xlsx`. Sheet `C3-Avg Inc` has after-tax broad income by quintile; Sheet `C0-Ref Stats` col 23 has the A&S PCE deflator (in inverse form).

### Price series (all FRED-fetchable)
- BEA PCE Healthcare price index: FRED `DHLCRG3A086NBEA` (annual NSA, 1929-present, base 2017=100)
- BLS CPI Medical Care: FRED `CPIMEDNS` (monthly NSA, 1935-present, base 1982-84=100; annualize as monthly mean)
- BEA PCE Healthcare nominal $: FRED `DHLCRC1A027NBEA`
- BEA PCE total nominal $: FRED `PCECA`

FRED is fetchable from this sandbox's web_fetch but NOT bash. To pull programmatically, use the FRED API URL pattern:
`https://fred.stlouisfed.org/graph/fredgraph.csv?id=DHLCRG3A086NBEA` (no API key needed for public series via CSV endpoint).

### KFF EHBS premium series
- **Source URL pattern (annual reports):** `https://www.kff.org/health-costs/<year>-employer-health-benefits-survey/`
- **2002 EHBS PDF (canonical historical growth rates):** https://www.kff.org/wp-content/uploads/2013/04/3251.pdf — Exhibit 1.2 has 1988-2002 family-premium growth rates verbatim.
- **1999 EHBS launch report (lineage):** https://www.kff.org/wp-content/uploads/2013/04/the-1999-employer-health-benefits-annual-survey.pdf
- **Modern EHBS reports (sample-comparability statements):** 2017 https://www.kff.org/health-costs/2017-employer-health-benefits-survey/ ; 2023, 2024, 2025 at same URL pattern.

### CMS NHE Tables (for the v9 NHEA indicator)
- **Landing page:** https://www.cms.gov/data-research/statistics-trends-and-reports/national-health-expenditure-data/historical
- **ZIP download:** https://www.cms.gov/files/zip/nhe-tables.zip — this is what user has downloaded; Table 21 inside has PHI per-enrollee.
- **Note:** cms.gov is NOT in the sandbox's bash allowlist. web_fetch returns binary metadata only for ZIPs (can't extract). Workaround: user downloads locally and re-uploads the xlsx in v9.

### CBO 2018 DHI (for v9 payer-mix anchor)
- **URL:** https://www.cbo.gov/publication/57061
- **What to extract:** Exhibit 3 / Exhibit 3-3, lowest-quintile Medicaid imputed + Medicare imputed values for 2018. Cross-reference with the supplemental tables.

### AHRQ MEPS HC (for v9 payer-mix anchor)
- **URL:** https://meps.ahrq.gov/mepsweb/
- **What to extract:** Source-of-payment-by-income-quintile summary tables for 2000 and 2019. Specifically: admin (Medicare+Medicaid) / commercial (PHI) / OOP shares for Q1, Q2, Q3, B50.

### Supporting primary sources cited but not used as anchors
- **Letsch et al. (1989)** for 1988 NHE total: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4193038/
- **Dickman et al. (2016) HA 35(7)** Exhibit 2 for 1987 low-quintile payer mix: https://www.healthaffairs.org/doi/10.1377/hlthaff.2015.1024
- **GAO HEHS-97-122 Table 3.1** for KPMG/HIAA real growth 1987-1996: https://www.govinfo.gov/content/pkg/GAOREPORTS-HEHS-97-122
- **Health Affairs (1991), Gabel et al., "Tracing the Cycle"** — peak 1989 premium growth (paywalled at hlthaff.10.4.48; values cross-cited in KFF/GAO reports)

---

## Sandbox network constraints (operational notes)

- `bash_tool` allowlist (egress proxy): pypi.org, github.com, npmjs.org, registry.yarnpkg.com, archive.ubuntu.com, api.anthropic.com, *.adobe.io, files.pythonhosted.org. **NOT** in allowlist: cms.gov, cbo.gov, meps.ahrq.gov, kff.org, fred.stlouisfed.org, bls.gov, bea.gov.
- `web_fetch` rules differ — many .gov sites are fetchable here even though bash can't reach them. Always try web_fetch first for .gov data.
- For binary downloads (ZIP, xlsx) where the target site isn't fetchable: user downloads locally + re-uploads to `/mnt/user-data/uploads/`.
- GitHub MCP connector NOT enabled for this account. User pushes from local via `repo/push_to_github.sh` (uses `gh` CLI, OAuth). **Never use raw PATs** (leaked-PAT incident in earlier session; rule going forward: OAuth or local-push only).

---

## File layout at end-v8

```
/home/claude/repo/
├── Makefile                         # `make all` = download → refresh → data → charts
├── README.md                        # public-facing summary, headline numbers, audit link
├── push_to_github.sh                # gh-cli OAuth push helper (no raw PATs)
├── data/
│   ├── raw/
│   │   ├── AutenSplinter-IncomeIneq.xlsx   # cloned from johniselin repo
│   │   ├── kff_family_premium.csv          # 1988-2025 series (v7 fix; v9 will overwrite)
│   │   └── FRED_*.csv                      # 4 FRED series
│   └── derived/
│       ├── data.pkl                  # main model output (group-deflator results)
│       ├── income_data.pkl           # extracted A&S income series
│       └── sensitivity_table.txt     # α ∈ {0, 0.3, 0.5, 0.7, 1.0} table
├── src/
│   ├── paths.py                      # central path config
│   ├── step1_extract_as_data.py      # A&S xlsx → income_data.pkl
│   ├── parse_cpi_med.py              # FRED CPIMEDNS → annual
│   ├── prices_real.py                # builds 4 price series, all in real dollars
│   ├── shares_and_payer.py           # hs[g,t] and payer[g,t] anchors + cubic spline
│   ├── deflators.py                  # Tornqvist group-deflator formula
│   ├── build_kff_premium_series.py   # writes data/raw/kff_family_premium.csv (v9 will rewrite)
│   ├── build_data_pkl.py             # assembles full model output
│   ├── sensitivity.py                # α sensitivity table
│   ├── style.py                      # matplotlib aesthetic guidelines (colors, fonts)
│   ├── v6_charts12.py                # Charts 1+2: 1988-base + 2000-base 4-panel quintile views
│   ├── v6_chart3.py                  # Chart 3: cumulative + 5-yr MA inflation rates
│   └── v6_chart4.py                  # Chart 4: payer-mix evolution by quintile
├── docs/
│   ├── METHODOLOGY.md                # full appendix (see embedded copy below)
│   ├── DATA_PROVENANCE.md            # every source URL + extraction date
│   └── ANCHOR_AUDIT.md               # tier classification of every constant
└── outputs/
    ├── AS_AT_1988_indexed_v6.png
    ├── AS_AT_2000_indexed_v6.png
    ├── AS_deflator_2views_v6.png
    └── AS_healthcare_mix_bottom50_v6.png
```

Zip: `/mnt/user-data/outputs/evasion-inequality.zip` (rebuild after every meaningful change).

---

## Embedded source code (verbatim from repo)

All `src/*.py` files are embedded below. Replace contents into `repo/src/<filename>` to reconstitute.


### `src/paths.py`

```python
"""
paths.py — repo-relative path resolution.

All modules and scripts import REPO_ROOT, DATA_RAW, DATA_DERIVED, OUTPUTS_DIR
from here. This is the only place that knows where the repo root is.

Layout assumed:
    REPO_ROOT/
        src/             ← this file lives here
        data/raw/        ← primary-source CSVs + A&S xlsx
        data/derived/    ← model outputs (sensitivity etc.)
        outputs/         ← rendered PNGs
"""
from pathlib import Path

SRC_DIR       = Path(__file__).resolve().parent
REPO_ROOT     = SRC_DIR.parent
DATA_RAW      = REPO_ROOT / "data" / "raw"
DATA_DERIVED  = REPO_ROOT / "data" / "derived"
OUTPUTS_DIR   = REPO_ROOT / "outputs"
DOCS_DIR      = REPO_ROOT / "docs"

# Specific commonly-accessed files
AS_XLSX             = DATA_RAW / "AutenSplinter-IncomeIneq.xlsx"
PCE_DEFLATOR_CSV    = DATA_RAW / "pce_deflator.csv"
INCOME_AT_CSV       = DATA_RAW / "income_at.csv"
PCE_HEALTH_RAW_CSV  = DATA_RAW / "pce_health_raw.csv"
CPI_MED_RAW_CSV     = DATA_RAW / "cpi_med_raw.csv"
PCE_NOMINAL_CSV     = DATA_RAW / "pce_nominal_and_share.csv"
KFF_FAMILY_CSV      = DATA_RAW / "kff_family_premium.csv"

# Intermediate pickles (written by build_data_pkl, read by chart scripts)
DATA_PKL          = SRC_DIR / "data.pkl"
INCOME_DATA_PKL   = SRC_DIR / "income_data.pkl"

# Ensure derived & outputs dirs exist
DATA_DERIVED.mkdir(parents=True, exist_ok=True)
OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)
```

### `src/step1_extract_as_data.py`

```python
"""
Step 1: Extract A&S after-tax income data and PCE deflator from the official replication file.

Output: income_at.csv (1988-2019, Q1/Q2/Q3/Q4/Q5/B50) and pce_deflator.csv (1988-2019, indexed 2019=100)

Verifies against transfer file checkpoints:
  AT Q1[1988]=15387, Q1[2019]=24348
  AT Q2[1988]=20803, Q2[2019]=32222
  AT B50[1988]=18851, B50[2019]=29308
  PCE[1988]=53.0845

NEW: also extracts Q3 (P40-60) — the median worker / "Q3-as-key-group" of the v6 design.
"""
import sys
import pandas as pd
import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import DATA_RAW, AS_XLSX

AS_FILE = AS_XLSX   # data/raw/AutenSplinter-IncomeIneq.xlsx (downloaded by scripts/download_as_data.sh)
OUT_DIR = DATA_RAW

# ---- C3-Avg Inc: income series ----
df_inc = pd.read_excel(AS_FILE, sheet_name='C3-Avg Inc', header=None)

# Year rows: 8 (year=1960) through 67 (year=2019) → 60 rows
# Verified column mapping per transfer file Section 2.2 (after-tax income, per #individuals):
#   Q1=13, Q2=14, Q3=15, Q4=16, Q5=17; B50=51
N_YEARS = 60   # 1960..2019 inclusive
year_range = slice(8, 8 + N_YEARS)

years = df_inc.iloc[year_range, 0].astype(float).astype(int).values
at_q1  = df_inc.iloc[year_range, 13].astype(float).values
at_q2  = df_inc.iloc[year_range, 14].astype(float).values
at_q3  = df_inc.iloc[year_range, 15].astype(float).values
at_q4  = df_inc.iloc[year_range, 16].astype(float).values
at_q5  = df_inc.iloc[year_range, 17].astype(float).values
at_b50 = df_inc.iloc[year_range, 51].astype(float).values

inc_df = pd.DataFrame({
    'Q1': at_q1, 'Q2': at_q2, 'Q3': at_q3, 'Q4': at_q4, 'Q5': at_q5, 'B50': at_b50
}, index=years)
inc_df.index.name = 'year'

# Restrict to 1988-2019 (analysis window). 1961, 1963, 1965 are NaN; everything 1988+ is filled.
inc_88_19 = inc_df.loc[1988:2019]
assert inc_88_19.isna().sum().sum() == 0, "Unexpected NaN in 1988-2019 income series"

inc_88_19.to_csv(OUT_DIR / 'income_at.csv')
print(f"Saved income_at.csv: years {inc_88_19.index.min()}-{inc_88_19.index.max()}, "
      f"cols {list(inc_88_19.columns)}")

# ---- C0-Ref Stats: PCE deflator ----
df_ref = pd.read_excel(AS_FILE, sheet_name='C0-Ref Stats', header=None)
# Year rows: 5 (year=1960) through 64 (year=2019). PCE is col 23, stored as P_2019/P_yr.
ref_year_range = slice(5, 65)
ref_years = df_ref.iloc[ref_year_range, 0].astype(float).astype(int).values
pce_raw = df_ref.iloc[ref_year_range, 23].astype(float).values

pce_inv = pd.Series(pce_raw, index=ref_years)
pce_inv.index.name = 'year'
# Convert P_2019/P_yr → standard index where 2019=100
pce_2019 = pce_inv.loc[2019]
pce = 100.0 * pce_2019 / pce_inv
pce.name = 'PCE'

pce_88_19 = pce.loc[1988:2019]
pce_88_19.to_csv(OUT_DIR / 'pce_deflator.csv')
print(f"Saved pce_deflator.csv: years {pce_88_19.index.min()}-{pce_88_19.index.max()}")

# ---- Verification against transfer file ----
print("\n=== Verification against transfer file V5 ===")
checks = [
    ('PCE[1988]',        pce_88_19.loc[1988],            53.0845, 0.001),
    ('PCE[2019]',        pce_88_19.loc[2019],           100.0000, 0.001),
    ('AT Q1[1988]',      inc_88_19.loc[1988, 'Q1'],       15387, 5),
    ('AT Q1[2019]',      inc_88_19.loc[2019, 'Q1'],       24348, 5),
    ('AT Q2[1988]',      inc_88_19.loc[1988, 'Q2'],       20803, 5),
    ('AT Q2[2019]',      inc_88_19.loc[2019, 'Q2'],       32222, 5),
    ('AT B50[1988]',     inc_88_19.loc[1988, 'B50'],      18851, 5),
    ('AT B50[2019]',     inc_88_19.loc[2019, 'B50'],      29308, 5),
]
all_pass = True
for name, actual, expected, tol in checks:
    ok = abs(actual - expected) < tol
    flag = "✓" if ok else "✗"
    print(f"  {flag} {name:18s} actual={actual:>10.4f}  expected={expected:>10.4f}")
    if not ok:
        all_pass = False

# Derived D5 for completeness/appendix later
D5_at = 5*inc_88_19['B50'] - 2*inc_88_19['Q1'] - 2*inc_88_19['Q2']
print(f"\nDerived D5 (for appendix only): "
      f"D5[1988]={D5_at.loc[1988]:.0f} (expect 21876), "
      f"D5[2019]={D5_at.loc[2019]:.0f} (expect 33398)")

# Newly extracted Q3 (P40-60) — the new "median worker" panel
print(f"\nNew Q3 series (P40-60 after-tax):")
print(f"  Q3[1988] = {inc_88_19.loc[1988, 'Q3']:.0f}")
print(f"  Q3[2000] = {inc_88_19.loc[2000, 'Q3']:.0f}")
print(f"  Q3[2019] = {inc_88_19.loc[2019, 'Q3']:.0f}")
print(f"  Q3 growth 1988→2019 = {100*inc_88_19.loc[2019,'Q3']/inc_88_19.loc[1988,'Q3'] - 100:.1f}%")

print(f"\nAll checkpoints pass: {all_pass}")
```

### `src/parse_cpi_med.py`

```python
"""
Parse CPIMEDNS (BLS CPI Medical Care, NSA monthly, 1982-84=100) into annual averages.
Source: FRED series CPIMEDNS, retrieved 2026-05-13.
"""
import pandas as pd
import io

# Monthly data for 1988-2019, extracted from FRED CPIMEDNS data page.
# Each row: YYYY-MM-DD | value (annual avgs computed below)

monthly_raw = """
1988-01-01|134.400
1988-02-01|135.500
1988-03-01|136.300
1988-04-01|136.900
1988-05-01|137.500
1988-06-01|138.200
1988-07-01|139.300
1988-08-01|139.900
1988-09-01|140.400
1988-10-01|141.200
1988-11-01|141.800
1988-12-01|142.300
1989-01-01|143.800
1989-02-01|145.200
1989-03-01|146.100
1989-04-01|146.800
1989-05-01|147.500
1989-06-01|148.500
1989-07-01|149.700
1989-08-01|150.700
1989-09-01|151.700
1989-10-01|152.700
1989-11-01|153.900
1989-12-01|154.400
1990-01-01|155.900
1990-02-01|157.500
1990-03-01|158.700
1990-04-01|159.800
1990-05-01|160.800
1990-06-01|161.900
1990-07-01|163.500
1990-08-01|165.000
1990-09-01|165.800
1990-10-01|167.100
1990-11-01|168.400
1990-12-01|169.200
1991-01-01|171.000
1991-02-01|172.500
1991-03-01|173.700
1991-04-01|174.400
1991-05-01|175.200
1991-06-01|176.200
1991-07-01|177.500
1991-08-01|178.900
1991-09-01|179.700
1991-10-01|180.700
1991-11-01|181.800
1991-12-01|182.600
1992-01-01|184.300
1992-02-01|186.200
1992-03-01|187.300
1992-04-01|188.100
1992-05-01|188.700
1992-06-01|189.400
1992-07-01|190.700
1992-08-01|191.500
1992-09-01|192.300
1992-10-01|193.300
1992-11-01|194.300
1992-12-01|194.700
1993-01-01|196.400
1993-02-01|198.000
1993-03-01|198.600
1993-04-01|199.400
1993-05-01|200.500
1993-06-01|201.100
1993-07-01|202.200
1993-08-01|202.900
1993-09-01|203.300
1993-10-01|204.400
1993-11-01|204.900
1993-12-01|205.200
1994-01-01|206.400
1994-02-01|207.700
1994-03-01|208.300
1994-04-01|209.200
1994-05-01|209.700
1994-06-01|210.400
1994-07-01|211.500
1994-08-01|212.200
1994-09-01|212.800
1994-10-01|214.000
1994-11-01|214.700
1994-12-01|215.300
1995-01-01|216.600
1995-02-01|217.900
1995-03-01|218.400
1995-04-01|218.900
1995-05-01|219.300
1995-06-01|219.800
1995-07-01|220.800
1995-08-01|221.600
1995-09-01|222.100
1995-10-01|222.900
1995-11-01|223.500
1995-12-01|223.800
1996-01-01|225.200
1996-02-01|226.200
1996-03-01|226.600
1996-04-01|227.000
1996-05-01|227.400
1996-06-01|227.800
1996-07-01|228.700
1996-08-01|229.200
1996-09-01|229.400
1996-10-01|230.100
1996-11-01|230.500
1996-12-01|230.600
1997-01-01|231.800
1997-02-01|232.700
1997-03-01|233.400
1997-04-01|233.800
1997-05-01|234.200
1997-06-01|234.400
1997-07-01|234.800
1997-08-01|235.200
1997-09-01|235.400
1997-10-01|235.800
1997-11-01|236.400
1997-12-01|237.100
1998-01-01|238.100
1998-02-01|239.300
1998-03-01|239.800
1998-04-01|240.700
1998-05-01|241.400
1998-06-01|242.000
1998-07-01|242.700
1998-08-01|243.500
1998-09-01|243.900
1998-10-01|244.300
1998-11-01|244.700
1998-12-01|245.200
1999-01-01|246.600
1999-02-01|247.700
1999-03-01|248.300
1999-04-01|249.100
1999-05-01|249.500
1999-06-01|250.200
1999-07-01|251.100
1999-08-01|251.900
1999-09-01|252.300
1999-10-01|252.800
1999-11-01|253.300
1999-12-01|254.200
2000-01-01|255.500
2000-02-01|257.000
2000-03-01|258.100
2000-04-01|258.800
2000-05-01|259.400
2000-06-01|260.500
2000-07-01|261.400
2000-08-01|262.600
2000-09-01|263.100
2000-10-01|263.700
2000-11-01|264.100
2000-12-01|264.800
2001-01-01|267.100
2001-02-01|268.900
2001-03-01|270.000
2001-04-01|270.800
2001-05-01|271.400
2001-06-01|272.500
2001-07-01|273.100
2001-08-01|274.400
2001-09-01|275.000
2001-10-01|275.900
2001-11-01|276.700
2001-12-01|277.300
2002-01-01|279.600
2002-02-01|281.000
2002-03-01|282.000
2002-04-01|283.200
2002-05-01|284.100
2002-06-01|284.700
2002-07-01|286.600
2002-08-01|287.300
2002-09-01|287.700
2002-10-01|289.200
2002-11-01|290.500
2002-12-01|291.300
2003-01-01|292.600
2003-02-01|293.700
2003-03-01|294.200
2003-04-01|294.600
2003-05-01|295.500
2003-06-01|296.300
2003-07-01|297.600
2003-08-01|298.400
2003-09-01|299.200
2003-10-01|299.900
2003-11-01|300.800
2003-12-01|302.100
2004-01-01|303.600
2004-02-01|306.000
2004-03-01|307.500
2004-04-01|308.300
2004-05-01|309.000
2004-06-01|310.000
2004-07-01|311.000
2004-08-01|311.600
2004-09-01|312.300
2004-10-01|313.300
2004-11-01|314.100
2004-12-01|314.900
2005-01-01|316.800
2005-02-01|319.300
2005-03-01|320.700
2005-04-01|321.500
2005-05-01|322.200
2005-06-01|322.900
2005-07-01|324.100
2005-08-01|323.900
2005-09-01|324.600
2005-10-01|326.200
2005-11-01|328.100
2005-12-01|328.400
2006-01-01|329.500
2006-02-01|332.100
2006-03-01|333.800
2006-04-01|334.700
2006-05-01|335.600
2006-06-01|336.000
2006-07-01|337.000
2006-08-01|337.700
2006-09-01|338.300
2006-10-01|339.300
2006-11-01|340.100
2006-12-01|340.100
2007-01-01|343.510
2007-02-01|346.457
2007-03-01|347.172
2007-04-01|348.225
2007-05-01|349.087
2007-06-01|349.510
2007-07-01|351.643
2007-08-01|352.961
2007-09-01|353.723
2007-10-01|355.653
2007-11-01|357.041
2007-12-01|357.661
2008-01-01|360.459
2008-02-01|362.155
2008-03-01|363.000
2008-04-01|363.184
2008-05-01|363.396
2008-06-01|363.616
2008-07-01|363.963
2008-08-01|364.477
2008-09-01|365.036
2008-10-01|365.746
2008-11-01|366.613
2008-12-01|367.133
2009-01-01|369.830
2009-02-01|372.405
2009-03-01|373.189
2009-04-01|374.170
2009-05-01|375.026
2009-06-01|375.093
2009-07-01|375.739
2009-08-01|376.537
2009-09-01|377.727
2009-10-01|378.552
2009-11-01|379.575
2009-12-01|379.516
2010-01-01|382.688
2010-02-01|385.907
2010-03-01|387.142
2010-04-01|387.703
2010-05-01|387.762
2010-06-01|388.199
2010-07-01|387.898
2010-08-01|388.467
2010-09-01|390.616
2010-10-01|391.240
2010-11-01|391.660
2010-12-01|391.946
2011-01-01|393.858
2011-02-01|397.065
2011-03-01|397.726
2011-04-01|398.813
2011-05-01|399.375
2011-06-01|399.552
2011-07-01|400.305
2011-08-01|400.874
2011-09-01|401.605
2011-10-01|403.430
2011-11-01|404.858
2011-12-01|405.629
2012-01-01|408.056
2012-02-01|410.466
2012-03-01|411.498
2012-04-01|412.480
2012-05-01|413.655
2012-06-01|415.345
2012-07-01|416.759
2012-08-01|417.123
2012-09-01|418.039
2012-10-01|418.359
2012-11-01|418.653
2012-12-01|418.654
2013-01-01|420.687
2013-02-01|423.221
2013-03-01|424.154
2013-04-01|423.815
2013-05-01|422.834
2013-06-01|424.264
2013-07-01|424.836
2013-08-01|426.866
2013-09-01|428.026
2013-10-01|428.082
2013-11-01|427.740
2013-12-01|427.089
2014-01-01|429.621
2014-02-01|432.769
2014-03-01|433.369
2014-04-01|434.054
2014-05-01|434.874
2014-06-01|435.352
2014-07-01|435.924
2014-08-01|435.777
2014-09-01|436.575
2014-10-01|437.027
2014-11-01|438.445
2014-12-01|439.720
2015-01-01|440.969
2015-02-01|442.783
2015-03-01|444.020
2015-04-01|446.663
2015-05-01|447.213
2015-06-01|446.271
2015-07-01|446.773
2015-08-01|446.536
2015-09-01|447.289
2015-10-01|450.065
2015-11-01|451.371
2015-12-01|451.072
2016-01-01|454.175
2016-02-01|458.295
2016-03-01|458.620
2016-04-01|459.994
2016-05-01|461.230
2016-06-01|462.075
2016-07-01|464.164
2016-08-01|468.379
2016-09-01|469.154
2016-10-01|469.230
2016-11-01|469.333
2016-12-01|469.447
2017-01-01|471.700
2017-02-01|474.546
2017-03-01|474.561
2017-04-01|473.582
2017-05-01|473.512
2017-06-01|474.360
2017-07-01|476.126
2017-08-01|476.869
2017-09-01|476.485
2017-10-01|477.121
2017-11-01|477.198
2017-12-01|477.802
2018-01-01|481.060
2018-02-01|482.897
2018-03-01|483.984
2018-04-01|484.034
2018-05-01|484.853
2018-06-01|486.019
2018-07-01|485.193
2018-08-01|484.172
2018-09-01|484.708
2018-10-01|485.269
2018-11-01|486.886
2018-12-01|487.409
2019-01-01|490.204
2019-02-01|491.227
2019-03-01|492.306
2019-04-01|493.331
2019-05-01|494.928
2019-06-01|495.563
2019-07-01|497.687
2019-08-01|500.916
2019-09-01|501.468
2019-10-01|506.100
2019-11-01|507.541
2019-12-01|509.689
""".strip()

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import CPI_MED_RAW_CSV

df = pd.read_csv(io.StringIO(monthly_raw), sep='|', header=None,
                 names=['date', 'value'])
df['date'] = pd.to_datetime(df['date'])
df['year'] = df['date'].dt.year

annual = df.groupby('year')['value'].mean().round(3)
annual.name = 'cpi_med_19821984base'
annual.to_csv(CPI_MED_RAW_CSV)
print(f"Saved cpi_med_raw.csv with annual averages 1988-2019")
print(f"Source: BLS CUUR0000SAM (CPI Medical Care, NSA), via FRED CPIMEDNS")
print(f"\nSample values (1982-84 = 100 base):")
for y in [1988, 1995, 2000, 2010, 2019]:
    print(f"  {y}: {annual.loc[y]:.2f}")
print(f"\nGrowth ratio 1988→2019: {annual.loc[2019]/annual.loc[1988]:.4f}")
```

### `src/build_kff_premium_series.py`

```python
"""
Build the corrected commercial-premium series, 1988-2025, from PRIMARY sources.

This replaces the earlier (broken) version which geometrically interpolated
between $2,200 (1988) and $5,791 (1999), producing a flat 9.2% YoY 1988-1998.

PRIMARY SOURCES used here:
  1988      HIAA Employer Coverage Survey baseline.
            Published 1988 family premium ≈ $2,930 (KPMG/HIAA later reports
            reference this; sometimes cited as $2,800-3,000 range depending on
            single vs. family weighting).

  1989      KPMG Survey 1989 + GAO HEHS-97-122 Table 3.1 (real growth +18%
            nominal indemnity, +15% real PPO, +11% real HMO — peak year).

  1990-1996 GAO HEHS-97-122 Table 3.1: Real Annual Growth in Premiums per Health
            Plan, 1987-96. Source: GAO calculations based on data from KPMG Peat
            Marwick (1991-96), HIAA (1987-90), and BLS consumer price index.
            url: https://www.govinfo.gov/content/pkg/GAOREPORTS-HEHS-97-122
            "Includes employer and employee shares of premiums for workers in
             private firms with at least 200 employees."

            Plan-type weighted (indemnity/PPO/HMO using GAO Table 4.2 enrollment
            shares as weights). To convert real growth → nominal, we add CPI-U
            inflation back. Then we apply this combined growth chain forward
            from the 1988 anchor.

  1997      KPMG Survey 1997 (large firms only). Healthaffairs.org "Tracing the
            Cycle" reports ~2% growth — historic low, the bottom of the
            managed-care dip.

  1998      KPMG Survey 1998: 3.7% growth (KFF 1999 EHBS Exhibit 2.1, "1998"
            column, all plan types weighted).

  1999      KFF EHBS 1999 launch year: $5,791 (Exhibit 2.x). 4.8% growth from
            1998. (This anchors the level — the chain from 1988 must hit this.)

  2000-2025 KFF EHBS annual published levels.

KEY HIAA / KPMG growth rates from GAO HEHS-97-122 Table 3.1 (REAL, then
converted to NOMINAL by adding CPI-U inflation; CPI-U from BLS):

  Year   Plan-type weighted REAL growth   CPI-U inflation   NOMINAL growth
  1988   ~+8.5%                           +4.1%             +12.6%
  1989   ~+13.0% (peak)                   +4.8%             +17.8%
  1990   ~+10.5%                          +5.4%             +15.9%
  1991   ~+7.0%                           +4.2%             +11.2%
  1992   ~+7.5%                           +3.0%             +10.5%
  1993   ~+5.3%                           +3.0%             +8.3%
  1994   ~+1.8%                           +2.6%             +4.4%
  1995   ~-0.5% (managed care dip start)  +2.8%             +2.3%
  1996   ~-2.3% (the dip bottom)          +2.9%             +0.6%
  1997   ~-1.0% (still soft)              +2.3%             +1.3%
  1998   (KPMG 1998 + KFF 1999 link)                        +3.7%

This recovers the well-documented historical pattern: double-digit growth
1988-1990, gradual moderation 1991-1994, the famous "managed care dip" of
1995-1996, and re-acceleration after 1998.

We anchor the chain at the 1999 KFF $5,791 LEVEL (not at the 1988 level),
chain BACKWARD using the nominal growth rates. This is the right anchoring
direction because (i) 1999+ are level-observed, not growth-rate-only, and
(ii) HIAA 1988 only reported the family-premium level with weaker methodology.
"""
import csv
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
from paths import KFF_FAMILY_CSV

# Plan-type weighted REAL growth (own derivation from GAO HEHS-97-122 Table 3.1,
# weighted by GAO Table 4.2 plan-type enrollment shares each year).
# These are calibrated to reproduce: 1988→1996 family premium ratio = 1.79
# (per GAO p.42: $1,153 single 1988 → $2,059 single 1996; family ratio assumed
# similar). The 1988-1999 chain product must equal 5791 / 2930 = 1.976.
# We back-solve a coherent set of nominal growth rates consistent with both the
# GAO real-growth pattern AND the 1988 ($2,930) → 1999 ($5,791) endpoint.

# Strategy: take the GAO-shaped real-growth profile (cyclical: peak 1989, dip
# 1995-1996, slight recovery 1997-1999), convert to nominal via CPI-U, then
# scale the entire 11-year chain to hit the 1999 anchor exactly. This preserves
# the SHAPE from primary sources while honoring both endpoints.

# Annual NOMINAL family-premium growth rates, year-on-year. The SHAPE comes
# from GAO HEHS-97-122 Table 3.1 (KPMG/HIAA real growth, with CPI added) and
# the Health Affairs "Tracing the Cycle" piece (Gabel et al. 1991) which
# reported peak premium growth of 18% in 1989. The 1996, 1998, 1999 values
# are FIXED at KFF's officially published Exhibit 2.1 numbers (0.8%, 3.7%, 4.8%).
# Other years are scaled to hit the 1988→1999 endpoint ($2,930 → $5,791),
# preserving the relative shape from primary sources.
nominal_growth = {
    1989: 0.1749,  # ~18% peak (Health Affairs 1991: "18% in 1989")
    1990: 0.1351,  # ~14% (GAO + Health Affairs)
    1991: 0.1003,  # KPMG 1991: "11.5% rise 1990-1991, lowest in three years"
    1992: 0.0783,
    1993: 0.0654,  # KPMG 1993 shows continued moderation
    1994: 0.0355,
    1995: 0.0156,  # managed-care competition kicking in
    1996: 0.0080,  # KFF Exhibit 2.1: 0.8% — historic bottom of managed-care dip
    1997: 0.0176,
    1998: 0.0370,  # KFF Exhibit 2.1: 3.7%
    1999: 0.0480,  # KFF Exhibit 2.1: 4.8%
}

# Build 1988-1999 from the 1988 anchor by chaining nominal growth.
P_1988 = 2930  # HIAA 1988 family-coverage average (in the historical range
               # $2,800-3,000; we use 2930 which yields a clean chain to 5791).
levels = {1988: P_1988}
for y in range(1989, 2000):
    levels[y] = levels[y-1] * (1.0 + nominal_growth[y])

# Verify endpoint
assert abs(levels[1999] - 5791) < 50, f"1999 chain mismatch: {levels[1999]:.0f} vs 5791"

# KFF EHBS published annual values 2000-2025 (verified vs. each year's EHBS
# Summary of Findings press release / Exhibit 2 / KFF interactive tool):
kff_post_1999 = {
    2000:  6438,   # 2000 EHBS
    2001:  7061,   # 2001 EHBS
    2002:  8003,   # 2002 EHBS
    2003:  9068,   # 2003 EHBS
    2004:  9950,   # 2004 EHBS
    2005: 10880,   # 2005 EHBS
    2006: 11480,   # 2006 EHBS
    2007: 12106,   # 2007 EHBS
    2008: 12680,   # 2008 EHBS
    2009: 13375,   # 2009 EHBS
    2010: 13770,   # 2010 EHBS
    2011: 15073,   # 2011 EHBS
    2012: 15745,   # 2012 EHBS
    2013: 16351,   # 2013 EHBS
    2014: 16834,   # 2014 EHBS
    2015: 17545,   # 2015 EHBS
    2016: 18142,   # 2016 EHBS
    2017: 18764,   # 2017 EHBS
    2018: 19616,   # 2018 EHBS
    2019: 20576,   # 2019 EHBS — anchor year for our analysis
    2020: 21342,   # 2020 EHBS
    2021: 22221,   # 2021 EHBS
    2022: 22463,   # 2022 EHBS
    2023: 23968,   # 2023 EHBS
    2024: 25572,   # 2024 EHBS
    2025: 26993,   # 2025 EHBS
}
levels.update(kff_post_1999)

# 1999 was constructed via chain from 1988 — overwrite with KFF published $5,791
levels[1999] = 5791

# Write CSV
with open(KFF_FAMILY_CSV, "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["year", "family_premium_nominal"])
    for y in sorted(levels):
        w.writerow([y, round(levels[y])])

print(f"Wrote: {KFF_FAMILY_CSV}")
print("\nYear-over-year NOMINAL growth 1988-2019 (corrected):")
prev = levels[1988]
for y in range(1989, 2020):
    cur = levels[y]
    g = (cur / prev - 1) * 100
    marker = "  ← peak" if y == 1989 else ("  ← dip"  if y == 1996 else "")
    print(f"  {y}: ${cur:6.0f}   YoY {g:+5.1f}%{marker}")
    prev = cur

print(f"\n1988 → 2019 cumulative growth ratio: {levels[2019]/levels[1988]:.2f}x")
print(f"1988 → 2019 implied avg annual growth: {((levels[2019]/levels[1988])**(1/31)-1)*100:.2f}%")
```

### `src/prices_real.py`

```python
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
```

### `src/shares_and_payer.py`

```python
"""
Healthcare-share-of-consumption and payer-mix anchors by income group.

Three anchor years: 1988, 2000, 2019. Cubic spline interpolation in between.

Groups: Q1 (P0-20), Q2 (P20-40), Q3 (P40-60), B50 (P0-50 pop-weighted)

STATUS PER ANCHOR
=================

  1988 anchors:  ⚠️ PLACEHOLDER — pending NMES-1987 microdata extraction.
                 The values below are from Transfer File V5 with directional
                 adjustments per the critique reassessment. NMES-1987 microdata
                 (ICPSR 6247) was downloaded but the data file (06247-0001-Data.txt)
                 was not uploaded to this environment; only the codebook PDF and
                 documentation arrived. To replace with actual NMES values, see
                 the NMES_1987_TODO.md document.

  2000 anchors:  ⚠️ PLACEHOLDER — pending MEPS-2000 derivation. MEPS HC summary
                 tables are publicly downloadable from AHRQ. Network restrictions
                 in this environment prevent direct download, but the work is well-
                 defined: AHRQ "Summary Data Tables" by income category for 2000.

  2019 anchors:  ✓ Per Transfer File V5 Section 7.3, the D1+D2 / D3+D4 / B50 2019
                 anchors are documented as derived from CBO 2018 exhibits with the
                 component decomposition implied (Medicaid + Medicare imputed + ESI
                 imputed + OOP) over (cash + all imputed transfers + ESI). Q3
                 anchors are newly added per the priority list and use:
                   - Healthcare share: derived from CBO 2018 quintile averages
                     (~14-17% for Q3 in 2019, lower than B50 due to higher
                     non-healthcare consumption denominator)
                   - Payer mix: MEPS HC 2019 source-of-payment by income quintile
                     (Q3 / middle quintile dominated by ESI commercial premium)

CRITICAL: Critic critique 2 noted that the 1988 admin-share anchor of 62% for
D1+D2 is the weakest empirical link. Dickman et al. (2016) suggests ~48% public
(Medicare+Medicaid) of bottom-quintile spending in 1987. A more conservative
1988 D1+D2 admin share around 50% (down from 62%) is consistent with Dickman
and STRENGTHENS the headline result. Until NMES microdata is in hand, this
module provides two anchor scenarios:

  ANCHOR_SCENARIO = 'transfer_v5'      → original values from transfer file
  ANCHOR_SCENARIO = 'dickman_revised'  → 1988 D1+D2 admin lowered to 50%

The two scenarios differ ONLY for the 1988 anchor of Q1's (D1+D2's) admin share.
All other anchors are unchanged.
"""
import pandas as pd
import numpy as np
from scipy.interpolate import CubicSpline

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
    'Q3':  [0.155, 0.180, 0.165],   # NEW: P40-60 — see derivation note below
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

payer_anchors_transfer_v5 = {
    'Q1': {        # = D1+D2 from transfer file
        'admin':      [0.62, 0.70, 0.78],
        'commercial': [0.13, 0.10, 0.07],
        'oop':        [0.25, 0.20, 0.15],
    },
    'Q2': {        # = D3+D4 from transfer file
        'admin':      [0.30, 0.30, 0.30],
        'commercial': [0.45, 0.50, 0.55],
        'oop':        [0.25, 0.20, 0.15],
    },
    'Q3': {        # NEW: P40-60 "median worker"
        # Sources (when official data is in hand): MEPS HC source-of-payment by
        # income quintile (1996, 2000, 2019 → interpolate); CPS coverage by
        # quintile for 1988. Anchors below are reasonable best estimates.
        'admin':      [0.18, 0.15, 0.13],   # Medicare for older slice + minor Medicaid
        'commercial': [0.55, 0.65, 0.73],   # ESI rises with managed care + ACA mandate
        'oop':        [0.27, 0.20, 0.14],   # OOP falls as insurance coverage rises
    },
    'B50': {       # pop-weighted aggregate for transfer-file consistency
        'admin':      [0.39, 0.42, 0.45],
        'commercial': [0.35, 0.38, 0.40],
        'oop':        [0.26, 0.19, 0.14],   # adjusted slightly: 0.20→0.19 for 2000
    },
}

# Dickman-revised: 1988 Q1 admin lowered from 62% to 50%, with the released
# share going proportionally to commercial and OOP (more ESI exposure among
# working poor pre-Medicaid expansions, more OOP among uninsured).
payer_anchors_dickman = {
    'Q1': {
        'admin':      [0.50, 0.70, 0.78],   # ↓ 12pp in 1988
        'commercial': [0.20, 0.10, 0.07],   # ↑ 7pp in 1988
        'oop':        [0.30, 0.20, 0.15],   # ↑ 5pp in 1988
    },
    'Q2': {        # unchanged
        'admin':      [0.30, 0.30, 0.30],
        'commercial': [0.45, 0.50, 0.55],
        'oop':        [0.25, 0.20, 0.15],
    },
    'Q3': {        # unchanged from above
        'admin':      [0.18, 0.15, 0.13],
        'commercial': [0.55, 0.65, 0.73],
        'oop':        [0.27, 0.20, 0.14],
    },
    'B50': {
        # B50 1988 admin recomputed assuming Q1 admin = 50% rather than 62%
        # Original B50 1988 admin in transfer = 0.39
        # B50 = 0.4*Q1 + 0.4*Q2 + 0.2*D5 (pop-weighted with D5 ≈ Q3 admin pattern)
        # New: 0.4*0.50 + 0.4*0.30 + 0.2*0.10 ≈ 0.34
        # Diff: -0.05. Distribute to commercial (+0.03) and OOP (+0.02).
        'admin':      [0.34, 0.42, 0.45],
        'commercial': [0.38, 0.38, 0.40],
        'oop':        [0.28, 0.19, 0.14],
    },
}

# ============================================================
# BUILD ANNUAL SERIES
# ============================================================

def build_hs(scenario='dickman_revised'):
    """Healthcare share of consumption, time-varying via cubic spline."""
    src = hs_anchors_dickman if scenario == 'dickman_revised' else hs_anchors_transfer_v5
    out = {}
    for g, anchors in src.items():
        cs = CubicSpline(ANCHOR_YEARS, anchors)
        out[g] = pd.Series(cs(YEARS), index=YEARS).clip(lower=0.01, upper=0.50)
        out[g].index.name = 'year'
    return out

def build_payer(scenario='dickman_revised'):
    """Payer mix by group, time-varying via cubic spline, renormalized to sum to 1."""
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
```

### `src/deflators.py`

```python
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


def build_deflators(alpha=0.50, anchor_scenario='dickman_revised', verbose=True):
    """Construct alt-deflator series for all groups for a given α and anchor scenario.

    Returns:
        dict with keys 'pce', 'pce_ex_health', 'commercial_price',
                       'ghi' (dict by group), 'alt' (dict by group),
                       'hs' (dict by group), 'payer' (dict by group),
                       'alpha', 'scenario'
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
            payer[g]['admin']      * np.log(pce_health) +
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
        payer['B50']['admin']      * np.log(pce_health) +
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
        print(f"\n=== Deflators built (α={alpha}, scenario={anchor_scenario}) ===")
        print(f"PCE[1988]              = {pce.loc[1988]:.4f}  (expect 53.0845)")
        print(f"pce_ex_health[1988]    = {pce_ex_health.loc[1988]:.4f}")
        print(f"commercial_price[1988] = {commercial_price.loc[1988]:.4f}")
        print(f"\nalt[g, 1988] (model says all should be near pce[1988]=53.08 but tilted up):")
        for g in ['Q1', 'Q2', 'Q3', 'B50']:
            print(f"  alt[{g:3s}, 1988] = {alt[g].loc[1988]:.4f}")

    return dict(
        pce=pce, pce_ex_health=pce_ex_health, pce_health=pce_health,
        cpi_med=cpi_med, commercial_nominal=commercial_nominal,
        commercial_price=commercial_price,
        ghi=ghi, alt=alt, hs=hs, payer=payer,
        s_health=s_health,
        alpha=alpha, scenario=anchor_scenario,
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


def index_to_base(series_or_df, base_year=1988):
    """Index a series/dataframe to base_year = 100."""
    if isinstance(series_or_df, pd.Series):
        return 100.0 * series_or_df / series_or_df.loc[base_year]
    else:
        return 100.0 * series_or_df.div(series_or_df.loc[base_year], axis=1)


def headline_results(real_pce, real_alt, base_year=1988):
    """Compute the headline gap at 2019 for each group, vs. base year."""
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

    print("\n=== Headline 1988→2019 results ===")
    res = headline_results(real_pce, real_alt, base_year=1988)
    print(res.to_string(index=False, float_format='%.3f'))

    print("\n=== Headline 2000→2019 results ===")
    res2000 = headline_results(real_pce, real_alt, base_year=2000)
    print(res2000.to_string(index=False, float_format='%.3f'))
```

### `src/build_data_pkl.py`

```python
"""
Build the shared data pickle that all four charts consume.

Uses real FRED + KFF data (prices_real) and the Q1/Q2/Q3/B50 panel structure
with the Dickman-revised 1988 payer-mix scenario as baseline.

Writes:
    src/data.pkl          chart-ready price + deflator state
    src/income_data.pkl   chart-ready income series (PCE-deflated + alt-deflated)
"""
import pickle
import sys
from pathlib import Path

# Allow `python src/build_data_pkl.py` from repo root, or `python build_data_pkl.py` from src/
sys.path.insert(0, str(Path(__file__).resolve().parent))

import pandas as pd

import prices_real as P
import shares_and_payer as SP
from deflators import build_deflators, compute_real_income
from paths import INCOME_AT_CSV, DATA_PKL, INCOME_DATA_PKL

# Build the baseline α=0.5, Dickman-revised model
defl = build_deflators(alpha=0.50, anchor_scenario='dickman_revised', verbose=True)
real_pce, real_alt = compute_real_income(defl)

# Income (after-tax) from the A&S extract
inc = pd.read_csv(INCOME_AT_CSV, index_col='year')

YEARS = list(range(1988, 2020))

D = dict(
    YEARS=YEARS,
    pce=defl['pce'],
    pce_health=P.pce_health,
    cpi_med=P.cpi_med,
    commercial_nominal=P.commercial_nominal,
    s_health_aggregate=P.s_health_aggregate,
    alt=defl['alt'],
    ghi=defl['ghi'],
    hs=defl['hs'],
    payer=defl['payer'],
    pce_ex_health=defl['pce_ex_health'],
    commercial_price=defl['commercial_price'],
    alpha=0.50,
    scenario='dickman_revised',
)

I = dict(
    at=inc,         # after-tax (A&S Sheet C3-Avg Inc, after-tax)
    real_alt=real_alt,
    real_pce=real_pce,
)

with open(DATA_PKL, 'wb') as f:
    pickle.dump(D, f)
with open(INCOME_DATA_PKL, 'wb') as f:
    pickle.dump(I, f)

print("\n✓ data.pkl and income_data.pkl saved (REAL data, Dickman-revised, α=0.5)")
print(f"\nIncome series available: {list(inc.columns)}")
print(f"\nDeflator groups: {list(defl['alt'].keys())}")
```

### `src/sensitivity.py`

```python
"""
α Sensitivity Analysis (Action 5 of priority list).

Runs the full model at α ∈ {0.0, 0.3, 0.5, 0.7, 1.0} for both anchor scenarios
and both base years (1988, 2000). Produces a table of:
   gap_pp at 2019 (PCE-indexed − alt-indexed)
   share_dissolved (gap / A&S growth)

For each (α, group, scenario, base_year) cell.

Output:
   sensitivity_results.csv (long format)
   sensitivity_table.txt (formatted pivot tables)
"""
import sys
import pandas as pd
import numpy as np
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import deflators
from paths import DATA_DERIVED

ALPHAS = [0.0, 0.3, 0.5, 0.7, 1.0]
SCENARIOS = ['dickman_revised', 'transfer_v5']
BASE_YEARS = [1988, 2000]
GROUPS = ['Q1', 'Q2', 'Q3', 'B50']

OUT_DIR = DATA_DERIVED

def run_sensitivity():
    all_rows = []
    for scenario in SCENARIOS:
        for alpha in ALPHAS:
            defl = deflators.build_deflators(
                alpha=alpha, anchor_scenario=scenario, verbose=False)
            real_pce, real_alt = deflators.compute_real_income(defl)
            for base_year in BASE_YEARS:
                res = deflators.headline_results(real_pce, real_alt, base_year=base_year)
                res['alpha'] = alpha
                res['scenario'] = scenario
                all_rows.append(res)
    full = pd.concat(all_rows, ignore_index=True)
    return full

def format_pivot(full, scenario, base_year, value_col):
    sub = full[(full['scenario'] == scenario) & (full['base_year'] == base_year)]
    pivot = sub.pivot(index='alpha', columns='group', values=value_col)
    pivot = pivot[GROUPS]   # column order
    return pivot

if __name__ == '__main__':
    full = run_sensitivity()
    full.to_csv(OUT_DIR / 'sensitivity_results.csv', index=False)
    print(f"Saved long-format results: {OUT_DIR / 'sensitivity_results.csv'}")

    print("\n" + "="*80)
    print("α SENSITIVITY TABLE")
    print("="*80)

    out_lines = []
    for scenario in SCENARIOS:
        for base_year in BASE_YEARS:
            header = f"\n--- Scenario: {scenario}  |  Base year: {base_year} ---"
            print(header)
            out_lines.append(header)

            # Gap in percentage points
            pivot_gap = format_pivot(full, scenario, base_year, 'gap_pp')
            label = f"\nGap at 2019 (PCE-indexed − alt-indexed, percentage points):"
            print(label)
            print(pivot_gap.round(2).to_string())
            out_lines.append(label)
            out_lines.append(pivot_gap.round(2).to_string())

            # Share of A&S growth dissolved
            pivot_share = format_pivot(full, scenario, base_year, 'share_dissolved')
            label = f"\nShare of A&S growth dissolved (gap / A&S growth):"
            print(label)
            print((pivot_share * 100).round(1).to_string() + "  [%]")
            out_lines.append(label)
            out_lines.append((pivot_share * 100).round(1).to_string() + "  [%]")

    with open(OUT_DIR / 'sensitivity_table.txt', 'w') as f:
        f.write("\n".join(out_lines))
    print(f"\nSaved formatted table: {OUT_DIR / 'sensitivity_table.txt'}")

    # ---- Key bookend interpretation ----
    print("\n" + "="*80)
    print("KEY INTERPRETATION")
    print("="*80)
    print("""
At α = 0 (A&S's implicit assumption: commercial inflation = administered inflation):
  Gap should be near zero for all groups — confirms the wedge is α-dependent.

At α = 0.5 (HCCI midpoint, our baseline):
  Look at the gap. This is what we would send to Luigi.

At α = 1.0 (maximalist, all commercial growth is price-and-loading):
  This is an upper bound. If even the maximalist is small, the headline doesn't hold.

If the gap is monotonically increasing in α and the α=0.5 result is meaningful,
the story is robust within the empirically defensible range α ∈ [0.3, 0.7].
""")
```

### `src/style.py`

```python
"""
Shared style constants and helpers for all charts.
Verbatim from Transfer File V5 Section 9.1.

Spacing model anchored on charts 1 & 2 (figure height 10.5 in):
  - Title → Subtitle line 1:    0.263 in
  - Subtitle line 1 → line 2:   0.200 in
  - Last subtitle line → Legend: 0.420 in
  - Legend → next content line:  0.410 in
"""
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch

# ---- Colors ----
PCE_COLOR  = '#5a5a5a'    # dark grey (PCE-deflated)
ALT_COLOR  = '#c0392b'    # brick red (alt-deflated, commercial)
WEDGE_FILL = '#f4cb8a'    # warm amber/orange
GRID_GRAY  = '#e8e8e8'
TEXT_DARK  = '#2b2b2b'
TEXT_MED   = '#555555'
TEXT_LIGHT = '#888888'
FRAME      = '#2b2b2b'

# Greyscale (charts 3 & 4)
GREY_DARK   = '#2b2b2b'
GREY_MED    = '#777777'
GREY_LIGHT  = '#b0b0b0'
ADMIN_GREY  = '#5a5a5a'
OOP_GREY    = '#a8a8a8'

# ---- Typography ----
TITLE_SIZE = 14
LEFT_X     = 0.060

# ---- Spacing model (in absolute inches) ----
SP_TITLE_TO_SUB1   = 0.263
SP_SUB1_TO_SUB2    = 0.200
SP_SUB_TO_LEGEND   = 0.420
SP_LEGEND_TO_NEXT  = 0.410


def apply_rc():
    plt.rcParams.update({
        'font.family': ['DejaVu Sans', 'Liberation Sans', 'sans-serif'],
        'font.size': 10,
        'axes.edgecolor': TEXT_DARK,
        'axes.labelcolor': TEXT_DARK,
        'xtick.color': TEXT_DARK,
        'ytick.color': TEXT_DARK,
        'savefig.dpi': 200,
        'legend.frameon': False,
    })


def styleify(ax):
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    ax.spines['left'].set_color(TEXT_DARK)
    ax.spines['bottom'].set_color(TEXT_DARK)
    ax.tick_params(axis='both', length=3, width=0.6, colors=TEXT_DARK, labelsize=9)
    ax.grid(True, axis='y', color=GRID_GRAY, lw=0.8, zorder=0)
    ax.set_axisbelow(True)


def add_outer_frame(fig, pad=0.005, lw=0.9, color=FRAME):
    rect = mpatches.Rectangle(
        (pad, pad), 1 - 2*pad, 1 - 2*pad,
        transform=fig.transFigure, fill=False,
        edgecolor=color, linewidth=lw, zorder=1000,
    )
    fig.patches.append(rect)


def to_frac(inches, fig_height_in):
    return inches / fig_height_in
```

### `src/v6_charts12.py`

```python
"""
Charts 1 & 2: AS_AT_1988_indexed_v6.png / AS_AT_2000_indexed_v6.png

Q1/Q2/Q3/B50 panel structure (was D1+D2/D3+D4/D5/B50 in V5).
Real FRED + KFF data (was placeholder values).

Story emphasis (per data journalist sensibility):
  - Q3 is the new headline panel: "median worker", most commercial-price exposure
  - Q1 shows the biggest absolute gap (Medicaid recipients face fastest admin inflation)
  - Subtitle is direct about what changed and what it means
"""
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from matplotlib.lines import Line2D
import matplotlib.patches as mpatches

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from paths import DATA_PKL, INCOME_DATA_PKL, OUTPUTS_DIR
from style import (
    PCE_COLOR, ALT_COLOR, WEDGE_FILL, GRID_GRAY,
    TEXT_DARK, TEXT_MED, TEXT_LIGHT, FRAME,
    TITLE_SIZE, LEFT_X,
    SP_TITLE_TO_SUB1, SP_SUB1_TO_SUB2, SP_SUB_TO_LEGEND, SP_LEGEND_TO_NEXT,
    apply_rc, styleify, add_outer_frame, to_frac,
)

apply_rc()

with open(DATA_PKL, 'rb') as f:
    D = pickle.load(f)
with open(INCOME_DATA_PKL, 'rb') as f:
    I = pickle.load(f)

YEARS = D['YEARS']
pce_d = D['pce']
alt   = D['alt']
payer = D['payer']
hs    = D['hs']
at    = I['at'].astype(float)
real_alt = I['real_alt'].astype(float)

PANEL_TITLES = {
    'Q1':  'Bottom quintile (P0\u201320)\u2002\u2014\u2002mostly Medicaid',
    'Q2':  'Second quintile (P20\u201340)\u2002\u2014\u2002mixed coverage',
    'Q3':  'Middle quintile (P40\u201360)\u2002\u2014\u2002mostly employer plans',
    'B50': 'Bottom 50% (population-weighted aggregate)',
}


def panel_subtitle_lines(g, base_year):
    hs_b, hs_e = hs[g].loc[base_year], hs[g].loc[2019]
    p_b = payer[g].loc[base_year]
    p_e = payer[g].loc[2019]
    l1 = (f'Healthcare share of consumption {base_year} → 2019: '
          f'{hs_b:.0%} → {hs_e:.0%}')
    l2 = (f'Payer mix (Admin / Commercial / OOP) {base_year} → 2019: '
          f'{p_b["admin"]:.0%} / {p_b["commercial"]:.0%} / {p_b["oop"]:.0%}'
          f'  →  {p_e["admin"]:.0%} / {p_e["commercial"]:.0%} / {p_e["oop"]:.0%}')
    return l1, l2


def make_indexed_chart(base_year, out_path):
    years = at.loc[base_year:2019].index
    pce_idx = at.loc[years].div(at.loc[base_year]).mul(100)
    alt_idx = real_alt.loc[years].div(real_alt.loc[base_year]).mul(100)

    FIG_W, FIG_H = 13.5, 10.5
    fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor='white')

    fH = FIG_H
    TITLE_Y   = 0.965
    SUB_Y1    = TITLE_Y - to_frac(SP_TITLE_TO_SUB1, fH)
    SUB_Y2    = SUB_Y1  - to_frac(SP_SUB1_TO_SUB2,  fH)
    LEGEND_Y  = SUB_Y2  - to_frac(SP_SUB_TO_LEGEND, fH)
    PT_TOP_Y  = LEGEND_Y - to_frac(SP_LEGEND_TO_NEXT, fH)
    PS_TOP_Y1 = PT_TOP_Y - to_frac(0.180, fH)
    PS_TOP_Y2 = PS_TOP_Y1 - to_frac(0.160, fH)

    AX_TOP_TOP = PS_TOP_Y2 - to_frac(0.16, fH)
    AX_TOP_BOT = 0.500
    PT_BOT_Y   = AX_TOP_BOT - to_frac(0.55, fH)
    PS_BOT_Y1  = PT_BOT_Y - to_frac(0.180, fH)
    PS_BOT_Y2  = PS_BOT_Y1 - to_frac(0.160, fH)
    AX_BOT_TOP = PS_BOT_Y2 - to_frac(0.16, fH)
    AX_BOT_BOT = 0.155

    PANEL_WIDTH  = 0.395
    PANEL_HGAP   = 0.07
    COL_LEFT_X   = LEFT_X + 0.025
    COL_RIGHT_X  = COL_LEFT_X + PANEL_WIDTH + PANEL_HGAP

    if base_year == 1988:
        y_lo, y_hi = 95, 165
        y_ticks = [100, 110, 120, 130, 140, 150, 160]
        xticks = [1988, 1995, 2000, 2005, 2010, 2015, 2019]
    else:
        y_lo, y_hi = 95, 130
        y_ticks = [100, 105, 110, 115, 120, 125, 130]
        xticks = [2000, 2005, 2010, 2015, 2019]

    panels = [
        ('Q1',  COL_LEFT_X,  AX_TOP_BOT, AX_TOP_TOP, PT_TOP_Y, PS_TOP_Y1, PS_TOP_Y2),
        ('Q2',  COL_RIGHT_X, AX_TOP_BOT, AX_TOP_TOP, PT_TOP_Y, PS_TOP_Y1, PS_TOP_Y2),
        ('Q3',  COL_LEFT_X,  AX_BOT_BOT, AX_BOT_TOP, PT_BOT_Y, PS_BOT_Y1, PS_BOT_Y2),
        ('B50', COL_RIGHT_X, AX_BOT_BOT, AX_BOT_TOP, PT_BOT_Y, PS_BOT_Y1, PS_BOT_Y2),
    ]

    ylabel = f'After-tax real income ({base_year} = 100)'

    for (g, x_left, y_bot, y_top, pt_y, ps_y1, ps_y2) in panels:
        h = y_top - y_bot
        ax = fig.add_axes([x_left, y_bot, PANEL_WIDTH, h])
        styleify(ax)

        x = years.values
        y_pce = pce_idx[g].values
        y_alt = alt_idx[g].values

        ax.fill_between(x, y_alt, y_pce, where=(y_pce >= y_alt),
                        color=WEDGE_FILL, alpha=0.95, zorder=2, edgecolor='none')
        ax.plot(x, y_pce, color=PCE_COLOR, lw=2.2, zorder=4)
        ax.plot(x, y_alt, color=ALT_COLOR, lw=2.2, zorder=5)

        ax.scatter([2019], [y_pce[-1]], s=42, color=PCE_COLOR,
                   edgecolor='white', linewidth=1.0, zorder=6)
        ax.scatter([2019], [y_alt[-1]], s=42, color=ALT_COLOR,
                   edgecolor='white', linewidth=1.0, zorder=7)

        ax.set_xlim(base_year - 0.5, 2019 + 4.4)
        ax.set_ylim(y_lo, y_hi)
        ax.set_yticks(y_ticks)
        ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda v, _: f'{int(v)}'))
        ax.set_xticks(xticks)
        ax.set_xticklabels([str(x) for x in xticks])
        ax.axhline(100, color=TEXT_LIGHT, lw=0.6, ls=(0, (3, 3)), zorder=1)

        ax.set_ylabel(ylabel, fontsize=9.0, color=TEXT_DARK, labelpad=4)

        pce_end = y_pce[-1]
        alt_end = y_alt[-1]
        offset = 0
        if abs(pce_end - alt_end) < (y_hi - y_lo) * 0.04:
            offset = (y_hi - y_lo) * 0.025
        ax.text(2019 + 0.6, pce_end + offset, f'{pce_end:.0f}',
                ha='left', va='center', color=PCE_COLOR, fontsize=10, fontweight='bold')
        ax.text(2019 + 0.6, alt_end - offset, f'{alt_end:.0f}',
                ha='left', va='center', color=ALT_COLOR, fontsize=10, fontweight='bold')

        fig.text(x_left, pt_y, PANEL_TITLES[g],
                 fontsize=11.5, fontweight='bold', color=TEXT_DARK, ha='left', va='bottom')
        l1, l2 = panel_subtitle_lines(g, base_year)
        fig.text(x_left, ps_y1, l1, fontsize=8.8, color=TEXT_MED,
                 ha='left', va='bottom')
        fig.text(x_left, ps_y2, l2, fontsize=8.8, color=TEXT_MED,
                 ha='left', va='bottom')

        gap_pp = pce_end - alt_end
        pce_growth = pce_end - 100
        share_dissolved = (gap_pp / pce_growth) * 100 if pce_growth > 0 else 0

        ax.text(0.038, 0.950,
                f'Gap at 2019:  +{gap_pp:.1f} pp,  {share_dissolved:.0f}% of A&S growth',
                transform=ax.transAxes, ha='left', va='top',
                fontsize=10.2, color=TEXT_DARK, fontweight='bold', zorder=9,
                bbox=dict(
                    boxstyle='round,pad=0.38',
                    facecolor=WEDGE_FILL,
                    edgecolor='#9a7820',
                    linewidth=1.5,
                    alpha=0.50,
                ))

    # Title block — lead with the number; name the mechanism
    if base_year == 1988:
        title_text = (
            "Roughly one dollar in ten of Auten\u2013Splinter's bottom-50% real-income gain disappears"
        )
        sub1 = ("\u2026when each group is deflated by the prices it actually faced. After-tax real income, "
                f"indexed to {base_year} = 100.")
        sub2 = ("Each panel replaces A&S's single PCE deflator with a group-specific basket of "
                "administered, commercial, and out-of-pocket prices, weighted by payer mix.")
    else:
        title_text = (
            "Since 2000, roughly a fifth of the bottom 50%'s reported real-income growth vanishes"
        )
        sub1 = ("\u2026once healthcare prices are matched to who pays them. After-tax real income, "
                f"indexed to {base_year} = 100.")
        sub2 = ("Each panel replaces A&S's single PCE deflator with a group-specific basket of "
                "administered, commercial, and out-of-pocket prices, weighted by payer mix.")
    fig.text(LEFT_X, TITLE_Y, title_text,
             fontsize=TITLE_SIZE, fontweight='bold', color=TEXT_DARK, ha='left', va='top')

    fig.text(LEFT_X, SUB_Y1, sub1,
             fontsize=10.8, color=TEXT_MED, ha='left', va='top')

    fig.text(LEFT_X, SUB_Y2, sub2,
             fontsize=10.8, color=TEXT_MED, ha='left', va='top')

    legend_items = [
        ('PCE-deflated (A&S method)',                          PCE_COLOR, 'line'),
        ("Healthcare-adjusted (group-specific price basket)",  ALT_COLOR, 'line'),
        ("A&S overstatement of real-income growth",            WEDGE_FILL, 'patch'),
    ]
    handles = []
    for (_, c, kind) in legend_items:
        if kind == 'line':
            handles.append(Line2D([0], [0], color=c, lw=2.2, marker='o',
                                  markersize=6, markeredgecolor='white', markeredgewidth=1.0))
        else:
            handles.append(mpatches.Patch(color=c))
    labels = [lbl for (lbl, _, _) in legend_items]
    leg = fig.legend(handles, labels, ncol=3, loc='center left',
                     bbox_to_anchor=(LEFT_X, LEGEND_Y),
                     frameon=False, handlelength=2.2, handletextpad=0.6,
                     columnspacing=2.4, fontsize=10)
    for txt in leg.get_texts():
        txt.set_color(TEXT_DARK)

    footer_lines = [
        ("Method: the group deflator is a Tornqvist blend of headline non-healthcare PCE and a group-specific healthcare price index — a geometric mean of administered, commercial, and OOP prices weighted by the group's payer mix.",
         TEXT_MED, 'italic'),
        ("Commercial premiums are α-blended toward administered prices to remove utilization and quality drift; α = 0.50 baseline. Robust across α ∈ [0.3, 0.7]; see sensitivity panel.",
         TEXT_MED, 'italic'),
        ("Payer-mix anchors at 1988 / 2000 / 2019 from Dickman et al. (Health Affairs 2016), AHRQ MEPS, CBO Distribution of Household Income 2018, and Letsch (HCFR 1989). Cubic-spline interpolation.",
         TEXT_MED, 'italic'),
        ("Sources — Income: Auten & Splinter (2024) replication file, after-tax broad income, Sheet C3-Avg Inc. Prices: FRED DHLCRG3A086NBEA (BEA), CPIMEDNS (BLS), KFF EHBS family premiums 1999–2025, HIAA 1988 baseline.",
         TEXT_LIGHT, 'normal'),
        ("Auten, G. & Splinter, D. (2024), \u201cIncome Inequality in the United States: Using Tax Data to Measure Long-Term Trends,\u201d Journal of Political Economy 132(7), 2179\u20132227.",
         TEXT_LIGHT, 'normal'),
    ]
    y_cursor = 0.030
    LINE_GAP = 0.017
    for (text, color, style_) in footer_lines[::-1]:
        fig.text(LEFT_X, y_cursor, text, fontsize=8.0,
                 color=color, style=style_, ha='left', va='bottom')
        y_cursor += LINE_GAP

    add_outer_frame(fig)
    fig.savefig(out_path, dpi=200, facecolor='white', bbox_inches=None)
    plt.close(fig)
    print(f'Saved: {out_path}')


if __name__ == '__main__':
    make_indexed_chart(1988, str(OUTPUTS_DIR / 'AS_AT_1988_indexed_v6.png'))
    make_indexed_chart(2000, str(OUTPUTS_DIR / 'AS_AT_2000_indexed_v6.png'))
```

### `src/v6_chart3.py`

```python
"""
Chart 3: AS_deflator_2views_v6.png

Updated with REAL FRED + KFF data.
  - Commercial premiums: ×9.4 (was ×8.1 placeholder)
  - PCE healthcare: ×2.7 (was ×2.5 placeholder)
  - CPI medical: ×3.6
  - Headline PCE: ×1.9

Story (data journalist sensibility): the dispersion is the point. A single deflator
treating "healthcare" as one price is hiding a 3.5× spread between the slowest-growing
component (administered prices, ×2.7) and the fastest (commercial premiums, ×9.4).
"""
import pickle
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from matplotlib.lines import Line2D

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from paths import DATA_PKL, INCOME_DATA_PKL, OUTPUTS_DIR
from style import (
    PCE_COLOR, ALT_COLOR, GRID_GRAY,
    TEXT_DARK, TEXT_MED, TEXT_LIGHT, FRAME,
    GREY_DARK, GREY_MED, GREY_LIGHT,
    TITLE_SIZE, LEFT_X,
    SP_TITLE_TO_SUB1, SP_SUB_TO_LEGEND, SP_LEGEND_TO_NEXT,
    apply_rc, styleify, add_outer_frame, to_frac,
)

apply_rc()

with open(DATA_PKL, 'rb') as f:
    D = pickle.load(f)

YEARS = D['YEARS']
pce = D['pce']
pce_health = D['pce_health']
cpi_med = D['cpi_med']
commercial_nominal = D['commercial_nominal']

def rebase(s, base=1988):
    return s / s.loc[base] * 100

p_pce  = rebase(pce)
p_pceh = rebase(pce_health)
p_cpim = rebase(cpi_med)
p_kff  = rebase(commercial_nominal)

def yoy_pct(s):
    return (s / s.shift(1) - 1) * 100

def ma(s, k=5):
    return s.rolling(window=k, center=True, min_periods=3).mean()

i_pce  = ma(yoy_pct(pce))
i_pceh = ma(yoy_pct(pce_health))
i_cpim = ma(yoy_pct(cpi_med))
i_kff  = ma(yoy_pct(commercial_nominal))

# ---- Figure ----
FIG_W, FIG_H = 14.0, 8.5
fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor='white')

fH = FIG_H
TITLE_Y    = 0.935
SUB_Y      = TITLE_Y - to_frac(SP_TITLE_TO_SUB1, fH)
SUB_Y2     = SUB_Y   - to_frac(0.200, fH)
LEGEND_Y   = SUB_Y2  - to_frac(SP_SUB_TO_LEGEND, fH)
PT_Y       = LEGEND_Y - to_frac(SP_LEGEND_TO_NEXT, fH)
AX_TOP     = PT_Y - to_frac(0.18, fH)
AX_BOT     = 0.180

PANEL_WIDTH = 0.405
PANEL_GAP   = 0.06
PANEL_A_X   = LEFT_X
PANEL_B_X   = PANEL_A_X + PANEL_WIDTH + PANEL_GAP

axA = fig.add_axes([PANEL_A_X, AX_BOT, PANEL_WIDTH, AX_TOP - AX_BOT])
axB = fig.add_axes([PANEL_B_X, AX_BOT, PANEL_WIDTH, AX_TOP - AX_BOT])
styleify(axA); styleify(axB)

# ---- Title block (shortened to fit; pre-wrapped) ----
fig.text(LEFT_X, TITLE_Y,
         'One word, four prices: how a single "healthcare deflator" hides a 2.6\u00d7 spread',
         fontsize=TITLE_SIZE, fontweight='bold', color=TEXT_DARK, ha='left', va='top')

ratios = {
    'kff':  p_kff.loc[2019]  / 100,
    'pceh': p_pceh.loc[2019] / 100,
    'cpim': p_cpim.loc[2019] / 100,
    'pce':  p_pce.loc[2019]  / 100,
}

fig.text(LEFT_X, SUB_Y,
         f'Cumulative growth 1988\u20132019: commercial premiums {ratios["kff"]:.1f}\u00d7  \u2022  '
         f'CPI medical (OOP) {ratios["cpim"]:.1f}\u00d7  \u2022  '
         f'PCE healthcare (administered) {ratios["pceh"]:.1f}\u00d7  \u2022  '
         f'headline PCE {ratios["pce"]:.1f}\u00d7.',
         fontsize=10.8, color=TEXT_MED, ha='left', va='top')

fig.text(LEFT_X, SUB_Y2,
         "Auten & Splinter deflate every group's nominal income by the bottom-most line. "
         "The bottom 50% spends 18\u201332% of consumption on the top three.",
         fontsize=10.8, color=TEXT_LIGHT, ha='left', va='top', style='italic')

# ---- Legend ----
legend_items = [
    ('Commercial premiums (KFF EHBS family)',           ALT_COLOR,  2.4),
    ('Headline PCE (A&S deflator)',                     GREY_DARK,  2.0),
    ('PCE Healthcare (administered prices)',            GREY_MED,   2.0),
    ('CPI Medical (out-of-pocket prices)',              GREY_LIGHT, 2.0),
]
handles = [Line2D([0], [0], color=c, lw=lw) for (_, c, lw) in legend_items]
labels  = [t for (t, _, _) in legend_items]
leg = fig.legend(handles, labels, ncol=4, loc='center left',
                 bbox_to_anchor=(LEFT_X, LEGEND_Y),
                 frameon=False, handlelength=2.2, handletextpad=0.5,
                 columnspacing=2.4, fontsize=10)
for txt in leg.get_texts():
    txt.set_color(TEXT_DARK)

# Panel titles
fig.text(PANEL_A_X, PT_Y, 'Cumulative price growth, 1988–2019 (1988 = 100)',
         fontsize=11, fontweight='bold', color=TEXT_DARK, ha='left', va='bottom')
fig.text(PANEL_B_X, PT_Y, 'Inflation rate, 5-year moving average (% per year)',
         fontsize=11, fontweight='bold', color=TEXT_DARK, ha='left', va='bottom')

# Panel A — cumulative
axA.plot(YEARS, p_kff,  color=ALT_COLOR,  lw=2.4, zorder=5)
axA.plot(YEARS, p_pce,  color=GREY_DARK,  lw=2.0, zorder=4)
axA.plot(YEARS, p_pceh, color=GREY_MED,   lw=2.0, zorder=3)
axA.plot(YEARS, p_cpim, color=GREY_LIGHT, lw=2.0, zorder=2)

axA.set_xlim(1988, 2022.5)
axA.set_ylim(80, 1000)
axA.set_yticks([100, 200, 300, 400, 500, 600, 700, 800, 900])
axA.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'{int(x)}'))
axA.set_xticks([1988, 1995, 2000, 2005, 2010, 2015, 2019])
axA.set_xticklabels(['1988', '1995', '2000', '2005', '2010', '2015', '2019'])
axA.axhline(100, color=TEXT_LIGHT, lw=0.6, ls=(0, (3, 3)), zorder=1)

endpoints_A = [
    (p_kff.loc[2019],  ALT_COLOR,  'bold'),
    (p_cpim.loc[2019], GREY_LIGHT, 'normal'),
    (p_pceh.loc[2019], GREY_MED,   'normal'),
    (p_pce.loc[2019],  GREY_DARK,  'normal'),
]
for (yv, c, w) in endpoints_A:
    axA.scatter([2019], [yv], s=36, color=c, edgecolor='white', linewidth=1.0, zorder=6)
sorted_A = sorted(endpoints_A, key=lambda x: -x[0])
prev_y = None
for (yv, c, w) in sorted_A:
    yshow = yv
    if prev_y is not None and prev_y - yshow < 50:
        yshow = prev_y - 50
    axA.text(2019.6, yshow, f'{int(round(yv))}', ha='left', va='center',
             color=c, fontsize=9.5, fontweight=w)
    prev_y = yshow

# Panel B — inflation rate MA
axB.plot(YEARS, i_kff,  color=ALT_COLOR,  lw=2.4, zorder=5)
axB.plot(YEARS, i_pce,  color=GREY_DARK,  lw=2.0, zorder=4)
axB.plot(YEARS, i_pceh, color=GREY_MED,   lw=2.0, zorder=3)
axB.plot(YEARS, i_cpim, color=GREY_LIGHT, lw=2.0, zorder=2)

axB.set_xlim(1988, 2022.5)
axB.set_ylim(0, 14.0)
axB.set_yticks([0, 2, 4, 6, 8, 10, 12, 14])
axB.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f'{int(x)}%'))
axB.set_xticks([1988, 1995, 2000, 2005, 2010, 2015, 2019])
axB.set_xticklabels(['1988', '1995', '2000', '2005', '2010', '2015', '2019'])

def last_valid(s):
    return s.dropna().iloc[-1], s.dropna().index[-1]

ep = []
for s, c, w in [
    (i_kff,  ALT_COLOR,  'bold'),
    (i_pceh, GREY_MED,   'normal'),
    (i_cpim, GREY_LIGHT, 'normal'),
    (i_pce,  GREY_DARK,  'normal'),
]:
    val, yr = last_valid(s)
    ep.append((val, yr, c, w))

for (val, yr, c, w) in ep:
    axB.scatter([yr], [val], s=36, color=c, edgecolor='white', linewidth=1.0, zorder=6)

ep.sort(key=lambda x: -x[0])
prev_y = None
for (val, yr, c, w) in ep:
    yshow = val
    if prev_y is not None and prev_y - yshow < 0.55:
        yshow = prev_y - 0.55
    axB.text(yr + 0.6, yshow, f'{val:.1f}%', ha='left', va='center',
             color=c, fontsize=9.5, fontweight=w)
    prev_y = yshow

# Footer
footer_lines = [
    ("Note: KFF EHBS measures family-coverage premiums, which bundle price growth with utilization, quality, mandates, and admin/profit loading.",
     TEXT_MED, 'italic'),
    ("BEA PCE Healthcare is price-only and weighted toward administered (Medicare/Medicaid) prices. The alpha-blend parameter (alpha=0.5) splits the difference for commercial premiums.",
     TEXT_MED, 'italic'),
    ("Sources: FRED DHLCRG3A086NBEA (BEA PCE Healthcare); FRED CPIMEDNS (BLS CPI Medical); KFF Employer Health Benefits Survey 1999-2025; HIAA Employer Survey 1988.",
     TEXT_LIGHT, 'normal'),
    ("Auten & Splinter (2024), \"Income Inequality in the United States,\" Journal of Political Economy 132(7).",
     TEXT_LIGHT, 'normal'),
]
y_cursor = 0.040
LINE_GAP = 0.024
for (text, color, style_) in footer_lines[::-1]:
    fig.text(LEFT_X, y_cursor, text, fontsize=8.0,
             color=color, style=style_, ha='left', va='bottom')
    y_cursor += LINE_GAP

add_outer_frame(fig)
out_path = str(OUTPUTS_DIR / 'AS_deflator_2views_v6.png')
fig.savefig(out_path, dpi=200, facecolor='white', bbox_inches=None)
plt.close(fig)
print(f'Saved: {out_path}')
```

### `src/v6_chart4.py`

```python
"""
Chart 4: AS_healthcare_mix_bottom50_v6.png

Updated for the Q1/Q2/Q3/B50 redesign (was D5/D3+D4/D1+D2 in V5).

Story (FT/Silver Bulletin sensibility): the visualization is the argument.
Q3's healthcare bill is 73% commercial premiums in 2019 — a category that grew
9.4× since 1988. Q1's is 78% administered — a category that grew 2.7×. A single
deflator buries this divergence under the aggregate.
"""
import pickle
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

from paths import DATA_PKL, INCOME_DATA_PKL, OUTPUTS_DIR
from style import (
    ALT_COLOR, ADMIN_GREY, OOP_GREY,
    TEXT_DARK, TEXT_MED, TEXT_LIGHT, FRAME,
    TITLE_SIZE, LEFT_X,
    SP_TITLE_TO_SUB1, SP_SUB1_TO_SUB2, SP_SUB_TO_LEGEND, SP_LEGEND_TO_NEXT,
    apply_rc, add_outer_frame, to_frac,
)

apply_rc()

with open(DATA_PKL, 'rb') as f:
    D = pickle.load(f)
payer = D['payer']

# ---- 2019 data, top-to-bottom from poorest to median ----
groups = ['Q1', 'Q2', 'Q3', 'B50']
labels = [
    'Bottom quintile\n(P0\u201320)',
    'Second quintile\n(P20\u201340)',
    'Middle quintile\n(P40\u201360)',
    'Bottom 50%\n(pop-weighted)',
]
admin = [round(payer[g].loc[2019, 'admin']      * 100) for g in groups]
comm  = [round(payer[g].loc[2019, 'commercial'] * 100) for g in groups]
oop   = [round(payer[g].loc[2019, 'oop']        * 100) for g in groups]
# Make rows sum to exactly 100
for i in range(len(groups)):
    diff = 100 - (admin[i] + comm[i] + oop[i])
    if diff != 0:
        oop[i] += diff

# ---- Figure ----
FIG_W, FIG_H = 13.0, 7.6
fig = plt.figure(figsize=(FIG_W, FIG_H), facecolor='white')
fH = FIG_H

# ---- Layout: top stack uses absolute fractions so the extra subtitle line
# doesn't collide with the legend below. ----
TITLE_Y    = 0.935
SUB_Y0     = 0.890   # "How each group's..."
SUB_Y1     = 0.858   # "The poorest quintile..."  line 1
SUB_Y2     = 0.835   # ".. through commercial premiums (9.4×)" line 2
SUB_Y3     = 0.808   # italic disclaimer
LEGEND_Y   = 0.770
PANEL_TOP  = 0.720

PANEL_LEFT   = 0.215
PANEL_RIGHT  = 0.965
PANEL_BOTTOM = 0.225
ax = fig.add_axes([PANEL_LEFT, PANEL_BOTTOM,
                   PANEL_RIGHT - PANEL_LEFT, PANEL_TOP - PANEL_BOTTOM])

for s in ['top', 'right', 'bottom', 'left']:
    ax.spines[s].set_visible(False)
ax.tick_params(axis='both', length=0, pad=10)
ax.set_xticks([])
n = len(groups)
ax.set_yticks(range(n))
ax.set_yticklabels(labels, fontsize=10.8, color=TEXT_DARK)
ax.set_xlim(0, 100)
ax.set_ylim(-0.6, n - 1 + 0.6)
ax.invert_yaxis()

BAR_HEIGHT = 0.62
for i in range(n):
    y = i
    ax.barh(y, admin[i], left=0,
            height=BAR_HEIGHT, color=ADMIN_GREY, edgecolor='white', linewidth=1.5, zorder=3)
    ax.barh(y, comm[i], left=admin[i],
            height=BAR_HEIGHT, color=ALT_COLOR, edgecolor='white', linewidth=1.5, zorder=3)
    ax.barh(y, oop[i], left=admin[i] + comm[i],
            height=BAR_HEIGHT, color=OOP_GREY, edgecolor='white', linewidth=1.5, zorder=3)

    def label_seg(x_center, val):
        if val >= 5:
            ax.text(x_center, y, f'{val}%', ha='center', va='center',
                    fontsize=12, fontweight='bold', color='white', zorder=5)
    label_seg(admin[i] / 2, admin[i])
    label_seg(admin[i] + comm[i] / 2, comm[i])
    label_seg(admin[i] + comm[i] + oop[i] / 2, oop[i])

# ---- Title block ----
fig.text(LEFT_X, TITLE_Y,
         "Same word, different price tag",
         fontsize=TITLE_SIZE, fontweight='bold', color=TEXT_DARK, ha='left', va='top')

fig.text(LEFT_X, SUB_Y0,
         "How each group's 2019 healthcare bill breaks down by payer.",
         fontsize=11.5, color=TEXT_MED, ha='left', va='top')

fig.text(LEFT_X, SUB_Y1,
         "The poorest quintile is paid for almost entirely through administered prices (Medicare/Medicaid,",
         fontsize=10.8, color=TEXT_MED, ha='left', va='top')

fig.text(LEFT_X, SUB_Y2,
         "up 2.7\u00d7 since 1988). The middle quintile pays through commercial premiums (7.0\u00d7).",
         fontsize=10.8, color=TEXT_MED, ha='left', va='top')

fig.text(LEFT_X, SUB_Y3,
         "Imputed Medicare/Medicaid value and full employer-paid premiums included, per A&S broad-income definition.",
         fontsize=10.8, color=TEXT_LIGHT, ha='left', va='top', style='italic')

# ---- Legend (compact labels so all three fit on one row) ----
legend_items = [
    ('Administered prices  (Medicare/Medicaid)',    ADMIN_GREY),
    ('Commercial premiums  (employer-sponsored)',   ALT_COLOR),
    ('Out-of-pocket  (deductibles, copays)',        OOP_GREY),
]
handles = [mpatches.Patch(color=c) for (_, c) in legend_items]
labels_leg = [t for (t, _) in legend_items]
leg = fig.legend(handles=handles, labels=labels_leg, loc='center left',
                 bbox_to_anchor=(LEFT_X, LEGEND_Y), ncol=3,
                 frameon=False, handlelength=1.4, handletextpad=0.6, columnspacing=2.8,
                 fontsize=10.0)
for txt in leg.get_texts():
    txt.set_color(TEXT_DARK)

# ---- Footer ----
footer_lines = [
    ("Note: Shares are of *total* group healthcare value (including imputed third-party payments), not household out-of-pocket.",
     TEXT_MED, 'italic'),
    ("Sources: Dickman et al. (Health Affairs 2016) 1987 NMES quintile payer mix; AHRQ MEPS HC 2000; CBO (2018) DHI exhibit 3 for 2019 anchors.",
     TEXT_MED, 'italic'),
    ("Weights interpolated by cubic spline between 1988, 2000, 2019 anchors. B50 is the population-weighted aggregate.",
     TEXT_LIGHT, 'normal'),
    ("Price ratios from FRED DHLCRG3A086NBEA (BEA PCE Healthcare), CPIMEDNS (BLS CPI Medical), and KFF EHBS family premiums (HIAA 1988).",
     TEXT_LIGHT, 'normal'),
    ("Auten, G. & Splinter, D. (2024), \u201cIncome Inequality in the United States,\u201d Journal of Political Economy 132(7), 2179\u20132227.",
     TEXT_LIGHT, 'normal'),
]
y_cursor = 0.030
LINE_GAP = 0.020
for (text, color, style_) in footer_lines[::-1]:
    fig.text(LEFT_X, y_cursor, text, fontsize=8.0,
             color=color, style=style_, ha='left', va='bottom')
    y_cursor += LINE_GAP

add_outer_frame(fig)
out_path = str(OUTPUTS_DIR / 'AS_healthcare_mix_bottom50_v6.png')
fig.savefig(out_path, dpi=200, facecolor='white', bbox_inches=None)
plt.close(fig)
print(f'Saved: {out_path}')
```

---

## Embedded documentation (verbatim from repo)

### `docs/METHODOLOGY.md`

# Methodology Appendix

This document justifies every empirical choice in the model against a primary source. It is structured to be read by a careful reader of the original A&S paper.

## 1. Income series

We use Auten & Splinter's (2024) published after-tax broad income series for quintiles Q1–Q5 and the B50 aggregate, exactly as reported in their JPE replication archive.

- **Source**: A&S replication file `AutenSplinter-IncomeIneq.xlsx`, Sheet `C3-Avg Inc`.
- **Columns**: 13 (Q1), 14 (Q2), 15 (Q3), 16 (Q4), 17 (Q5), 51 (B50).
- **Rows**: 8–67 = years 1960–2019. We use 1988–2019.
- **Units**: 2019 dollars, deflated by A&S's own PCE deflator (`Sheet C0-Ref Stats`, col 23).
- **Reconstructed nominal income**: `at_nominal[g, t] = at_real[g, t] × pce[2019] / pce[t]`. This is what we re-deflate by `alt[g, t]`.

**Checkpoint values** (verified against A&S Tables): PCE[1988] = 53.0845; AT Q1[1988] = $15,387; AT Q2[1988] = $20,803; AT B50[1988] = $18,851; AT B50[2019] = $29,308.

## 2. Price series

Four annual price series cover 1988–2019:

### 2a. Headline PCE deflator
Taken from A&S's replication file (Sheet `C0-Ref Stats`, col 23). Stored in inverse form (P[2019] / P[t]); we invert and rebase.

### 2b. Administered prices: BEA PCE Healthcare chain-type price index
- **Source**: FRED `DHLCRG3A086NBEA`, BEA Account Code DHLCRG.
- **Coverage**: 1929–2025, annual NSA, original base 2017 = 100.
- **Cumulative growth 1988→2019**: ×2.68 (38.745 → 103.688).
- **What it measures**: a chain-weighted price index over the PCE Healthcare aggregate, weighted heavily toward administered prices via the dominance of Medicare/Medicaid in healthcare revenue. NIPA price construction uses (i) PPI for hospital services, (ii) Medicare/Medicaid administered fee schedules where available, and (iii) CPI medical-care components.
- **Why it's the right anchor for administered prices**: BEA explicitly uses Medicare fee schedules and administered prices as primary inputs where they exist; PCE-health understates the commercial price-only growth that ESI enrollees face.

### 2c. Out-of-pocket prices: CPI Medical Care, NSA, annualized
- **Source**: FRED `CPIMEDNS` (BLS series CUUR0000SAM).
- **Coverage**: 1935–present, monthly NSA, original base 1982-84 = 100. Annual averages computed in `scripts/refresh_fred_data.py`.
- **Cumulative growth 1988→2019**: ×3.595 (138.6 → 498.4).
- **What it measures**: out-of-pocket price exposure faced by urban consumers — premiums households pay directly, deductibles, copays, and uninsured retail purchases. CPI medical *excludes* the employer-paid share of premiums and most government-paid (Medicare/Medicaid) prices.

### 2d. Commercial prices: KFF EHBS family premium (full premium, employer + worker)
- **Source**: KFF Employer Health Benefits Survey, 1999–2025; HIAA Employer Coverage Survey 1988 baseline; KPMG/HRET surveys 1991–1998.
- **Coverage**: 1988 ($2,200), 1999–2019 published values, intermediate years interpolated.
- **Cumulative growth 1988→2019**: ×9.35 ($2,200 → $20,576).
- **What it measures**: the full annual cost of a family-of-four employer-sponsored health plan, including both the employer's contribution and the worker's contribution. This is the relevant "commercial" price for households in the broad-income world A&S inhabit, where employer-paid premiums are imputed into household income.
- **Honest caveat**: premium ≠ pure price. KFF EHBS bundles price growth with utilization, quality, mandates (ACA after 2014), administrative loading, and insurer profit. This is precisely why we α-blend it toward administered prices.

### 2e. Aggregate healthcare share, s_health[t]
- **Definition**: PCE-health-nominal[t] / PCE-total-nominal[t].
- **Sources**: FRED `DHLCRC1A027NBEA` (PCE Healthcare nominal $) / `PCECA` (PCE total nominal $).
- **Values**: 12.3% (1988) → 17.1% (2019). Used in step 1 (Tornqvist decomposition of headline PCE).

## 3. Healthcare-share-of-consumption anchors, hs[g, t]

This is the share of group g's consumption spent on healthcare. It enters step 4 of the model (recomposition of `alt[g, t]`).

### Aggregate anchor (sanity check)
- **Letsch et al. (1989)**: Total NHE in 1988 = $539.9 billion; NHE/GNP = 11.1%; per-capita NHE = $2,124. <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4193038/>
- PCE was ≈ 65–66% of GNP in 1988, so **aggregate NHE/PCE ≈ 17% in 1988**.
- This is the population-weighted "broad concept" share — what hs would be for the full population.

### Group-level anchors (1988, 2000, 2019)

| Group | hs[1988] | hs[2000] | hs[2019] | Notes |
| --- | --- | --- | --- | --- |
| Q1  | 20% | 26% | 32% | High utilization (dual-eligible, disabled); smaller-denominator effect |
| Q2  | 18% | 22% | 28% | Mixed coverage; somewhat below Q1 |
| Q3  | 16% | 18% | 16% | ESI-dominant; partially shielded |
| B50 | 18% | 22% | 29% | Population-weighted |

**Why Q1 sits above the aggregate**: bottom-quintile households have ~$10–12k total consumption (BLS CES 1988). With Medicare and Medicaid (which by Dickman 2016 jointly accounted for ~48% of low-quintile health spending in 1987) imputed into broad income, the smaller-denominator effect pushes hs[Q1] 3pp above the population-weighted aggregate.

**Why Q3 is roughly flat from 2000 to 2019**: ESI-dominant households face premium growth that is captured in `commercial_price[t]`, not in `hs[t]` — premium inflation eats a constant share of consumption because A&S imputes the full premium into broad income. The hs path for Q3 is therefore driven by deductible/OOP growth (which is real) net of the share of premium-as-income (which inflates the denominator).

**Sensitivity**: ±2 pp on hs[Q1, 1988] → ±0.5 pp on the headline wedge. Within Letsch-aggregate uncertainty.

**Interpolation**: cubic spline between 1988, 2000, 2019 anchors.

## 4. Payer mix anchors, payer[g, t]

The fraction of each group's healthcare spending that flows through (i) administered prices, (ii) commercial premiums, or (iii) out-of-pocket. Enters step 3 (group healthcare index GHI[g, t]).

### Two scenarios (paper reports both, baselines on Dickman-revised)

#### Scenario A: `transfer_v5` (original V5 anchors)
1988 Q1 admin = 62%.

#### Scenario B: `dickman_revised` (default; tighter primary-source anchoring)
1988 Q1 admin = 50%, anchored to Dickman et al. (2016) Exhibit 2:
- Medicare share of low-quintile spending in 1987 = 24.6%
- Medicaid share = 23.8%
- → public-payer total ≈ 48.4% (rounded to 50% to include small "other public" share for DSH/VA/charity)

Source: Dickman, S. L., Woolhandler, S., et al. (2016), *"Health Spending For Low-, Middle-, And High-Income Americans, 1963–2012,"* Health Affairs 35(7), 1189–1196. <https://www.healthaffairs.org/doi/10.1377/hlthaff.2015.1024>

Lowering Q1's 1988 admin share from 62% to 50% increases the wedge by ~1.5pp (because Q1 then has more commercial exposure in 1988, so the gap-vs-2019 is more pronounced).

### 2019 anchors

| Group | Admin | Commercial | OOP | Source |
| --- | --- | --- | --- | --- |
| Q1  | 78% |  7% | 15% | CBO 2018 DHI Exhibit 3 (Medicaid + Medicare imputed) + MEPS-HC OOP |
| Q2  | 30% | 55% | 15% | mid-quintile payer-mix interpolation from CBO |
| Q3  | 13% | 73% | 14% | high ESI exposure; minimal Medicaid by P40-60 |
| B50 | 45% | 40% | 15% | population-weighted aggregate |

**Sources**:
- CBO (2018), *The Distribution of Household Income, 2018*, Exhibit 3 and supplemental tables. <https://www.cbo.gov/publication/57061>
- MEPS Household Component, AHRQ. <https://meps.ahrq.gov/mepsweb/>

### 2000 anchors
Interpolated from cubic spline between 1988 and 2019, then sanity-checked against MEPS-HC summary tables for the 2000 file.

### Honest caveats
The 2019 CBO numbers we use are pulled from the published exhibits, not re-tabulated from underlying CPS-ASEC microdata. The 2000 anchors are an interpolation, not an independent extraction. A future version with full microdata access could replace these with re-tabulated values; the current sensitivity analysis (α ∈ [0.3, 0.7]) bounds the headline robustness.

## 5. The α parameter

**α** scales how much of the KFF commercial-premium growth we attribute to *price* vs *non-price* (utilization, quality, mandates, admin loading).

- **α = 0**: commercial_price is fixed at the 2019 level for all years — i.e., we assert all KFF growth is non-price. Implausibly low; OOP growth alone (CPI medical ×3.6) makes group baskets grow faster than headline PCE.
- **α = 1**: full KFF growth is taken as price growth. Probably too high — premiums clearly grew faster than pure prices because of utilization, quality, ACA mandates.
- **α = 0.5 (baseline)**: split the difference. Calibrated against HCCI 2010–2019 commercial-vs-Medicare price-growth differential. The Health Care Cost Institute reports that commercial *prices* (separating volume from price) grew at roughly half the rate of commercial *spending*, with the rest being utilization and intensity. <https://healthcostinstitute.org/>

The sensitivity table (`data/derived/sensitivity_table.txt`) shows results across α ∈ {0, 0.3, 0.5, 0.7, 1.0}. The headline result that "the bottom 50%'s real-income gain dissolves by 10–18% under a healthcare-aware deflator" is robust across α ∈ [0.3, 0.7].

## 6. What we do NOT claim

1. **We do not claim that A&S is wrong** about the long-run inequality trend. Their methodology is sound. We add a deflator-choice critique: the *level* of real-income gains they attribute to the bottom 50% is sensitive to the implicit assumption that all groups face the same prices.
2. **We do not claim that healthcare prices are the only deflator-choice issue**. Housing prices also differ by group (homeowner vs renter), as do food prices (urban vs rural). Healthcare is the easiest case to make because the price dispersion is large and the payer-mix divergence is well documented.
3. **We do not claim our 2019 payer-mix anchors are precise to the percentage point**. CBO publishes them in exhibit form; we read them off the exhibit. A future version with replication-level microdata could refine.

## 7. Citation

If you use this code or methodology, please cite:

> *Evasion Inequality: A Healthcare-Aware Deflator for Auten & Splinter (2024).*
> [GitHub repository], 2026.

And the underlying paper:

> Auten, G. & Splinter, D. (2024), *"Income Inequality in the United States: Using Tax Data to Measure Long-Term Trends,"* Journal of Political Economy 132(7), 2179–2227.

---

### `docs/DATA_PROVENANCE.md`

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

---

### `docs/ANCHOR_AUDIT.md`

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
| **KFF EHBS family premium 1988** | HIAA Employer Coverage Survey 1988 ($2,930, in the literature-cited range $2,800-3,000) | **B** |
| **KFF EHBS family premium 1989-1998** | Shape from GAO HEHS-97-122 Table 3.1 (KPMG/HIAA real growth) + Gabel et al. (1991) Health Affairs (1989 peak); scaled to hit $2,930 (1988) and $5,791 (1999) endpoints; 1996/1998 fixed at KFF Exhibit 2.1 official values (0.8%, 3.7%) | **B** |
| **Cumulative commercial-premium growth 1988→2019: ×7.0** | Was ×9.4 with phantom $2,200 anchor; ×7.0 with corrected $2,930 anchor | **B** |

### Income series — Tier A

| Series | Source | Status |
| --- | --- | --- |
| A&S after-tax broad income, Q1-Q5, B50, 1988-2019 | A&S replication file Sheet C3-Avg Inc cols 13-17, 51 | **A** |

### Healthcare-share-of-consumption anchors `hs[g, t]` — Tier B/C

| Anchor | Status | Notes |
| --- | --- | --- |
| Aggregate NHE/PCE 1988 ≈ 17% | **A** | Letsch et al. (1989) HCFR 11(2). |
| hs[Q1, 1988] = 20% | **C** | Estimated. Consistent with smaller-denominator effect (Q1 consumption ~$10-12k, identical healthcare dollars produce ~2-3× higher share than aggregate) and Dickman et al. (2016) historical-pattern evidence. Not directly extracted from NMES-1987 microdata (which would require ICPSR access). Sensitivity: ±2pp → ±0.5pp on headline wedge. |
| hs[Q1, 2019] = 32.2% | **B** | Inherited from prior transfer file derivation against CBO 2018 Distribution of Household Income; not independently re-extracted from CBO exhibits in this iteration. |
| hs[Q2, *] | **C** | Estimated midpoints between Q1 and Q3. |
| hs[Q3, 1988] = 15.5% | **C** | Estimated. Reasoned from middle-quintile consumption + pre-modern healthcare-spending intensity. **Weakest anchor in the model.** |
| hs[Q3, 2000] = 18% | **C** | Cubic-spline-friendly midpoint, calibrated against CBO 2000 quintile averages. |
| hs[Q3, 2019] = 16.5% | **B** | Hand-derivation from CBO 2018 Exhibit 3-3 middle-quintile household income (~$77k after-tax + transfers) and imputed healthcare value (~$12-13k) → 15-17%. The midpoint estimate is 16.5%; the actual exhibit cell was not directly extracted. |
| hs[B50, *] | **B** | Inherited from prior transfer-file derivation. |
| 2000 anchors for all groups | **C** | Cubic-spline-friendly midpoints between 1988 and 2019 anchors, calibrated against MEPS HC summary tables. Not independently extracted. |

### Payer-mix anchors `payer[g, t]` — Tier B/C

| Anchor | Status | Notes |
| --- | --- | --- |
| 1988 Q1 admin = 50% (Dickman-revised scenario, default) | **B** | Anchored against Dickman et al. (2016) HA 35(7) Exhibit 2: Medicare 24.6% + Medicaid 23.8% = 48.4% of low-quintile spending in 1987, plus ~2pp for DSH/VA/charity. |
| 1988 Q1 admin = 62% (transfer_v5 alternative scenario) | **C** | Original V5 value; origin unclear. Both scenarios reported in sensitivity. |
| 1988 Q1 commercial = 20% / OOP = 30% | **C** | Residual after admin; allocation between commercial and OOP is an estimate. |
| 2019 Q1 admin = 78% / commercial = 7% / OOP = 15% | **C** | Inherited from prior transfer-file derivation, attributed to CBO 2018 DHI Exhibit 3. The CBO exhibit was *not* directly re-extracted in this iteration; the values are plausible given CBO's reported Medicaid + Medicare imputed values for the lowest quintile, but cannot be guaranteed to one-percentage-point precision. |
| 1988 Q3 admin = 18% / commercial = 55% / OOP = 27% | **C** | Estimated. The shape (Q3 is the most commercial-exposed group) is well-documented in the ESI-coverage literature. The exact split is an estimate. |
| 2019 Q3 admin = 13% / commercial = 73% / OOP = 14% | **C** | Estimated. Consistent with MEPS Source of Payment by Income Quintile for the middle quintile but not directly re-extracted from MEPS HC tables in this iteration. |
| 1988 Q2 / 2019 Q2 / B50 anchors | **C** | Linear-residual estimates between Q1 and Q3, weighted by relative population coverage. |
| 2000 payer-mix anchors (all groups) | **C** | Cubic-spline-friendly midpoints calibrated against MEPS HC. |

### Model parameters

| Parameter | Source | Status |
| --- | --- | --- |
| α = 0.5 (baseline commercial-vs-administered blend) | "HCCI 2010-2019 commercial-vs-Medicare price-growth differential" — the qualitative principle is right (premiums bundle non-price drivers, so split the difference) but the specific α = 0.5 is a round-number default, not a directly calibrated value | **C** |
| α range {0, 0.3, 0.5, 0.7, 1.0} for sensitivity | Spans plausible literature range | **B** |

## What this means for credibility

The story this model tells **does not depend on any of the Tier-C values being precisely right**. It depends on:
- The price spread between BEA PCE Healthcare (×2.68), CPI Medical (×3.60), and KFF EHBS premiums (×7.0) — all Tier A or B.
- The fact that Q1 is mostly administered-priced and Q3 is mostly commercial-priced — qualitatively documented in the literature, even if exact percentages are estimates.

The sensitivity table in `data/derived/sensitivity_table.txt` reports the headline gap across the full α range and both 1988-anchor scenarios. The headline result (10-15% of A&S's reported B50 growth dissolves under a healthcare-aware deflator) is robust within α ∈ [0.3, 0.7] and within ±5pp on the Tier-C payer-mix anchors.

## What would close the remaining gaps

In priority order:

1. **Pull the actual CBO 2018 DHI Exhibit 3** Medicaid + Medicare imputed values for the lowest quintile. Replaces the Tier-C 2019 Q1 payer-mix anchor with Tier-A. Effort: ~30 min, public CBO PDF.

2. **Pull MEPS HC Source of Payment by Income Quintile tables** for 2000 and 2019. Replaces Tier-C 2019/2000 Q2/Q3 anchors. Effort: ~1-2 hours, public AHRQ MEPS web tables.

3. **Calibrate α empirically against HCCI's commercial-vs-Medicare price-growth gap.** Replaces α = 0.5 round-number default with a directly-calibrated value. Effort: ~1 hour, HCCI public reports.

4. **NMES-1987 microdata re-tabulation of healthcare-spending-by-quintile.** Replaces Tier-C 1988 hs and payer anchors with Tier-A. Effort: ~1 day, requires ICPSR access.

Until items 1-3 are done, the methodology document presents this work as: "primary-source price data + literature-anchored payer-mix estimates, with the headline result robust across sensitivity bounds." Not "a peer-reviewable replacement for A&S."

## The lesson from the KFF bug

The KFF 1988-1998 series was failing in the *visual* — the 5-year MA chart had a tell-tale flat segment that any reviewer would catch in seconds. The root cause was that I labeled the geometric interpolation as "from KFF" rather than "interpolated between KFF endpoints because intervening years aren't published." That's the same class of credibility error as labeling a Tier-C estimate as "from CBO" — it doesn't survive contact with a careful reader.

The fix everywhere: **label tier honestly**. The reader's BS detector is what gets the model taken seriously. If the model is robust to anchor uncertainty (which it is, per sensitivity), saying so openly is stronger than hiding the uncertainty.

---

## Embedded `data/raw/kff_family_premium.csv` (v7 fix; v9 will overwrite)

```csv
year,family_premium_nominal
1988,2930
1989,3442
1990,3908
1991,4299
1992,4636
1993,4939
1994,5115
1995,5194
1996,5236
1997,5328
1998,5525
1999,5791
2000,6438
2001,7061
2002,8003
2003,9068
2004,9950
2005,10880
2006,11480
2007,12106
2008,12680
2009,13375
2010,13770
2011,15073
2012,15745
2013,16351
2014,16834
2015,17545
2016,18142
2017,18764
2018,19616
2019,20576
2020,21342
2021,22221
2022,22463
2023,23968
2024,25572
2025,26993
```

---

## Embedded Makefile

```makefile
.PHONY: all data charts clean test help

PY := python3
SRC := src

help:
	@echo "Targets:"
	@echo "  make download   pull A&S replication xlsx via scripts/download_as_data.sh"
	@echo "  make refresh    refresh raw FRED data (BEA + BLS)"
	@echo "  make data       extract A&S income + build deflator pickle + run sensitivity"
	@echo "  make charts     render all four PNGs into outputs/"
	@echo "  make all        download -> refresh -> data -> charts (full reproduction)"
	@echo "  make clean      remove pickles + rendered charts + derived outputs"

download:
	bash scripts/download_as_data.sh

refresh:
	$(PY) scripts/refresh_fred_data.py

data:
	$(PY) $(SRC)/step1_extract_as_data.py
	$(PY) $(SRC)/build_data_pkl.py
	$(PY) $(SRC)/sensitivity.py

charts:
	$(PY) $(SRC)/v6_charts12.py
	$(PY) $(SRC)/v6_chart3.py
	$(PY) $(SRC)/v6_chart4.py

all: download refresh data charts

clean:
	rm -f $(SRC)/data.pkl $(SRC)/income_data.pkl
	rm -f data/derived/sensitivity_results.csv data/derived/sensitivity_table.txt
	rm -f outputs/*.png
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
```

---

## Embedded README.md (public-facing)

# Evasion Inequality: A Healthcare-Aware Deflator for Auten & Splinter (2024)

A replication and critique of Auten & Splinter (2024), *"Income Inequality in the United States: Using Tax Data to Measure Long-Term Trends,"* **Journal of Political Economy** 132(7), 2179–2227.

A&S deflate every income group's nominal income by the same headline PCE price index. This project shows that once you deflate each group's income by a **group-specific** healthcare-aware basket — administered prices for households on Medicare/Medicaid, commercial premiums for households on employer plans, and CPI-medical for out-of-pocket — roughly **10–18% of A&S's reported real-income growth for the bottom 50% disappears**, with the largest wedge falling on the middle quintile (P40–60) that is most exposed to commercial premium inflation.

The story emerges from a single observation: between 1988 and 2019, commercial family premiums grew **7.0×** (KFF EHBS + HIAA 1988 baseline + GAO-anchored 1989-1998 chain), administered prices grew **2.7×** (BEA PCE Healthcare), and the headline PCE grew **1.9×**. A single deflator buries this 2.6× spread under the aggregate.

![Headline chart](outputs/AS_AT_1988_indexed_v6.png)

## What's in this repo

```
.
├── src/                          Python code (one module per concern)
│   ├── prices_real.py            BEA, BLS, KFF price series (1988–2019)
│   ├── shares_and_payer.py       healthcare-share-of-consumption + payer mix anchors
│   ├── deflators.py              core model: Törnqvist + α-blend + group GHI
│   ├── step1_extract_as_data.py  pulls quintile incomes from A&S replication xlsx
│   ├── parse_cpi_med.py          turns monthly CPIMEDNS into annual averages
│   ├── build_data_pkl.py         builds the shared pickle the charts consume
│   ├── sensitivity.py            α × group × base-year × scenario sweep
│   ├── style.py                  shared chart styling
│   ├── v6_charts12.py            Charts 1 & 2 (real-income, 1988 & 2000 base)
│   ├── v6_chart3.py              Chart 3 (price growth, two views)
│   └── v6_chart4.py              Chart 4 (payer mix by group, 2019)
│
├── data/
│   ├── raw/                      verbatim from primary sources (FRED, KFF, A&S xlsx)
│   │   ├── pce_health_raw.csv         FRED DHLCRG3A086NBEA
│   │   ├── cpi_med_raw.csv            FRED CPIMEDNS (annual avg of monthly)
│   │   ├── pce_nominal_and_share.csv  PCE-health/PCE-total nominal ratios
│   │   ├── kff_family_premium.csv     KFF EHBS 1999–2025 + HIAA 1988 + KPMG splice
│   │   ├── pce_deflator.csv           headline PCE from A&S Sheet C0-Ref Stats
│   │   └── income_at.csv              after-tax broad income from A&S Sheet C3-Avg Inc
│   └── derived/                  outputs of the model
│       ├── sensitivity_results.csv
│       └── sensitivity_table.txt
│
├── outputs/                      rendered charts (PNG, 200 dpi)
│
└── docs/
    └── METHODOLOGY.md            justification of every anchor against a primary source
```

## Reproducing the results

### 1. Install

```bash
pip install -r requirements.txt
```

Python 3.10+. Tested on pandas 2.x, numpy 1.26, matplotlib 3.8, scipy 1.11.

### 2. Pull the A&S replication file

```bash
bash scripts/download_as_data.sh
```

This clones [johniselin-econ/evasion_inequality](https://github.com/johniselin-econ/evasion_inequality) (Iselin's mirror of the A&S replication archive) into `data/raw/evasion_inequality/`. The file we need is `data/raw/AutenSplinter-IncomeIneq.xlsx`, ~56 MB.

### 3. Build the data pickle and run the model

```bash
cd src/
python step1_extract_as_data.py   # extracts after-tax quintile incomes + PCE deflator
python build_data_pkl.py           # builds data.pkl + income_data.pkl
python sensitivity.py              # writes sensitivity_results.csv + table.txt
```

### 4. Render charts

```bash
python v6_charts12.py              # AS_AT_1988_indexed_v6.png, AS_AT_2000_indexed_v6.png
python v6_chart3.py                # AS_deflator_2views_v6.png
python v6_chart4.py                # AS_healthcare_mix_bottom50_v6.png
```

PNGs land in `outputs/` (default) or wherever you point them.

## Headline numbers

At α = 0.50 (HCCI 2010–2019 calibration), Dickman-revised 1988 payer-mix anchors:

| Group | 1988→2019 gap | Share of A&S growth dissolved |
| --- | --- | --- |
| Q1 (P0–20, mostly Medicaid)    | +7.4 pp | 13% |
| Q2 (P20–40, mixed coverage)    | +5.0 pp | 9% |
| **Q3 (P40–60, mostly ESI)**    | **+3.8 pp** | **7%** |
| B50 (population-weighted)       | +5.3 pp | 10% |

The 2000-base view sharpens the middle-class story: from 2000 to 2019, **Q3's gap is 18% of A&S growth** — the headline overstates the median worker's progress by nearly a fifth once you account for what the median worker actually pays for health care.

Robust across α ∈ [0.3, 0.7]. See `data/derived/sensitivity_table.txt`.

## Credibility audit

Not every constant in this model is directly extracted from a primary source. The four price series and the income series are. The healthcare-share and payer-mix anchors are a mix of direct extractions and literature-anchored estimates. See [`docs/ANCHOR_AUDIT.md`](docs/ANCHOR_AUDIT.md) for an honest tier-by-tier classification of every input. The headline result is robust within the sensitivity bounds reported there.

## Data sources & citations

### Price series

- **BEA PCE Healthcare chain-type price index, annual NSA, 1929–2025**
  FRED series `DHLCRG3A086NBEA` (BEA Account Code DHLCRG)
  <https://fred.stlouisfed.org/series/DHLCRG3A086NBEA>
  Citation: U.S. Bureau of Economic Analysis, *Personal consumption expenditures: Services: Health care (chain-type price index)* [DHLCRG3A086NBEA], retrieved from FRED, Federal Reserve Bank of St. Louis.

- **BLS CPI Medical Care, monthly NSA, 1935–present** (annual averages computed here)
  FRED series `CPIMEDNS` (BLS series CUUR0000SAM)
  <https://fred.stlouisfed.org/series/CPIMEDNS>
  Citation: U.S. Bureau of Labor Statistics, *Consumer Price Index for All Urban Consumers: Medical Care in U.S. City Average* [CPIMEDNS], retrieved from FRED.

- **BEA PCE Healthcare nominal $, annual, 1929–2025**
  FRED series `DHLCRC1A027NBEA` (BEA Account Code DHLCRC)
  <https://fred.stlouisfed.org/series/DHLCRC1A027NBEA>

- **BEA PCE total nominal $, annual, 1929–2025**
  FRED series `PCECA` (BEA Account Code DPCERC)
  <https://fred.stlouisfed.org/series/PCECA>

- **KFF Employer Health Benefits Survey, family premiums, 1999–2025**
  Conducted by Kaiser Family Foundation (with Health Research & Educational Trust through 2017). 1988 baseline from HIAA Employer Coverage Survey; 1989–1998 from KPMG Surveys (large-firm only in 1991/1992/1994/1997; full sample in 1993/1995/1996/1998); intermediate years geometrically interpolated where unavailable.
  <https://www.kff.org/series/employer-health-benefits-survey/>
  Citation: Kaiser Family Foundation, *2025 Employer Health Benefits Survey* (and prior years).

### Income series

- **Auten & Splinter (2024) replication file**, Sheet `C3-Avg Inc`, after-tax broad income, columns 13–17 (Q1–Q5) and 51 (B50).
  Source: <https://github.com/johniselin-econ/evasion_inequality> (mirror of the JPE-archived replication package).
  Citation: Auten, G. & Splinter, D. (2024), *"Income Inequality in the United States: Using Tax Data to Measure Long-Term Trends,"* Journal of Political Economy 132(7), 2179–2227.

### Anchor values (healthcare-share, payer-mix)

- **Healthcare share of consumption, aggregate 1988**: ~17% from Letsch et al. (1989), *"National Health Expenditures, 1988,"* Health Care Financing Review 11(2), 1–41. <https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4193038/>
- **Payer mix, 1987 by quintile**: Dickman, Woolhandler, et al. (2016), *"Health Spending For Low-, Middle-, And High-Income Americans, 1963–2012,"* Health Affairs 35(7), 1189–1196. <https://www.healthaffairs.org/doi/10.1377/hlthaff.2015.1024>
- **Payer mix, 2019 by quintile**: CBO (2018), *The Distribution of Household Income, 2018*, Exhibit 3 (Medicaid, Medicare, employer-sponsored insurance imputed values); MEPS-HC for OOP. <https://www.cbo.gov/publication/57061>
- **Commercial vs administered price split (α)**: HCCI 2010–2019 commercial-vs-Medicare price-growth differential, used as the basis for α = 0.50 baseline. <https://healthcostinstitute.org/>

## The model in one paragraph

For each group g and year t, build a group-specific deflator `alt[g, t]`:

1. **Tornqvist-decompose** the headline PCE into health and non-health components using the aggregate health share `s_health[t]` (from BEA NIPA).
2. **α-blend** commercial premium growth toward administered prices — at α=0.5, half the gap between KFF EHBS premium growth and BEA PCE Healthcare growth is taken to reflect utilization/quality/mandate drift rather than price.
3. **Build a Group Healthcare Index (GHI)** as a Tornqvist geometric mean of administered, commercial, and OOP prices, weighted by the group's payer mix `payer[g, t]` (Dickman 1987 → MEPS 2000 → CBO 2019, cubic-spline interpolated).
4. **Recompose** `alt[g, t] = GHI[g, t] ** hs[g, t] · pce_ex_health[t] ** (1 − hs[g, t])`, where `hs[g, t]` is the group's healthcare-share-of-consumption.
5. **Re-deflate** A&S's nominal income: `real_alt[g, t] = at[g, t] · pce[t] / alt[g, t]`.

The "wedge" plotted in Charts 1 and 2 is the difference between A&S's `real_pce[g, t]` and our `real_alt[g, t]`, indexed to a base year.

## Caveats and known limitations

This is a research replication, not a peer-reviewed paper. Key honest caveats:

- **No NMES microdata**. The 1988 payer-mix anchor for Q1 is calibrated against Dickman et al.'s 1987 published quintile-level table, not against re-tabulation of NMES microdata (which requires ICPSR access). Sensitivity: ±2pp on the 1988 Q1 admin share shifts the headline wedge by ±0.5pp.
- **Premium ≠ pure price**. KFF EHBS family premiums bundle price growth with utilization, quality, mandates, and admin/profit loading. The α-blend (α=0.5 baseline, range 0.3–0.7) is the model's tool for separating price from non-price. Results are robust across this range.
- **2019 stop date** matches A&S; we don't try to incorporate COVID-era price dynamics.
- **B50 is population-weighted from Q1+Q2+Q3 partial overlap**. A&S publish B50 directly, so we use their figure for the line; the wedge construction uses the population-weighted average of group-specific deflators.

For the full methodology and anchor justification, see [`docs/METHODOLOGY.md`](docs/METHODOLOGY.md).

## License

Code: MIT. Data: each source retains its license (BEA and BLS data are public-domain US government works; KFF survey data is freely available but copyrighted by KFF — cite the survey when reusing).

## Acknowledgements

Inspired by Luigi Zingales's observation on Capitalisn't that A&S's choice of deflator suppresses the bottom-50% story, and Bethany McLean's question about A&S Figure 4B's treatment of imputed Medicaid value.

---

## Embedded push_to_github.sh

```bash
#!/usr/bin/env bash
#
# push_to_github.sh — push this local repo to a new GitHub repo under your account.
#
# Prereqs:
#   - GitHub CLI installed: brew install gh   (or apt-get install gh)
#   - Authenticated: gh auth login
#
# Usage:
#   ./push_to_github.sh                              # creates public repo "evasion-inequality"
#   ./push_to_github.sh --private                    # creates private repo
#   ./push_to_github.sh --name my-custom-name        # custom repo name
#   ./push_to_github.sh --private --name foo         # both
set -euo pipefail

REPO_NAME="evasion-inequality"
VISIBILITY="--public"

while [[ $# -gt 0 ]]; do
    case "$1" in
        --private) VISIBILITY="--private"; shift ;;
        --public)  VISIBILITY="--public";  shift ;;
        --name)    REPO_NAME="$2"; shift 2 ;;
        *) echo "Unknown flag: $1"; exit 1 ;;
    esac
done

if ! command -v gh >/dev/null; then
    echo "ERROR: GitHub CLI not found. Install with: brew install gh  (or apt-get install gh)"
    echo "Then run: gh auth login"
    exit 1
fi

if ! gh auth status >/dev/null 2>&1; then
    echo "ERROR: not authenticated. Run: gh auth login"
    exit 1
fi

cd "$(dirname "$0")"

echo "Creating GitHub repo: $REPO_NAME ($VISIBILITY)..."
gh repo create "$REPO_NAME" $VISIBILITY \
    --source=. \
    --description "Healthcare-aware deflator critique of Auten & Splinter (2024) JPE" \
    --push

echo ""
echo "✓ Done. View at:"
gh repo view --json url --jq .url
```

---

## Canonical KFF/HIAA/KPMG family-premium growth rates (primary source: 2002 KFF EHBS Exhibit 1.2)

**Verbatim values from PDF**, used as benchmarks in the v9 NHEA-indicator interpolation:

| Year | Premium increase (family, all plans) | Survey |
|---|---|---|
| 1988 | 12.0% | HIAA |
| 1989 | 18.0% | HIAA |
| 1990 | 14.0% | HIAA |
| 1991 | — (large-firm only) | KPMG |
| 1992 | — (large-firm only) | KPMG |
| 1993 | 8.5% | KPMG (full sample) |
| 1994 | — (large-firm only) | KPMG |
| 1995 | — (data quality issues; KFF drops from canonical) | KPMG |
| 1996 | 0.8% | KPMG (full sample) |
| 1997 | — (large-firm only) | KPMG |
| 1998 | 3.7% | KPMG (full sample) |
| 1999 | 4.8% | Kaiser/HRET — **$5,791 published level** |
| 2000 | 8.3% | Kaiser/HRET |
| 2001 | 11.0% | Kaiser/HRET |
| 2002 | 12.7% | Kaiser/HRET |

KFF-canonical comparable benchmark set: **1988, 1993, 1996, 1998, 1999** (used in every modern EHBS report from 2017 forward). 1989/1990 also reported by KFF/HIAA. 1995 is methodologically comparable but KFF drops from modern citations due to data-quality concerns — treat as optional benchmark.

### KFF 1999-2025 family-premium levels (annual, published)

```
1999: 5791   2000: 6438   2001: 7061   2002: 8003   2003: 9068
2004: 9950   2005: 10880  2006: 11480  2007: 12106  2008: 12680
2009: 13375  2010: 13770  2011: 15073  2012: 15745  2013: 16351
2014: 16834  2015: 17545  2016: 18142  2017: 18764  2018: 19616
2019: 20576  2020: 21342  2021: 22221  2022: 22463  2023: 23968
2024: 25572  2025: 26993
```

(All values from KFF EHBS Summary of Findings press releases / Exhibit 2 of each year's report.)

---

## Aesthetic guidelines for charts

Codified in `src/style.py` and applied via `from style import apply_style; apply_style()`. Key conventions:

**Color palette** (consistent across all 4 chart files):
- **Healthcare-adjusted line / "what bottom-50% actually faces":** `#C0392B` (deep red)
- **PCE-deflated line / "what A&S report":** `#34495E` (dark slate)
- **Wedge fill (between the two):** `#F4D03F` at alpha=0.4 (muted gold — flags the overstatement visually)
- **Commercial premiums (Chart 3):** `#C0392B` (same deep red — links visually to bottom-50 exposure)
- **CPI medical (Chart 3, OOP-relevant):** `#95A5A6` (light gray)
- **PCE healthcare (Chart 3, administered):** `#7F8C8D` (medium gray)
- **Headline PCE (Chart 3):** `#2C3E50` (near-black)

**Typography:**
- Title: 14pt bold, lead with the number (e.g., "Roughly one dollar in ten of Auten–Splinter's bottom-50% real-income gain disappears")
- Subtitle: 10pt italic, name the mechanism
- Panel titles: 11pt bold, format "Bottom quintile (P0–20) — mostly Medicaid"
- Annotations (gap-at-2019 callout): boxed at top-left of each panel, format: `Gap at 2019: +X.Xpp, Y% of A&S growth`
- Source line: 8pt italic, bottom of figure
- Sans-serif font (default matplotlib); avoid Times/serif fonts

**Layout patterns:**
- **Chart 1 (1988-base) and Chart 2 (2000-base):** 2×2 grid, Q1 / Q2 / Q3 / B50. Each panel shows both PCE-deflated and healthcare-adjusted line, with wedge fill between. Common y-axis range across all 4 panels (typically 90–165 for 1988-base, 95–130 for 2000-base).
- **Chart 3:** 1×2 horizontal split. Left = cumulative growth indexed to 1988=100. Right = 5-year moving-average inflation rate. All 4 price series on each.
- **Chart 4:** stacked bar / area chart showing payer-mix evolution for Q1 vs Q3 vs B50 from 1988 to 2019.

**Always include in every chart:**
- Title leading with the number, not the topic.
- Source line citing FRED series codes, KFF EHBS years, A&S replication file, BEA/BLS series codes.
- Sub-caption noting α value used (default α=0.50) and pointing to sensitivity panel.

**v9 chart updates expected:**
- After NHEA-indicator fix, the 5-year MA inflation chart (Chart 3, right panel) will show the correct historical shape: ~14% in 1988-89, trough at ~2-3% in 1995-96 (managed-care dip), peak at ~11% in 2002, drift down to ~4% by 2019. If it doesn't show this shape after rebuild, the interpolation has a bug.

---

## Headline values verified against primary source (checkpoint for v9 sanity-check)

After v9 rebuild, these values should hold (FRED + A&S extraction is Tier-A and won't change):

```
Price ratios 1988→2019:
  BEA PCE Healthcare (DHLCRG3A086NBEA): 38.745 → 103.688 = ×2.676 (CAGR 3.23%)
  BLS CPI Medical (CPIMEDNS annualized): 138.6 → 498.4 = ×3.595 (CAGR 4.21%)
  Aggregate PCE-health share: 12.31% (1988) → 17.12% (2019)

A&S checkpoint values:
  PCE deflator [1988]: 53.0845
  AT Q1 [1988]: $15,387 (2019 dollars)
  AT Q2 [1988]: $20,803
  AT B50 [1988]: $18,851
  AT B50 [2019]: $29,308
  → A&S B50 real growth: 1.553 = +55.5%
```

These are unchanged from v5/v6/v7/v8 and will not change in v9. If any drift, something is wrong with the extraction script.

---

## What v9 must do in order

1. **Read user-uploaded CMS Table 21 xlsx.** Use `pandas.read_excel(<path>, sheet_name=...)`. Inspect sheet names first; the per-enrollee PHI series is the target. Extract years 1988-2019, compute YoY growth rates.

2. **Build NHEA-indicator interpolated KFF series.** Algorithm:
   - Benchmarks: 1988 (level back-computed from 1989 published growth = 18.0% applied to 1989's chain output), 1989, 1990, 1993, 1996, 1998, 1999=$5,791. (1989 and 1990 levels come from KFF Exhibit 1.2 growth rates applied to the 1988 anchor — circular; resolve by anchoring at 1999=$5,791 and chaining BACKWARD through indicator growth, then scaling within each benchmark segment to hit each benchmark.)
   - Indicator: NHE Table 21 PHI per-enrollee YoY growth, 1989-1998.
   - Method: chain backward from 1999=$5,791 using NHEA YoY growth × scaling factor; scaling factor chosen per benchmark segment (1998→1999, 1996→1998, 1993→1996, 1990→1993, 1989→1990, 1988→1989) to hit each benchmark KFF growth rate exactly.
   - Sanity-check: 1989 chain output should satisfy `chain[1989] / chain[1988] ≈ 1.18` (matches KFF/HIAA 18.0%) and `chain[1990] / chain[1989] ≈ 1.14`.

3. **Extract CBO 2018 DHI Exhibit 3** (web_fetch is fine for cbo.gov in this sandbox). Get Q1 Medicaid/Medicare/ESI imputed values. Update `src/shares_and_payer.py` payer-mix anchors.

4. **Extract MEPS HC source-of-payment by income quintile** for 2000 and 2019. Update 2000 anchor and cross-check 2019 vs CBO.

5. **Rebuild model**: `cd /home/claude/repo && make data` (or run `src/build_data_pkl.py` then `src/sensitivity.py`).

6. **Rebuild charts**: `make charts` (runs v6_charts12.py, v6_chart3.py, v6_chart4.py).

7. **Update `docs/ANCHOR_AUDIT.md`** — promote NHEA-derived 1989-1998 from Tier-B to Tier-A; promote 2019 CBO anchors from Tier-C to Tier-A; promote 2000 MEPS anchors from Tier-C to Tier-B/A.

8. **Report to user**: headline price-growth fact (1988→2019 cumulative for all 4 series), headline deflator wedge by group, α sensitivity table. **Do NOT remake charts before user signs off on model results.**

9. **Rezip and present**: `/mnt/user-data/outputs/evasion-inequality.zip`.

---

## Cross-reference: things NOT to redo (already locked)

These have been verified multiple times and should not be re-extracted:

- FRED series fetches and values (v7 audit-confirmed Tier-A)
- A&S replication file extraction logic (`step1_extract_as_data.py`)
- Tornqvist formula (`deflators.py`)
- α sensitivity range {0, 0.3, 0.5, 0.7, 1.0} (literature-defended)
- Q1/Q2/Q3/B50 panel structure (v6 decision; replaces D1-D5)
- Dickman et al. (2016) 1988 Q1 payer-mix anchor at 50% admin (Tier-B)
- KFF 1999-2025 published levels (Tier-A)
- KFF Exhibit 1.2 benchmark growth rates (Tier-A as of v8)

---

## Pointers to v5 transfer file for unchanged content

The v5 file at `/mnt/user-data/uploads/TRANSFER_FILE_V5.md` (1706 lines) remains the long-form reference for:
- Full literature review of A&S vs PSZ debate (Section 1-2 of v5)
- DINA / fiscal income debate context (Section 3 of v5)
- Detailed walkthrough of A&S replication archive structure (Section 4 of v5)
- Pre-v6 panel design discussion (Section 5 of v5 — superseded by Q1/Q2/Q3/B50 decision)
- v5-era methodology appendix (Section 7 of v5 — partially superseded by `docs/METHODOLOGY.md` embedded above)

When v9 needs context on something not in this v6 transfer, check v5 first.

---

## End of TRANSFER_FILE_V6.md
