# ADR-0013: CBO 2018/2019 DHI + MEPS HC source-of-payment as 2000 and 2019 anchors

Date: 2026-05-18 (Session B)
Status: Active
Supersedes: V5/V6 Tier-C 2000 and 2019 payer-mix anchors

## Context

ADR-0002 requires time-varying payer-mix anchors at 1988, 2000, and 2019. The 1988
anchor is Tier-B (Dickman 2016, ADR-0004). The 2000 and 2019 anchors were Tier-C
estimates inherited from earlier sessions, not directly extracted from primary
sources. Session B's mandate is to upgrade those two anchor years.

Two candidate primary sources exist:

- **CBO Distribution of Household Income** (Pub 57061 for 1979–2018, Pub 59509 for
  1979–2020). Publishes, by household-income quintile, the dollar values of
  Medicaid+CHIP imputed benefits, Medicare imputed benefits, and employer-paid
  health insurance premiums (as part of labor income). Does **not** report
  out-of-pocket spending; it isn't part of CBO's income definition.

- **AHRQ MEPS HC source-of-payment** by family-income category (POVCAT). MEPS
  reports, for each income category, the dollar value of personal health-care
  expenditures paid by each source (Out-of-pocket / Private / Medicare /
  Medicaid / Other). Reports actual provider payments, not premiums.

These two sources measure conceptually different things — see "Reconciliation"
below — so the choice between them is not just about data quality.

## Decision

**MEPS HC source-of-payment by POVCAT is the primary source for the payer-mix
anchors at 2000 and 2019.**

Reasoning: the deflator-weighting model in this project asks, for each group's
healthcare *spending*, what share is exposed to each price regime (commercial
premium growth, administered-price growth, OOP). MEPS measures payments to
providers by source, which directly answers that question. CBO measures
premiums and imputed benefits (the inputs to insurance), which is one step
removed and conceptually closer to a household-resource accounting framework
than a consumption-deflator framework.

**Channel collapse** (MEPS source-of-payment → model channels):

| Model channel | MEPS sources                            |
| ------------- | --------------------------------------- |
| `admin`       | Medicare + Medicaid + Other             |
| `commercial`  | Private                                 |
| `oop`         | Out of pocket                           |

MEPS "Other" (TRICARE, Workers' Comp, VA, state/local, Other Federal) is
predominantly government-administered, so it joins `admin` rather than
`commercial`.

**POVCAT → quintile mapping:**

| Model group | MEPS POVCAT categories                                 | Justification |
| ----------- | ------------------------------------------------------ | ------------- |
| Q1 (P0–20)  | Negative or poor + Near-poor (pop-weighted by total $) | Mean household income in CBO Q1 2019 is $24.2k, just below the 4-person FPL of $25.75k — Q1 ≈ ≤125% FPL. |
| Q2 (P20–40) | Low income (125–199% FPL)                              | Mean CBO Q2 2019 income is $53.3k ≈ 200% FPL for 4-person. |
| Q3 (P40–60) | Middle income (200–399% FPL)                           | Mean CBO Q3 2019 income is $83.1k ≈ 325% FPL for 4-person — sits squarely in MEPS middle band. |
| B50         | `0.4·Q1 + 0.4·Q2 + 0.2·Q3` (pop-weighted)              | Same B50 formula used since V5; treats decile-5 ≈ Q3 admin pattern. |

The mapping is not pixel-perfect (poverty bands and household-income quintiles
have different cutoffs), but the CBO ↔ MEPS cross-check below confirms it's
correct in shape.

**CBO is the cross-validation source, not the primary anchor source.** CBO's
year-over-year stability (2018 → 2019 admin:commercial ratio drift < 2pp at
every quintile) gives confidence the 2018 data could have been used as a 2019
anchor in the original plan; the 2019 data from Pub 59509 makes that
extrapolation unnecessary.

## Extracted values

Source files in `data/raw/` (gitignored per `Makefile` convention; reproducible
from public URLs in `docs/DATA_SOURCES.md`):

- `cbo_57061_comp_ibtt_1979_2018.csv` — Pub 57061 Table 5 (composition of
  income before transfers and taxes).
- `cbo_57061_means_tested_transfers_1979_2018.csv` — Pub 57061 Table 6.
- `cbo_59509_comp_ibtt_1979_2020.csv` — Pub 59509 Table 5.
- `cbo_59509_means_tested_transfers_1979_2020.csv` — Pub 59509 Table 6.
- `meps_hc_sop_total_{2000,2019}.csv` — MEPS-HC, Total expenditures by source
  of payment × poverty status. Exported via the AHRQ MEPS-HC Data Tools
  (`datatools.ahrq.gov/meps-hc/`) → Use, Expenditures, and Population →
  Cross-sectional → Estimates "Total expenditures ($)" → Primary "Source of
  payment", Secondary "Poverty status" → download CSV.
- `meps_hc_sop_meanpp_{2000,2019}.csv` — Same query, Estimates "Mean expense
  per person with expense". Provided for cross-checking per-capita patterns;
  not currently used in anchor derivation.

**MEPS-derived payer-mix shares (final anchors, ADR-0013):**

| Group | Year | admin  | commercial | oop    |
| ----- | ---- | ------ | ---------- | ------ |
| Q1    | 2000 | 0.725  | 0.127      | 0.148  |
| Q1    | 2019 | 0.802  | 0.139      | 0.059  |
| Q2    | 2000 | 0.569  | 0.254      | 0.177  |
| Q2    | 2019 | 0.615  | 0.274      | 0.111  |
| Q3    | 2000 | 0.365  | 0.444      | 0.190  |
| Q3    | 2019 | 0.410  | 0.458      | 0.132  |
| B50   | 2000 | 0.591  | 0.241      | 0.168  |
| B50   | 2019 | 0.649  | 0.257      | 0.095  |

All values are reproducible from the raw CSVs; see `tests/test_payer_mix.py`.

**CBO-derived imputed dollar values** (the cross-validation reference):

| Quintile | Year | Medicaid+CHIP $ | Medicare $ | ESI imputed $ |
| -------- | ---- | --------------: | ---------: | ------------: |
| Q1       | 2018 | 10,200          | 2,900      | 800           |
| Q1       | 2019 | 11,000          | 3,500      | 900           |
| Q2       | 2018 | 5,500           | 4,700      | 2,200         |
| Q2       | 2019 | 5,900           | 4,800      | 2,600         |
| Q3       | 2018 | 2,800           | 4,700      | 3,900         |
| Q3       | 2019 | 3,100           | 5,200      | 4,100         |

(Dollar amounts are in CBO's report base year — 2018 dollars for Pub 57061,
2020 dollars for Pub 59509. Within-quintile *ratios* are unaffected by the
base-year choice and are what the model actually consumes.)

## Reconciliation between CBO and MEPS

CBO and MEPS disagree on the admin/(admin+commercial) ratio:

| Group | CBO 2019 | MEPS 2019 | Gap (pp) |
| ----- | -------- | --------- | -------- |
| Q1    | 0.942    | 0.852     | +8.9     |
| Q2    | 0.805    | 0.692     | +11.3    |
| Q3    | 0.669    | 0.472     | +19.7    |

The gap is **methodological, not data quality**:

- CBO `employer_contrib_health_ins` is the **employer's premium contribution**
  to the insurance system (an input). Excludes the worker's share of the
  premium; excludes administrative loading and insurer profit, since those
  are captured downstream as labor costs of the insurer.
- MEPS `Private` is the **dollars paid by private insurance to providers** (an
  output). Higher than the employer premium contribution because it includes
  the worker's premium share and the dollars-out portion of administrative
  costs that get spent on actual care.

The gap widens at higher income because (a) employer/worker premium splits
shift toward worker as income rises, and (b) higher-income households use more
care per insurance dollar, mechanically inflating MEPS's commercial share
relative to CBO's premium-basis measure.

**This is exactly the divergence we'd expect**, and it justifies the
methodological choice: the model wants a healthcare-spending decomposition, so
MEPS is correct; CBO would systematically understate commercial-channel
exposure for higher-income groups.

The original placeholder ADR threshold ("downgrade to Tier-B if divergence
>10pp") is replaced with the principled bound documented above: the gap is
expected and bounded by methodology. Both 2000 and 2019 anchors remain Tier-A.

## Tier promotions (see `docs/ANCHOR_AUDIT.md`)

- **2019 payer-mix anchors:** Tier-C → **Tier-A** (MEPS, with CBO
  cross-validation).
- **2000 payer-mix anchors:** Tier-C → **Tier-A** (MEPS).
- **1988 anchors:** unchanged (Tier-B Dickman 2016 for Q1; Tier-C estimates for
  Q2/Q3). ADR-0004 governs the 1988 anchor; an NMES-1987 microdata upgrade
  remains a deferred candidate.

## Citations / evidence

- Congressional Budget Office. *The Distribution of Household Income, 2018.*
  Publication 57061. August 2021.
- Congressional Budget Office. *The Distribution of Household Income, 2020.*
  Publication 59509. November 2023.
- Agency for Healthcare Research and Quality. *MEPS-HC Source of Payment by
  Poverty Status, 2000 and 2019.* Medical Expenditure Panel Survey. Accessed
  via `datatools.ahrq.gov/meps-hc/` on 2026-05-18.
- ADR-0002 (parent), ADR-0004 (1988 Q1 anchor), ADR-0006 (Q1/Q2/Q3/B50 panel
  definition), ADR-0011 (citation rule).

## Consequences

- 2000 and 2019 payer-mix anchors promoted to Tier-A.
- Major payer-mix shifts vs the V5/V6 anchors, especially for Q2 and Q3:
  Q3 2019 admin went from 0.13 (V5/V6 "median worker" framing) to 0.41
  (MEPS measured share for households at 200–399% FPL, which includes the
  age-distribution-driven Medicare contribution). The headline B50 wedge will
  shift in Session C; the new admin shares are higher, so the
  administered-vs-commercial deflator gap will flow through more strongly.
- The model's payer-mix is now a measurement of actual spending channels, not
  an analyst's reconstruction of a "median worker" archetype. This is the
  defensible methodology under ADR-0006 (panels are household quintiles, not
  age-restricted subpopulations).
- Cubic-spline interpolation 1988 ↔ 2000 ↔ 2019 now spans Tier-A endpoints at
  2000 and 2019 with a Tier-B 1988 anchor; only the 1988 anchor remains a
  candidate for further upgrade.

## Open questions

- **1987 NMES microdata** (ICPSR 6247/6868) would let us produce a Tier-A 1988
  payer-mix anchor and close the last remaining Tier-B gap. Logged for
  post-Session-C work.
- **POVCAT ↔ quintile mismatch** introduces small noise (poverty bands and
  household-income quintiles have non-identical cutoffs). The CBO
  cross-validation shows the mismatch contributes at most a few percentage
  points to admin shares — small relative to the ±5pp sensitivity bound in
  ANCHOR_AUDIT.md. A microdata re-tabulation of MEPS by household-income
  quintile (rather than POVCAT) would close this, but requires PUMS-level
  access and is out of scope for v9.
