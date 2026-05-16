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
